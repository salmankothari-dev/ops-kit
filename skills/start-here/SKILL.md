---
name: start-here
description: Run this first when a founder or an ops, people or finance lead asks for help with anything in this kit. It places the company by size, picks the skill that fits the request, keeps the questions to one message and writes the company's facts down once.
---

# Start here

## Before you start

Use this skill when `work/company.md` doesn't exist yet, or when the founder brings a new request.

## Steps

1. Read `AGENTS.md`, then the table under "Start with your size" in `README.md`.
2. Read everything the founder gave you and note each fact with a source tag. Note today's date too, because the 90-day lists and the two-week rule depend on it. Don't write any file yet.
3. Find the request in the table in `AGENTS.md` and pick the skill in that row. If the founder named several things, each one gets its draft. If a single ask fits two rows, pick the one with a date or a deal attached and list the other as next.
4. Read that skill and the guide it names. Work out which of its inputs you don't have.
5. Ask your questions in one message, five at most. If you don't know the headcount, ask it first, because it decides the size. If the founder says "just go", skip the questions.
6. Write `work/company.md`: what the company sells in a sentence, headcount and where people are, who runs payroll, the books and legal, the systems in use, and what the founder asked for. Tag every fact, and mark what's missing `[unknown: who would know]`. Say the size (early, growing or scaling) on the line under the title. Count founders and employees for the size, and list contractors separately.
7. Run the skill. Stop after the drafts the founder asked for, unless their answers show something starting or due inside 30 days, in which case write that draft too.
8. Run `python3 tools/check_work.py` and fix what it reports. Trim a long draft once and then leave it.
9. Write `work/README.md`: what you wrote, the assumptions to confirm, the open questions grouped by who can answer them, and the one or two drafts you'd do next.

## Output

- `work/company.md`
- `work/README.md`
- The drafts the chosen skill writes

## Guardrails

- Never invent facts about the company. A blank with a name next to it is better than a guess.
- Use only the founder's own workspace and files. If connected accounts belong to someone else, leave them alone.
- One round of questions per run.
