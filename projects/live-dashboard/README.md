# Live dashboard built from chat messages

<picture>
  <source media="(max-width: 767px)" srcset="panels/banner_phone.svg">
  <img src="panels/banner.svg" alt="Who: a UK outdoor wellness manufacturer that builds to order. I was the only systems person, working from South Africa. What: a daily dashboard and a build calendar that show where every sale and every build stands. When: October to December 2026. How: AI agents read the chats the team already has. Sync jobs bring in the order spreadsheets. Why: the team did not update records, so any normal dashboard would have shown the wrong numbers." width="100%">
</picture>

## The problem

The founder needed to know what had sold, who had paid a deposit and when each build was due. The CRM could not say, because nobody kept it up to date. The real information was in a WhatsApp build chat, in customer conversations and in two spreadsheets.

Asking people to fill in more records had not worked. So I left their habits alone and built a system that reads what they already write.

## How it works

<picture>
  <source media="(max-width: 767px)" srcset="panels/flow_phone.svg">
  <img src="panels/flow.svg" alt="How it works. The build chat agent reads the WhatsApp build chat and suggests changes, which I approve or reject. The conversation agent reads CRM conversations. Sync jobs read the order spreadsheets. All three go into a cross-check, which feeds the build calendar and the daily dashboard." width="100%">
</picture>

1. **The build chat agent** reads the WhatsApp group where the workshop says what is built, delivered and installed. Each weekday it matches messages to customers and suggests CRM updates, quoting the message, sender and date behind each one. If it is not sure who a message is about, it lists it as unmatched.
2. **The conversation agent** reads customer messages in the CRM and pulls out install dates and windows.
3. **The sync jobs** read the order book and the build queue, and match each row to a customer by order number, email, phone or name.
4. **The cross-check** compares the sources: has it sold, has the deposit been paid, and which date is right?
5. **The build calendar and dashboard** show the result.

## Which date wins

Different sources often gave different dates, so the calendar follows a fixed order:

1. A firm date on the build queue sheet.
2. A window the office gave the customer in a conversation.
3. If there is neither, an estimate of 8 to 12 weeks from the day the deposit was paid.

Estimates are a different colour from firm dates, so nobody mistakes a guess for a promise. If an estimate passes with no real date, it goes on a list for the office to sort out.

## Decisions I made

- **Nothing from the build chat changes without a person's yes.** That agent can only read and suggest. It never posts in the chat and never edits the CRM. I approve each change first.
- **Safe to run again.** Each calendar event gets its ID from the order and the type of date. Running the sync twice updates the same event and never adds a copy. This is called an idempotent sync.
- **It only touches its own events.** Every event it makes carries a hidden label, so anything a person typed in by hand is left alone.
- **Private details stay private.** The shared calendar shows the town and the first half of the postcode. It never shows phone numbers, emails or full addresses.
- **Bad dates are flagged.** A build date earlier than the order date is reported as a likely typo and kept off the calendar.

## What changed

<picture>
  <source media="(max-width: 767px)" srcset="panels/result_phone.svg">
  <img src="panels/result.svg" alt="The order book total became 12 times higher, because every deal now carries its full value and not only the deposit." width="100%">
</picture>

- The order book total on the dashboard became about 12 times higher, because deals now carried their full value and not only the deposit.
- The founder could check progress without asking anyone.

## What is live

As of December 2026, the calendar and order book syncs run on weekdays. The conversation agent was switched off that month and can be turned back on with one setting.

## Built with

GoHighLevel, TypeScript, Cloudflare Workers, Workers AI, Google Drive and Calendar APIs, WhatsApp, Claude scheduled agents

## About this page

This is a write-up. The live version holds customer data, so it stays private. A public version of the server, with placeholder names, is here: [gohighlevel-mcp](https://github.com/nik-nasty/gohighlevel-mcp)

[Back to my profile](https://github.com/nik-nasty)
