import assert from 'node:assert/strict';
import { check } from './preflight.mjs';

const empty = check({});
assert.equal(empty.sender, 'not ready');
assert.equal(empty.liveMessageSent, false);
assert.ok(empty.missing.includes('META_TOKEN'));
const ready = check({
  META_TOKEN: 'local-dummy-secret', META_PHONE_NUMBER_ID: '123456789',
  TEST_RECIPIENT: '15551234567', GRAPH_VERSION: 'v27.0',
  WEBHOOK_VERIFY_TOKEN: 'local-dummy', META_APP_SECRET: 'local-dummy',
  ALLOWED_TEST_WA_ID: '15551234567',
  WEBHOOK_CALLBACK_URL: 'https://example.test/webhook',
});
assert.match(ready.sender, /shape ready/);
assert.match(ready.webhook, /unverified/);
assert.equal(JSON.stringify(ready).includes('local-dummy-secret'), false);
assert.ok(check({ META_PHONE_NUMBER_ID: 'not-a-number', TEST_RECIPIENT: 'abc',
  GRAPH_VERSION: 'latest' }).invalid.length === 3);
assert.ok(check({ TEST_RECIPIENT: '15551234567', ALLOWED_TEST_WA_ID: '15550000000' })
  .invalid.includes('ALLOWED_TEST_WA_ID mismatch'));
console.log('Offline preflight checks passed; no Meta call or message sent.');
