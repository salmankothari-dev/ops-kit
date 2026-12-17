---
name: compliance-calendar
description: Draft the compliance calendar and, where the facts call for it, a sales tax tracker, a new state checklist, a new country worksheet or a security certification plan, from the Compliance module. Use when someone asks about sales tax, hiring in another state or country, SOC 2 or other certifications, or which filings the company has to keep up with.
---

# Compliance calendar

## Before you start

Read `work/company.md` if it exists and use what's there before asking for anything. If it doesn't exist, run the `start-here` skill first.

## Which document to write

Write the compliance calendar, plus one document for each thing the founder named (a state, a country, sales tax or a certification). If they named nothing specific, add the one with the nearest date or a deal waiting on it. List the others you could write. If another skill sent you here for a single checklist or worksheet, write that one and list the calendar as next.

| Relevant when the company has | The document | Read | Fill in |
|---|---|---|---|
| Anything in this module | The compliance calendar | `07-compliance/ongoing-obligations.md` | `07-compliance/compliance-calendar-template.md` |
| Customers in more than one state, or a question about sales tax | The sales tax tracker | `07-compliance/sales-tax.md` | `07-compliance/sales-tax-tracker-template.md` |
| A hire or a move into a state with no employees yet | A new state checklist for that state | `07-compliance/hiring-across-states.md` | `07-compliance/new-state-checklist-template.md` |
| A hire or a contractor outside the US | A new country worksheet for that country | `07-compliance/hiring-across-countries.md` | `07-compliance/new-country-worksheet-template.md` |
| A customer asking for SOC 2 or another certification | The security certification plan | `07-compliance/security-certifications.md` | `07-compliance/security-certification-plan-template.md` |

## Inputs

Use what the founder has already given you. Ask only for what's missing from this list and would change the draft, and only if the founder hasn't already answered a round of questions in this run. After that, mark what's missing as `[unknown: who would know]`:

- Headcount, the states with employees, and any hires or moves planned
- People outside the US, and how each is employed (contractor, employer of record or entity)
- Where customers are, and whether billing captures their addresses
- Whether sales tax is collected anywhere today
- Who runs payroll, who does the books and taxes, and which counsel the company uses
- Certifications held, and what customers have asked for
- The state of incorporation and the fiscal year end

## Steps

1. Read `07-compliance/guide.md` and the page for each document you're going to write. `examples/growing/compliance-calendar.md` shows a finished calendar.
2. For the calendar, go through the template line by line and mark whether each applies, from the facts you have. In "Owner here", use the name the founder gave, or propose a role that exists at the company (the fractional CFO, the CTO) and mark it `[assumption]`. Keep the lines that don't apply out of the draft and say in one sentence which ones you dropped. In a first draft, leave out the "Applies to us?" and "Where the proof is filed" columns and the "What changed" section, and say that the template has them.
3. For the sales tax tracker, write one row per state the founder gave you sales or people for. Leave the threshold and the taxable column to the advisor, marked unknown.
4. For a new state checklist or a new country worksheet, fill in what the founder told you and leave every registration, answer and cost unknown until someone confirms it. In the worksheet, say which of the three options the guide would point to and mark it `[assumption]`.
5. For the security certification plan, take the scope and the reason from what customers asked for. Budget lines come from quotes the founder has, or stay unknown.
6. Lead the calendar with the two or three lines that have the nearest dates or the largest exposure, and who to call first about each, in a short paragraph. The detail on a state, a country or a certification goes in its own document. Then the assumptions, the document and the open questions.

## Output

- `work/compliance-calendar.md`
- `work/sales-tax-tracker.md`, when there are customers in more than one state
- `work/new-state-<state>.md`, when a hire or a move adds a state
- `work/new-country-<country>.md`, when someone works outside the US
- `work/security-certification-plan.md`, when a customer is asking

## Guardrails

- Don't say whether the product is taxable in a state, whether a worker is a contractor or an employee, or whether a law applies to the company. Say who answers it.
- The dates and thresholds in the kit were checked in December 2026. Give them with that date, and don't add others from memory.
- Don't give legal, tax or accounting conclusions. Say once that the accountant and counsel should confirm the draft.
- Don't name advisors, auditors or providers beyond the examples in the guide, and don't quote their prices. The kit's own ranges can be repeated with the date they were checked.
- If you can reach the web, you may add a state's or a country's specifics from its own government site or from the founder's provider, with the link and today's date. Don't add them from memory.
- If the founder mentions a financing or diligence, use "Before a financing" in `07-compliance/ongoing-obligations.md` and say which of those items are open. If the 409A is within 90 days of expiring or offers are about to go out, list the `equity-plan` skill's 409A checklist as next.
