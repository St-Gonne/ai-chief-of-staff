# AI Chief of Staff

The design and operating rules for a personal AI assistant backed by plain files.
It brings together commitments, meeting context and daily planning so I do not
have to reconstruct every thread from memory.

**Public scope:** architecture notes, sanitized templates and an index-generation
script. This is not a packaged assistant you can install. The published account
of daily use started in July 2026; the rules were last brought up to date on 20 October 2026.

Start with [the failures that changed the rules](docs/WHAT_WENT_WRONG.md),
[the templates](templates/), or [the build guide](docs/BUILD_YOUR_OWN.md).
Private records stay outside this repository. The [license](LICENSE.md) permits
reading and sharing with credit but restricts commercial use and modified
redistribution; this is not an open-source software license.

## What it does for me (and could do for anyone juggling too much)

The value isn't any single feature, it's the loops:

- **The Daily Briefing.** Every morning I type two words. Behind the scenes it reads my goals, pulls overnight meeting intelligence, walks my commitment ledger and checks my calendar. What I see is one screen: one move for my main project, one move for money, today's calendar, and how I slept. It used to be a full report, and I stopped opening it ([why](docs/WHAT_WENT_WRONG.md)). Everything we agree on gets written back to files and committed before the day moves on.
- **Pre-meeting prep.** Before an important call it builds me a prep doc: who the person is, the full history of the thread, what I want out of it, what to watch for. All from the vault's memory, not from me trying to remember.
- **Post-meeting dissection.** Once the meeting intelligence system processes a call, we sit with it. What actually happened, what I committed to, where I read the room right or wrong. The AI gives me feedback like a chief of staff would, because it has the record and it has context on me.
- **Coaching on me, from real data.** It knows my patterns... where I stall, what I avoid, what I'm genuinely good at. It's caught me gating easy tasks behind hard ones and called it out by name. The plan is to grow this into a proper training loop (I call mine Frame Gym) so managing my weaknesses and doubling down on strengths becomes a daily practice, not a yearly resolution.
- **The Weekly Board Meeting.** A weekly review where the real sweep happens: everything gone stale, with the full count. Then we zoom out: are the goals still the right goals, whats drifting, what got edited three times this month and why. Short term work checked against long term direction, so the AI and I stay pointed at the same big picture.
- **The trackers.** A 30,000-feet portfolio view of every active lane, an application tracker that updates itself as part of the morning routine, health metrics in the same ledger as deals. The point is one glance answers "where does everything stand".

## Repository status

This repo documents the architecture and operating rules of a working system I use daily. The real vault contains private personal, family, health and business information and will not be published. What's public is sanitized system-design documents, the governance rules, an explanation of how the system is built and maintained, and now the templates plus one working script. Work in progress, still not something you install.

New since the first version: [what went wrong](docs/WHAT_WENT_WRONG.md), the failures that actually wrote the rules. [Why a file vault](docs/WHY_A_FILE_VAULT.md), and why not a vector database, Obsidian, or one of the agent memory frameworks. [Build your own](docs/BUILD_YOUR_OWN.md). The [templates](templates/) I use. And the [index generator](scripts/generate_index.py), the first code I've published here.

Updated October 2026: the [standing instructions](docs/OPERATING_RULES.md) now match the working system, and [what went wrong](docs/WHAT_WENT_WRONG.md) has five more failures from August to October.

## Under the hood: why a file vault

I run several professional tracks in parallel and my working memory doesn't hold a hundred threads. Anything that wasn't captured with near-zero effort was getting lost. Chat AI is great at thinking but forgets everything between sessions... so the fix was to make the memory live in plain files on disk, and have the AI operate the files. Calendar and email are wired in through connectors, and the meeting intelligence system feeds it context the other way.

Longer version of that reasoning, including what I deliberately left out and where I think the approach stops working: [docs/WHY_A_FILE_VAULT.md](docs/WHY_A_FILE_VAULT.md).

## The rules that make it trustworthy

- Every written claim carries a tag saying where it came from: I said it, a meeting record says it, or the AI inferred it. A tag never upgrades silently.
- If the vault doesn't know something, it gets marked as a gap. Guessing is not allowed.
- If two sources contradict each other it gets flagged as a conflict and I resolve it. The AI never silently overwrites.
- The AI can only edit certain folders, and raw records are read-only to it. There's exactly one sanctioned file it may write into the meeting system's territory, generated by a script that fails safely if the content grows past a hard cap.
- Small git commits all day, so nothing is ever lost and every change can be audited after the fact.
- All outbound messages and anything involving money need my explicit approval. The AI drafts, I send.
- Nothing gets deleted without my yes for that one file, and even then it moves to an archive.
- Before the AI tells me something I might act on, it checks twice in two different ways and shows me what it ran. I judge the evidence, not how sure it sounds.

## The failures are the evidence

The rules above sound obvious written down. They weren't. Each came out of something breaking: an AI reporting three weeks of transcripts lost when they were sitting in a folder it had read days earlier, the two AIs disagreeing on a count where the audit script was the thing at fault, a carefully curated context file that the receiving system was throwing away unread. Those are in [docs/WHAT_WENT_WRONG.md](docs/WHAT_WENT_WRONG.md), with the mechanics.

Worth reading before the rules, honestly. Every one of them is an AI being confidently wrong, or me being wrong, and none were caught by the AI that made the error checking its own work.

## Who wrote what

Claude drafts almost everything here, including most of the wording of the operating rules. The decisions are mine: what the AI may touch, what always needs my approval, what gets flagged versus quietly fixed, and which of its recommendations I've rejected (there's a record of those too).

Codex helped me [revise the public overview](https://github.com/St-Gonne/ai-chief-of-staff/pull/1) so readers could tell what was running and when I'd last checked it.
Codex also contributed the [index fix](https://github.com/St-Gonne/ai-chief-of-staff/pull/3)
that keeps generated content out of the source counts.

[docs/OPERATING_RULES.md](docs/OPERATING_RULES.md) is a generalized version of the actual standing instructions the AI reads at the start of every session, with my personal data and named relationships taken out.

And if you want the real thing: [docs/OPERATING_LAW.md](docs/OPERATING_LAW.md) is the full operating law behind those instructions, copied from the working vault with exactly two lines redacted (the ledger examples named real people and a real deal) and my name swapped for "the owner". That file hasn't changed since July; a note at its top says which parts were replaced since. It's the counterpart to the meeting system's control file... the conflict-resolution protocol, the provenance rules where AI-inferred claims decay unless confirmed, the vault's own health metrics, and the ladder by which the AI earns autonomy one category at a time.

## Why health lives in the same system

The vault tracks my health alongside my work. A four-number daily check-in, meds tracking, doctor's orders logged as commitments with reminders, all sitting in the same ledger as my deals. That's deliberate. For anyone juggling a lot of parallel threads (ADHD included, that's me), health routines are usually the first thing that drops. They matter, they just live in some separate app nobody opens. Putting them in the system that already reminds me about everything else means following a treatment plan stops depending on memory.

Where this is heading: connect my watch (maybe a smart ring later) so the daily numbers log themselves, then bring in medical reports and doctors notes, so the system can quietly check I'm actually following the plan while it tracks everything else I'm doing.

## License

Read it, learn from it, share it with credit. Not open source though: no commercial use and no modified redistribution without permission. Details in [LICENSE.md](LICENSE.md).
