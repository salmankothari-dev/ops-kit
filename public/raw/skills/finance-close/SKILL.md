---
name: finance-close
description: Draft a month-end close checklist or a cloud cost review, from the Finance module. Use when someone asks about the books, the monthly close, the first finance hire, or cloud, GPU or model spend.
---

# Finance close

## Before you start

Read `work/company.md` if it exists and use what's there before asking for anything. If it doesn't exist, run the `start-here` skill first.

## Which document to write

| They asked about | Fill in | Write to |
|---|---|---|
| The books, the close or the first finance hire | `03-finance/month-end-close-checklist-template.md` | `work/month-end-close.md` |
| Cloud, GPU or model spend | `03-finance/cloud-cost-review-template.md` | `work/cloud-cost-review.md` |

## Inputs

Use what the founder has already given you. Ask only for what's missing from this list and would change the draft, and only if the founder hasn't already answered a round of questions in this run. After that, mark what's missing as `[unknown: who would know]`:

- Who keeps the books today
- The bank, card, payroll, billing and accounting systems
- How customers are billed (usage, subscription or contracts)
- For a cost review, the providers, last month's spend on each, and commitments and credits with end dates
- The unit the product is sold in

## Steps

1. Read `03-finance/guide.md`, including "By size".
2. For the close, put a name and a working day on every step, using the people and systems the founder named.
3. For the cost review, compute unit cost and margin with code from the numbers you were given and show the calculation. Leave a line unknown when a number is missing.
4. If sales tax, tax filings or audits come up, list the `compliance-calendar` skill as next.
5. Lead with a recommendation the founder could act on this week, then the assumptions, then the document, then open questions with who could answer each.

## Output

- The file in the table above for the document you wrote

## Guardrails

- Never invent or estimate a number.
- Revenue recognition, capitalization and other accounting treatment are for the accountant. Say so and don't decide them.
- Before recommending a finance hire, say what a tool, an agent or an outside accountant could cover first.
