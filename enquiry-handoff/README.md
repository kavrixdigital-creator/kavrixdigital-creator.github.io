# Service enquiry handoff — fictional interactive demo

[Try the live browser demo](https://kavrixdigital-creator.github.io/enquiry-handoff/)

A small, dependency-free, open-source example of a staff-reviewed enquiry workflow. It has four fictional requests: routine, incomplete, duplicate and urgent. It creates a status and next action, prepares an acknowledgement only when the fictional consent flag permits it, and never sends anything. No contact data is stored or transmitted. The urgent path refers to a staffed phone channel; this is not an emergency service.

## Run locally

Serve this directory as static files (for example `python3 -m http.server 8000`), then open `/enquiry-handoff/`. Run the business-rule checks with `node enquiry-handoff/workflow.test.mjs` from the repository root. No dependencies or API keys are needed.

## Reuse for a real pilot

1. Confirm the customer's existing intake channels, business rules, opt-in wording, retention policy and human owner.
2. Map fields `id`, `service`, `area`, `channel`, `consent`, `urgency`, `missing`, `duplicate`. Deduplicate against the client's own record before an action is taken.
3. Put real request data in a private, access-controlled store owned by the client; never use this public static page for real customer data.
4. Have staff review wording, urgency, availability and quotes. Log approval and channel consent. Add secure delivery only after an end-to-end test with the client's own accounts.

## Free tooling routes researched 29 Nov 2026

| Route | What is actually free or testable | Boundary |
| --- | --- | --- |
| [Landbot](https://landbot.io/pricing) | Free builder and test WhatsApp number; a 14-day trial can test a connected number. | A connected personal/business number stops working after trial on the free plan; production WhatsApp requires an eligible paid plan and messaging fees. Do not sell it as a permanently free WhatsApp deployment. |
| [Make](https://www.make.com/en/pricing) | Free plan: up to 1,000 credits/month, two active scenarios, 15-minute minimum scheduled interval; [custom webhooks](https://help.make.com/webhooks) can trigger instantly. | Each module usually consumes credits. A webhook URL alone is not an authenticated WhatsApp channel; secure it, validate inputs and avoid forwarding private data to a public sheet. |
| [Meta WhatsApp Cloud API](https://developers.facebook.com/documentation/business-messaging/whatsapp/overview) | Official API and Meta [test flow](https://www.postman.com/meta/whatsapp-business-platform/documentation/wlk6lh4/whatsapp-cloud-api) for a developer account. | Requires a Meta business portfolio, WABA, number, token and webhook. [Meta's current FAQ](https://whatsappbusiness.com/resources/faq/) says the first 1,000 service messages per number each month are free; other categories and higher volume can be charged. Never put tokens in this public repo. |

**Suggested low-cost pilot:** start with this browser-only demonstration, then use a client-owned form and staff review. For a real WhatsApp proof, use a controlled Landbot test number or Meta test WABA after account access. Keep opt-in and cost boundaries visible. No external workflow has been connected or tested by this repository.

MIT license, © 2026 Abdullah Khurram.
