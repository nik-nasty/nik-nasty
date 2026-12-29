# Promises kept: an AI agent that checks we did what we said

<table>
<tr><td><b>Who</b></td><td>The sales team at a UK outdoor wellness manufacturer. I designed and built it.</td></tr>
<tr><td><b>What</b></td><td>An agent that lists what we promised on each sales call, then checks whether we did it.</td></tr>
<tr><td><b>When</b></td><td>Started August 2026. Current version December 2026.</td></tr>
<tr><td><b>How</b></td><td>AI finds each promise and must quote the words that prove it. The agent then looks for a message or call that kept it.</td></tr>
<tr><td><b>Why</b></td><td>"I'll send you those photos" is easy to say on a call and easy to forget. Customers notice.</td></tr>
</table>

## The problem

Sales calls are full of small promises: a brochure, some photos, a price, a call back on Monday. Nobody was tracking them. A customer who is still waiting for photos does not usually complain. They go quiet.

## How it works

```mermaid
flowchart TD
    A["Call transcript"] --> B["AI lists each promise<br/>with the exact quote"]
    B --> C{"Is the quote really<br/>in the transcript?"}
    C -- "No" --> D["Thrown away"]
    C -- "Yes" --> E["Look at what a person<br/>sent or did afterwards"]
    E --> F{"Was it kept?"}
    F -- "Yes" --> G["Marked done,<br/>with how and when"]
    F -- "Not seen after a<br/>full working day" --> H["Reported"]
```

## How it avoids false alarms

AI can invent things, so I do not take its word for it.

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
