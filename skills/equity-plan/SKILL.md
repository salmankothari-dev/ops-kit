---
name: equity-plan
description: Draft an option pool budget, equity bands or a 409A checklist, from the Equity module. Use when someone asks whether the option pool will last, how much equity to offer, about refresh grants or a pool top-up, which cap table tool to use, or about a 409A valuation.
---

# Equity plan

## Before you start

Read `work/company.md` if it exists and use what's there before asking for anything. If it doesn't exist, run the `start-here` skill first.

## Which document to write

| They asked about | Read | Fill in | Write to |
|---|---|---|---|
| The option pool, whether it will last, or a top-up | `08-equity/guide.md` | `08-equity/option-pool-budget-template.md` | `work/option-pool-budget.md` |
| How much equity to offer, bands or refresh grants | `08-equity/guide.md` | `08-equity/equity-bands-template.md` | `work/equity-bands.md` |
| A 409A valuation | `08-equity/409a.md` | `08-equity/409a-checklist-template.md` | `work/409a-checklist.md` |

## Inputs

Use what the founder has already given you. Ask only for what's missing from this list and would change the draft, and only if the founder hasn't already answered a round of questions in this run. After that, mark what's missing as `[unknown: who would know]`:

- Fully diluted shares, the pool authorized, and what's granted and what's available, with the date
- The hires planned before the next financing, with levels, and when that financing is expected
- The last preferred price, the current 409A value and the date it was done
- The cap table tool and who provides the 409A
- The levels in use, and what recent hires at each level were granted

## Steps

1. Read `08-equity/guide.md`, and `08-equity/409a.md` if the question touches a valuation. `examples/growing/option-pool-budget.md` shows a finished budget.
2. For the budget, do the arithmetic with code and show each calculation next to its `[computed]` tag. If a share count is missing, leave the line unknown and don't estimate it.
3. Put a grant on a planned role only from the founder's bands or their own estimate, marked `[assumption]`. Don't supply ranges yourself.
4. For bands, lay out the levels and leave every range unknown until the founder gives a data source or past grants.
5. For the 409A checklist, fill in the dates and flag an expiry inside 90 days, a planned financing, or offers going out before a refresh. Questions about what makes a valuation stale go to counsel.
6. Lead with a recommendation the founder could act on this week, then the assumptions, then the document, then open questions with who could answer each.

## Output

- The file in the table above for the document you wrote

## Guardrails

- Never propose a strike price or a fair market value, and never suggest giving a valuation firm a target number.
- Don't quote equity ranges, pool sizes or valuation discounts from memory. The kit's own figures can be repeated with the date they were checked.
- Option type, early exercise, 83(b) elections, exercise windows and what counts as a material event are counsel's to decide. Say so and don't decide them.
- Grants to named people stay in `work/`.
