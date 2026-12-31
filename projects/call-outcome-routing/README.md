# Sales calls sorted by AI, with a different follow-up for each outcome

<picture>
  <source media="(max-width: 767px)" srcset="panels/banner_phone.svg">
  <img src="panels/banner.svg" alt="Who: the sales team at a UK outdoor wellness manufacturer. I designed and built it. What: it reads every sales call, decides how it ended and writes it up in the CRM. When: July to December 2026, on my own server from October. How: AI gets written rules and a fixed list of outcomes to choose from. Why: calls were not written up, so promises were forgotten and leads went cold." width="100%">
</picture>

## The problem

After each call, someone was meant to note what was said, what was promised and when to follow up. It was not happening. The CRM recorded and transcribed the calls, but its workflows could not read the transcripts, so nothing could act on them.

## How it works

<picture>
  <source media="(max-width: 767px)" srcset="panels/flow_phone.svg">
  <img src="panels/flow.svg" alt="How it works. A call ends and is transcribed. AI applies the written rules, and voicemails skip the AI and go back on the call list. Confirmed gets a thank you, then the deposit link. Thinking gets two days, then a friendly WhatsApp. No gets something else offered, then emails at 8 and 12 weeks. Unclear goes to a person, so nobody has to guess." width="100%">
</picture>

## The rules

The AI cannot make up its own categories. It has to choose from a fixed list, and each outcome has a written definition of what must have been said on the call.

| Outcome | What must be in the call |
|---|---|
| **Confirmed** | The customer agreed to a real step: a design call, an estimate, a showroom visit, a deposit or an order. |
| **Thinking** | Still interested but nothing booked. They want to think, ask a partner, wait for a budget or be called back. |
| **No** | Not interested, bought elsewhere, wrong number or asked not to be contacted. |
| **Unclear** | No next step was agreed, or the line dropped. Any answer outside the list also lands here. |

If the AI cannot tell what happened, the call is marked unclear and a person is told. It is not pushed to guess. This is called rule-based classification with a fallback.

## What happened after each outcome

I built separate follow-up workflows, because someone who said yes and someone who said no should not get the same messages.

- **Confirmed:** a thank you message, a look at the workshop, then the deposit link.
- **Thinking:** two days to think, then a friendly WhatsApp, then an email. I also used what they said on the call to write proposals that answered their own questions.
- **No:** a suggestion for a different product, then a break, then emails at 8 and 12 weeks.
- **Unclear:** an alert to the team, and a second alert if nobody had dealt with it after 48 hours.

Automatic messages stopped whenever a customer was already chatting to the team.

## Problems I hit

- **The CRM hid the transcripts from its own workflows.** I tested six possible fields and all came back blank, so I fetched transcripts through the API.
- **Calls went missing for six days.** A filter had been added that only let a call through if its outcome was already filled in, and this system is what fills it in. I found it, removed it and wrote up the missed calls by hand.
- **The Zapier version got expensive.** It had grown to 20 steps and was on track for about $60 a day in extra charges. I rebuilt it on my own server, where it ran on the free plan.

## What changed

<picture>
  <source media="(max-width: 767px)" srcset="panels/result_phone.svg">
  <img src="panels/result.svg" alt="On day one the new server wrote up 59 of 59 calls correctly. Before, it was heading for $60 a day in extra Zapier charges. After I rebuilt it, it ran on the free plan of my own server." width="100%">
</picture>

- On its first day on the new server it wrote up 59 of 59 calls correctly.
- Every write-up has the same layout: outcome, product, objections, next contact, what we promised and what the customer will do.
- If a write-up fails, it tries again and then alerts me.

## What is live

The follow-up workflows were built for one ad campaign and were retired when that campaign was replaced. The call reading moved to the new server and ran there until late December 2026, when the team switched to another tool for call notes. The server still picks out the promises made on each call and turns them into tasks.

## Built with

GoHighLevel, Zapier, JavaScript, TypeScript, Cloudflare Workers, Workers AI, webhooks, WhatsApp

## See the code

The call reader is in my public repository, with placeholder names: [calls.ts](https://github.com/nik-nasty/gohighlevel-mcp/blob/main/src/calls.ts)

[Back to my profile](https://github.com/nik-nasty)
