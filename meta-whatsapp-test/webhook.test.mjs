import assert from 'node:assert/strict';
import { createHmac } from 'node:crypto';
import { createServer } from 'node:http';
import { createHandler, validSignature, messagesFrom, statusesFrom } from './webhook.mjs';

const secret = 'local-test-only';
const raw = Buffer.from(JSON.stringify({ entry: [{ changes: [{ value: { messages: [
  { id: 'm1', from: '15551234567', type: 'text', text: { body: 'demo' } },
] } }] }] }));
const signature = 'sha256=' + createHmac('sha256', secret).update(raw).digest('hex');
assert.equal(validSignature(raw, signature, secret), true);
assert.equal(validSignature(raw, signature.slice(0, -1) + '0', secret), false);
assert.equal(messagesFrom(JSON.parse(raw)).length, 1);
const delivery = { entry: [{ changes: [{ value: { statuses: [
  { id: 'wamid.test', status: 'delivered', timestamp: '123' },
] } }] }] };
assert.equal(statusesFrom(delivery)[0].status, 'delivered');
let sent = 0;
const handler = createHandler({ verifyToken: 'verify-test', appSecret: secret,
  allowedWaId: '15551234567', autoReply: true, graphVersion: 'v27.0',
  phoneNumberId: 'test', token: 'test' }, async () => { sent++; return { ok: true, status: 200 }; });
const server = createServer(handler).listen(0, '127.0.0.1');
await new Promise(resolve => server.once('listening', resolve));
const base = `http://127.0.0.1:${server.address().port}`;
try {
  assert.equal((await fetch(base + '/webhook?hub.mode=subscribe&hub.verify_token=verify-test&hub.challenge=123')).status, 200);
  assert.equal((await fetch(base + '/webhook?hub.mode=subscribe&hub.verify_token=wrong&hub.challenge=123')).status, 403);
  assert.equal((await fetch(base + '/webhook', { method: 'POST', body: raw })).status, 403);
  assert.equal((await fetch(base + '/webhook', { method: 'POST', body: raw, headers: { 'x-hub-signature-256': signature } })).status, 200);
  assert.equal(sent, 1);
  await fetch(base + '/webhook', { method: 'POST', body: raw, headers: { 'x-hub-signature-256': signature } });
  assert.equal(sent, 1, 'replayed event must not send again');
  for (const altered of [
    { id: 'm2', from: '15557654321', type: 'text', text: { body: 'demo' } },
    { id: 'm3', from: '15551234567', type: 'text', text: { body: 'anything else' } },
  ]) {
    const other = Buffer.from(JSON.stringify({ entry: [{ changes: [{ value: { messages: [altered] } }] }] }));
    const signed = 'sha256=' + createHmac('sha256', secret).update(other).digest('hex');
    assert.equal((await fetch(base + '/webhook', { method: 'POST', body: other,
      headers: { 'x-hub-signature-256': signed } })).status, 200);
  }
  assert.equal(sent, 1, 'unapproved senders and keywords must not send');
  const statusHandler = createHandler({ verifyToken: 'verify-test', appSecret: secret,
    allowedWaId: '15551234567', autoReply: false, outboundTestId: 'wamid.test' });
  const statusServer = createServer(statusHandler).listen(0, '127.0.0.1');
  await new Promise(resolve => statusServer.once('listening', resolve));
  const logs = [], originalLog = console.log;
  try {
    console.log = line => logs.push(JSON.parse(line));
    const statusRaw = Buffer.from(JSON.stringify(delivery));
    const signed = 'sha256=' + createHmac('sha256', secret).update(statusRaw).digest('hex');
    const resp = await fetch(`http://127.0.0.1:${statusServer.address().port}/webhook`, {
      method: 'POST', body: statusRaw, headers: { 'x-hub-signature-256': signed } });
    assert.equal(resp.status, 200);
    assert.deepEqual(logs, [{ event: 'test_delivery_status', message_id: 'wamid.test',
      status: 'delivered', timestamp: '123' }]);
  } finally { console.log = originalLog; statusServer.close(); }
  console.log('Webhook verification, signature and dedup checks passed. No Meta API call made.');
} finally { server.close(); }
