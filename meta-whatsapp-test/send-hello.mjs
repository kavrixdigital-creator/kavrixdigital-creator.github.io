// Send Meta's official hello_world template to one approved test recipient.
const { META_TOKEN, META_PHONE_NUMBER_ID, TEST_RECIPIENT, GRAPH_VERSION } = process.env;
if (![META_TOKEN, META_PHONE_NUMBER_ID, TEST_RECIPIENT, GRAPH_VERSION].every(Boolean)) {
  console.error('Set META_TOKEN, META_PHONE_NUMBER_ID, TEST_RECIPIENT and GRAPH_VERSION.');
  process.exit(2);
}
if (!/^v\d+\.\d+$/.test(GRAPH_VERSION) || !/^\d{6,15}$/.test(TEST_RECIPIENT)) {
  console.error('Use a Graph version such as v27.0 and a digits-only approved test number.');
  process.exit(2);
}
const endpoint = `https://graph.facebook.com/${GRAPH_VERSION}/${encodeURIComponent(META_PHONE_NUMBER_ID)}/messages`;
const result = await fetch(endpoint, {
  method: 'POST',
  headers: { Authorization: `Bearer ${META_TOKEN}`, 'Content-Type': 'application/json' },
  body: JSON.stringify({
    messaging_product: 'whatsapp', to: TEST_RECIPIENT, type: 'template',
    template: { name: 'hello_world', language: { code: 'en_US' } },
  }),
});
const body = await result.json();
if (!result.ok) {
  console.error('Meta rejected the test:', JSON.stringify({ status: result.status, error: body.error }));
  process.exit(1);
}
console.log(JSON.stringify({ status: result.status, message_id: body.messages?.[0]?.id ?? null,
  recipient: TEST_RECIPIENT, note: 'API acceptance does not prove handset delivery.' }));
