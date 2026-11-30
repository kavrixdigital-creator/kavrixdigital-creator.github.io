# Meta WhatsApp Cloud API test harness

Executable Node.js test of Meta's official WhatsApp Business Platform API. It is **not** a simulated website. No dependencies, paid service or credentials are included. The source does not prove that a live WhatsApp test has occurred.

## Real test sequence (business-owned account and consenting test number only)

1. In Meta for Developers, create/select a WhatsApp app and use its test phone number. Add an approved recipient number in the API setup panel. Copy the temporary token and phone-number ID privately. Check the current Graph API version shown there.
   Before any send, run `node preflight.mjs`. It checks required environment variable names and value formats offline without printing token values. A "shape ready" result does not verify Meta access or recipient approval. Run `node preflight.test.mjs` to check this guard locally.
2. Export `META_TOKEN`, `META_PHONE_NUMBER_ID`, `TEST_RECIPIENT` (digits only) and `GRAPH_VERSION`. Run `node send-hello.mjs`. It posts Meta's official `hello_world` template to `/{PHONE_NUMBER_ID}/messages` and prints the response message ID. An API acceptance is distinct from handset delivery. Copy the returned message ID privately into `OUTBOUND_TEST_MESSAGE_ID` for the webhook stage; check the handset too.
3. To test inbound automation, set `WEBHOOK_VERIFY_TOKEN`, `META_APP_SECRET`, `ALLOWED_TEST_WA_ID` (the same consenting recipient), and the variables above. Host `webhook.mjs` behind a trusted public HTTPS endpoint with `/webhook` mapped to the Node server. The local server binds `127.0.0.1`; configure the trusted reverse proxy or deployment, then subscribe to WhatsApp `messages` in Meta's dashboard. Do not expose a local port directly. Initially leave `AUTO_REPLY` unset to verify events without sending. Subscribe to the `messages` webhook field: when Meta sends a signed `sent`, `delivered`, `read` or `failed` status matching `OUTBOUND_TEST_MESSAGE_ID`, the server logs that status without the recipient number. An API ID alone is never delivery proof.
4. Once Meta verifies the callback, set `AUTO_REPLY=true`. Send `demo` **from the approved recipient** to the Meta test number within the customer-service window. One human-review acknowledgement should be sent back. Verify handset receipt and the Meta status webhook. Replayed inbound IDs are ignored in process memory; use durable deduplication before production.

No customer data is stored by this harness. It only logs event IDs and acceptance status. Never commit tokens or an app secret. The reply is restricted to one allowlisted test sender and one exact keyword; never use it for unsolicited outreach. Stop the test server afterward.

Run `node webhook.test.mjs` for local signature, allowlist, deduplication and status-callback checks. These checks never contact Meta. A real test remains blocked until a Meta app, token, test phone and approved recipient are available, plus a public HTTPS callback for inbound automation.

Official references: [Meta WhatsApp API overview](https://developers.facebook.com/documentation/business-messaging/whatsapp/overview/), [webhook verification and signature](https://developers.facebook.com/docs/graph-api/webhooks/getting-started/).

MIT license; see `LICENSE` in this folder.
