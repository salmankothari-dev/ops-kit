# Tracking plan and metric definitions

Two tables and a short list. Keep it in the repo next to the code that emits the events, so it changes when the code does.

## IDs

- Account ID: [format, and which system creates it]
- User ID: [format, and which system creates it]
- Systems that carry both: [product, billing, CRM, support, warehouse]
- Systems that don't yet, and the plan: [list]

## Events

| Event | When it fires | Recorded where | Properties | Owner |
|---|---|---|---|---|
| `account_created` | A new account is created | Server | account_id, user_id, timestamp, source, plan | [name] |
| `request_completed` | Every request to the product | Server | account_id, user_id, timestamp, product, model, units, unit_type, latency_ms, status, cost | [name] |
| `invoice_issued` | An invoice is created | Billing export | account_id, timestamp, amount, period, line items | [name] |
| `plan_changed` | An account upgrades, downgrades or cancels | Billing export | account_id, timestamp, from_plan, to_plan, reason | [name] |
| [event] | [trigger] | [server / client / export] | [properties] | [name] |

Naming rule: [object_action, lower case, past tense]. An event's meaning never changes once it's in use. If the behavior changes, it gets a new event.

## What we don't record

- Customer content: [what we store, for which customers, and for how long]
- Personal data we avoid collecting: [list]
- Retention: [how long raw events are kept]

## Sources loaded into the warehouse

| Source | What it holds | How often | Owner |
|---|---|---|---|
| Product events | [description] | [continuous / hourly / daily] | [name] |
| Billing system | [description] | [frequency] | [name] |
| Cloud provider billing export | [description] | Daily | [name] |
| Model provider usage export | [description] | Daily | [name] |
| CRM | [description] | [frequency] | [name] |
| Support desk | [description] | [frequency] | [name] |

## Metric definitions

| Metric | Definition | Source tables | Owner | Reviewed |
|---|---|---|---|---|
| Revenue | [what counts, and when] | [tables] | [name] | [date] |
| Active account | [the action and the time window] | [tables] | [name] | [date] |
| Gross margin | [revenue minus which costs, with credits or without] | [tables] | [name] | [date] |
| Retention | [which cohort, measured how] | [tables] | [name] | [date] |
| [metric] | [definition] | [tables] | [name] | [date] |

## Checks

- [ ] Alert when daily event volume drops more than [percent]
- [ ] Alert when a required property is missing on more than [percent] of events
- [ ] Billing totals tie to the finance close every month
- [ ] Someone reads this document every quarter and removes what's no longer true
