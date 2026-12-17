---
name: tracking-plan
description: Draft the tracking plan and metric definitions, from the Data module. Use when someone asks what to track, how to define a metric, or what the data stack should be.
---

# Tracking plan

## Before you start

Read `work/company.md` if it exists and use what's there before asking for anything. If it doesn't exist, run the `start-here` skill first.

## Inputs

Use what the founder has already given you. Ask only for what's missing from this list and would change the draft, and only if the founder hasn't already answered a round of questions in this run. After that, mark what's missing as `[unknown: who would know]`:

- What the product records today and where it goes
- The IDs for an account and a user, and whether they match across systems
- The billing system
- Whether there's a warehouse, and what's loaded into it
- The metrics reported to the board or the team each month

## Steps

1. Read `05-data/guide.md`, including "The things to get right on day one" and "The stack by size".
2. Fill in `05-data/tracking-plan-template.md`. Use the event names the founder gave you. Where you propose one, mark it `[assumption]`.
3. Write one definition per metric the company reports, with the source table or system for each.
4. List what the guide says to get right first that this company hasn't done.
5. Lead with a recommendation the founder could act on this week, then the assumptions, then the document, then open questions with who could answer each.

## Output

- `work/tracking-plan.md`

## Guardrails

- Don't invent events, tables or numbers the company doesn't have.
- Personal data goes under "What we don't record" unless the founder says it's needed, and counsel reviews that list.
- Before recommending a data hire, say what a tool or an agent could cover first.
