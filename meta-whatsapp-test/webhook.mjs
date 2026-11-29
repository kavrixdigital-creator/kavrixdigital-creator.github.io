import { createServer } from 'node:http';
import { createHmac, timingSafeEqual } from 'node:crypto';

export function validSignature(raw, header, secret) {
  if (!header?.startsWith('sha256=') || !secret) return false;
  const received = Buffer.from(header.slice(7), 'hex');
  const expected = createHmac('sha256', secret).update(raw).digest();
  return received.length === expected.length && timingSafeEqual(received, expected);
}

export function messagesFrom(body) {
  return (body.entry ?? []).flatMap(e => (e.changes ?? []).flatMap(c => c.value?.messages ?? []));
}

export function statusesFrom(body) {
  return (body.entry ?? []).flatMap(e => (e.changes ?? []).flatMap(c => c.value?.statuses ?? []));
}

export function createHandler(config, send = globalThis.fetch) {
  const seen = new Set();
  return async (req, res) => {
    const url = new URL(req.url, 'http://localhost');
    if (url.pathname !== '/webhook') { res.writeHead(404).end(); return; }
    if (req.method === 'GET') {
      const ok = url.searchParams.get('hub.mode') === 'subscribe' &&
        url.searchParams.get('hub.verify_token') === config.verifyToken;
      res.writeHead(ok ? 200 : 403, { 'Content-Type': 'text/plain' })
        .end(ok ? url.searchParams.get('hub.challenge') ?? '' : 'Forbidden');
      return;
    }
    if (req.method !== 'POST') { res.writeHead(405).end(); return; }
    const chunks = [];
    for await (const chunk of req) {
      chunks.push(chunk);
      if (chunks.reduce((n, b) => n + b.length, 0) > 1024 * 1024) {
        res.writeHead(413).end(); return;
      }
    }
    const raw = Buffer.concat(chunks);
    if (!validSignature(raw, req.headers['x-hub-signature-256'], config.appSecret)) {
      res.writeHead(403).end(); return;
    }
    let body;
    try { body = JSON.parse(raw.toString('utf8')); }
    catch { res.writeHead(400).end(); return; }
    // Match the outgoing test message ID before treating a status as evidence of delivery.
    if (config.outboundTestId) {
      for (const status of statusesFrom(body)) {
        if (status.id === config.outboundTestId &&
          ['sent', 'delivered', 'read', 'failed'].includes(status.status)) {
          console.log(JSON.stringify({ event: 'test_delivery_status',
            message_id: status.id, status: status.status,
            timestamp: status.timestamp ?? null }));
        }
      }
    }
    // Only a user-initiated message from the explicitly approved test number can trigger one reply.
    const candidates = messagesFrom(body).filter(m =>
      m.from === config.allowedWaId && m.type === 'text' &&
      m.text?.body?.trim().toLowerCase() === 'demo' && m.id && !seen.has(m.id));
    res.writeHead(200, { 'Content-Type': 'text/plain' }).end('EVENT_RECEIVED');
    if (!config.autoReply) return;
    for (const m of candidates) {
      seen.add(m.id);
      try {
        const result = await send(`https://graph.facebook.com/${config.graphVersion}/${config.phoneNumberId}/messages`, {
          method: 'POST',
          headers: { Authorization: `Bearer ${config.token}`, 'Content-Type': 'application/json' },
          body: JSON.stringify({ messaging_product: 'whatsapp', to: m.from, type: 'text',
            text: { body: 'Kavrix test received. A human will review any real enquiry. No booking or quote is confirmed.' } }),
        });
        console.log(JSON.stringify({ event: 'test_reply', accepted: result.ok, status: result.status, inbound_id: m.id }));
      } catch (error) {
        console.error(JSON.stringify({ event: 'test_reply_error', inbound_id: m.id, error: error.message }));
      }
    }
  };
}

if (process.argv[1] && import.meta.url === new URL(`file://${process.argv[1]}`).href) {
  const config = {
    verifyToken: process.env.WEBHOOK_VERIFY_TOKEN, appSecret: process.env.META_APP_SECRET,
    token: process.env.META_TOKEN, phoneNumberId: process.env.META_PHONE_NUMBER_ID,
    graphVersion: process.env.GRAPH_VERSION, allowedWaId: process.env.ALLOWED_TEST_WA_ID,
    autoReply: process.env.AUTO_REPLY === 'true',
    outboundTestId: process.env.OUTBOUND_TEST_MESSAGE_ID,
  };
  if (![config.verifyToken, config.appSecret, config.token, config.phoneNumberId,
    config.graphVersion, config.allowedWaId].every(Boolean) ||
    !/^v\d+\.\d+$/.test(config.graphVersion) || !/^\d{6,15}$/.test(config.allowedWaId)) {
    console.error('Set webhook token, app secret, Meta token, phone ID, Graph version and allowed test WA ID.');
    process.exit(2);
  }
  createServer(createHandler(config)).listen(Number(process.env.PORT || 3000), '127.0.0.1', () =>
    console.log('Webhook listening locally; publish through a trusted HTTPS deployment before Meta verification.'));
}
