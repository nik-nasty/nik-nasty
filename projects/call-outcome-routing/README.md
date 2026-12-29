# Sales calls sorted by AI, with a different follow-up for each outcome

<table>
<tr><td><b>Who</b></td><td>The sales team at a UK outdoor wellness manufacturer. I designed and built it.</td></tr>
<tr><td><b>What</b></td><td>A system that reads every sales call, decides how it ended, writes it up in the CRM and starts the right follow-up.</td></tr>
<tr><td><b>When</b></td><td>July 2026 onwards. Moved to my own server in October 2026.</td></tr>
<tr><td><b>How</b></td><td>The call transcript goes to an AI with written rules and a fixed list of outcomes. The outcome decides which workflow runs.</td></tr>
<tr><td><b>Why</b></td><td>Calls were not being written up, so promises were forgotten and leads went cold.</td></tr>
</table>

## The problem

After each call, someone was meant to note what was said, what was promised and when to follow up. It was not happening. The CRM recorded and transcribed the calls, but its workflows could not read the transcripts, so nothing could act on them.

## How it works

```mermaid
flowchart TD
    A["Call ends and is transcribed"] --> B{"Voicemail or<br/>real conversation?"}
    B -- "Voicemail" --> C["Task to call back"]
    B -- "Conversation" --> D["AI applies the written rules"]
    D --> E["Summary, tag and task<br/>written to the CRM"]
    E --> F["Confirmed"]
    E --> G["Thinking"]
    E --> H["No"]
    E --> I["Unclear"]
    F --> J["Thank you and next step"]
    G --> K["Check in after 2 days"]
    H --> L["Offer something else,<br/>then long-term follow-up"]
    I --> M["Alert a person"]
```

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

- On its first day on the new server it wrote up 59 of 59 calls correctly.
- Every write-up has the same layout: outcome, product, objections, next contact, what we promised and what the customer will do.
- If a write-up fails, it tries again and then alerts me.

## What is live

The follow-up workflows were built for one ad campaign and were retired when that campaign was replaced. The call reading carried on and moved to the new server.

## Built with

GoHighLevel, Zapier, JavaScript, TypeScript, Cloudflare Workers, Workers AI, webhooks, WhatsApp

## See the code

The call reader is in my public repository, with placeholder names: [calls.ts](https://github.com/nik-nasty/gohighlevel-mcp/blob/main/src/calls.ts)

[Back to my profile](https://github.com/nik-nasty)
