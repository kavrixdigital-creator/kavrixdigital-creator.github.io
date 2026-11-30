// Offline readiness check. Never calls Meta, prints secrets or sends a message.
export function check(env) {
  const required = ['META_TOKEN', 'META_PHONE_NUMBER_ID', 'TEST_RECIPIENT', 'GRAPH_VERSION'];
  const missing = required.filter(key => !env[key]);
  const invalid = [];
  if (env.META_PHONE_NUMBER_ID && !/^\d{5,25}$/.test(env.META_PHONE_NUMBER_ID)) invalid.push('META_PHONE_NUMBER_ID');
  if (env.TEST_RECIPIENT && !/^\d{6,15}$/.test(env.TEST_RECIPIENT)) invalid.push('TEST_RECIPIENT');
  if (env.GRAPH_VERSION && !/^v\d+\.\d+$/.test(env.GRAPH_VERSION)) invalid.push('GRAPH_VERSION');
  if (env.ALLOWED_TEST_WA_ID && env.TEST_RECIPIENT &&
      env.ALLOWED_TEST_WA_ID !== env.TEST_RECIPIENT) invalid.push('ALLOWED_TEST_WA_ID mismatch');
  const webhookRequired = ['WEBHOOK_VERIFY_TOKEN', 'META_APP_SECRET', 'ALLOWED_TEST_WA_ID', 'WEBHOOK_CALLBACK_URL'];
  const webhookMissing = webhookRequired.filter(key => !env[key]);
  if (env.WEBHOOK_CALLBACK_URL) {
    try {
      const callback = new URL(env.WEBHOOK_CALLBACK_URL);
      if (callback.protocol !== 'https:' || callback.pathname !== '/webhook') invalid.push('WEBHOOK_CALLBACK_URL');
    } catch { invalid.push('WEBHOOK_CALLBACK_URL'); }
  }
  return {
    sender: missing.length || invalid.length ? 'not ready' : 'environment shape ready; Meta access unverified',
    webhook: webhookMissing.length || invalid.length ? 'not ready' : 'configuration shape ready; public callback unverified',
    missing, webhookMissing, invalid,
    liveMessageSent: false, handsetDeliveryVerified: false,
  };
}

if (process.argv[1] && import.meta.url === new URL(`file://${process.argv[1]}`).href) {
  const result = check(process.env);
  console.log(JSON.stringify(result, null, 2));
  if (result.sender === 'not ready' || result.invalid.length) process.exitCode = 2;
}
