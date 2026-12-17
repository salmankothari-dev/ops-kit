---
name: office-search
description: Fill in the office search worksheet and say whether to get an office, renew or add a second one, from the Facilities module. Use when someone asks about an office, a lease, coworking space or a satellite office.
---

# Office search

## Before you start

Read `work/company.md` if it exists and use what's there before asking for anything. If it doesn't exist, run the `start-here` skill first.

## Inputs

Use what the founder has already given you. Ask only for what's missing from this list and would change the draft, and only if the founder hasn't already answered a round of questions in this run. After that, mark what's missing as `[unknown: who would know]`:

- Where people live, and how many days a week they'd come in
- Headcount today and expected in 12 and 24 months
- The current space, what it costs and when the term ends
- Budget, and the date the space is needed by
- Who would run the search

## Steps

1. Read `02-facilities/guide.md`, starting with "Decide how you work first".
2. Say which option fits (no office, coworking, a sublease or a direct lease) and why, using the guide's reasoning for the company's size.
3. Fill in `02-facilities/office-search-worksheet-template.md`. Leave the short list of buildings out unless the founder named them.
4. List the terms to settle in the letter of intent, with the ones that matter most for a company this size first.
5. If the plan adds people in a new state or country, list the `compliance-calendar` skill as next.
6. Lead with a recommendation the founder could act on this week, then the assumptions, then the document, then open questions with who could answer each.

## Output

- `work/office-search.md`

## Guardrails

- Don't quote rents or market conditions from memory, and don't name buildings or brokers the founder hasn't named.
- Put an end date on the search.
- Lease terms are for the broker and real estate counsel to confirm.
