# Promises kept: an AI agent that checks we did what we said

<picture>
  <source media="(max-width: 767px)" srcset="panels/banner_phone.svg">
  <img src="panels/banner.svg" alt="Who: the sales team at a UK outdoor wellness manufacturer. I designed and built it. What: an agent that lists what we promised on each call, then checks whether we did it. When: started August 2026, this version December 2026. How: AI must quote the words that prove each promise, then it looks for the message or call that kept it. Why: a small promise is easy to make on a call, and easy to forget." width="100%">
</picture>

## The problem

Sales calls are full of small promises: a brochure, some photos, a price, a call back on Monday. Nobody was tracking them. A customer who is still waiting for photos does not usually complain. They go quiet.

## How it works

<picture>
  <source media="(max-width: 767px)" srcset="panels/flow_phone.svg">
  <img src="panels/flow.svg" alt="How it works. Read the call, list each promise with the exact words as proof, check the quote is really in the transcript, then look for what a person sent or did afterwards. A promise ends up thrown away if there is no proof, kept, or reported as not seen after a full working day." width="100%">
</picture>

## How it avoids false alarms

AI can invent things, so I do not take its word for it.

<picture>
  <source media="(max-width: 767px)" srcset="panels/result_phone.svg">
  <img src="panels/result.svg" alt="Four checks against false alarms: the quote must match, a person must do it, a file means a file, and a call means a call." width="100%">
</picture>

- **Every promise needs proof.** The AI must copy the words from the call. The code checks that quote against the transcript and drops the promise if it does not match.
- **Automatic messages do not count.** Only something a person sent can keep a promise.
- **A promised file needs a file.** If we said we would send photos, there must be an attachment or a real link. The website link in an email signature is ignored.
- **A promised call needs a call.** It has to be a later call of at least one minute.
- **It says "not seen", never "not done".** Someone may have replied from their own phone, which the agent cannot see.

## Decisions I made

- **It is read only.** It never messages a customer and never changes a customer's record. An earlier version drafted the follow-ups for approval. I replaced it with this one, because a checker should not also be the one doing the work.
- **It works in working hours.** A promise made on Friday afternoon is not late on Saturday.
- **It has a dry run.** I can test it as often as I like without it saving anything.

## How I used the results

The list told me what each customer had asked for in their own words. For people who were still thinking, I used that to design proposals around their call and not a standard template.

## What is live

Promises from calls appear as tasks on the sales dashboard. The automatic check described here is built and runs on demand. Its hourly schedule is built but switched off.

## Built with

TypeScript, Cloudflare Workers, Workers AI (Llama 3.3 70B), GoHighLevel API, Claude

## About this page

This is a write-up. The agent reads real customer calls, so its code stays private. It works alongside the [call outcome system](../call-outcome-routing).

[Back to my profile](https://github.com/nik-nasty)
