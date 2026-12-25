# AI Marketing Agency OS

Automated platform for lead generation, cold outreach (compliant), AI asset previews, website build/deploy, Google/Facebook Ads, and local SEO on autopilot.

## Architecture

1. **Lead Generator**: Integrates with your existing lead gen (webhooks, CSV, Google Maps scrape stubs, etc.).
2. **Outreach Engine**: SMS (Twilio) + Email (SendGrid) auto responders. **Must comply with TCPA, CAN-SPAM, GDPR. No unsolicited cold spam.** Use opt-in lists or prior consent.
3. **AI Asset Preview Agent**: Generates mockups (logos, site previews, ad creatives) using image gen models.
4. **Conversion Trigger**: On paid status → Auto build website (Next.js/Vercel templates), deploy, launch Ads campaigns (Google Ads API / Meta), Local SEO (GBP API, citations).

## Stack Recommendation
- Frontend/Dashboard: Next.js on Vercel
- Backend: Serverless functions or FastAPI
- CRM: Integrate GoHighLevel or custom Postgres
- AI: Grok / Claude / OpenAI for agents
- Comms: Twilio + SendGrid
- Deploy: Vercel for sites
- Ads/SEO: Official APIs + n8n for orchestration

## Setup
1. Clone repo
2. Add API keys to .env (Twilio, SendGrid, Google, Meta, Vercel)
3. Configure lead webhook
4. Deploy dashboard to Vercel

## Legal Warning
Cold SMS in the US requires prior express written consent under TCPA. Unsolicited email has CAN-SPAM rules. Always obtain consent, provide opt-out, and consult legal counsel before automating outreach.

## Next Steps
- Add your lead generator integration
- Implement AI agents with tool use
- Connect paid conversion webhooks (Stripe)
- Build website templates
