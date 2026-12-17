# Brindlemoor: security certification plan

December 14, 2026 · Built from a conversation with the CEO

## Recommendation

Start SOC 2 in January, with the security criterion only and the production environment only. Aim for a Type 1 report by the end of March and open the Type 2 window the day it's issued. Two prospects have asked for Type 2, and a Type 1 with the window running is usually enough to keep those deals moving. Before the audit starts, add device management, which is the one basic you're missing.

Assumptions: every date here is my proposal [assumption]. I've assumed the CTO will name an engineer as the owner [assumption]. Have the auditor confirm the scope before you commit to it.

## Why now

- Customers or prospects asking: two enterprise prospects asked for a SOC 2 Type 2 report this quarter [founder]
- Deals waiting on it: two, value [unknown: the CEO]
- Target: Type 1 by March 31, 2027 and Type 2 by July 31, 2027 [assumption]

## Scope

- Criteria: security only
- Systems in scope: the production environment [unknown: the CTO, for the list of systems]
- Out of scope for now: development and staging environments, and corporate IT beyond single sign-on and devices
- People with production access [unknown: the CTO]

## Who

| Role | Name | Time per week |
|---|---|---|
| Owner here | [unknown: the CTO] | 4 to 6 hours [assumption] |
| Executive sponsor | CTO | 1 hour [assumption] |
| Compliance platform | [unknown: the CTO, after demos] | n/a |
| Auditor | [unknown: the CTO, after quotes] | n/a |
| Penetration tester | [unknown: the CTO, after quotes] | n/a |

## Timeline

| Step | Start | Done by |
|---|---|---|
| Pick the platform and the auditor | January 4 | January 22 |
| Gap assessment | January 25 | February 5 |
| Close gaps, starting with device management | February 8 | March 12 |
| Type 1 audit | March 15 | March 31 |
| Observation window for Type 2 | April 1 | June 30 |
| Penetration test | May 3 | May 21 |
| Type 2 report | July 1 | July 31 |

## Budget

Quotes aren't in yet, so every line is [unknown: the CTO, from vendor quotes]. The kit's guide gives a published range for a company this size, and I'd use it to sanity-check the quotes.

## What recurs

| Control | How often | Owner |
|---|---|---|
| Access review | Quarterly | [unknown: the CTO] |
| Vendor review | When a vendor is added, and annually | [unknown: the CTO] |
| Security training | At hire and annually | The people ops lead, once hired [assumption] |
| Policy approval | Annually | CTO |
| Incident response test | Annually | [unknown: the CTO] |

## What we tell customers in the meantime

- "We're in a SOC 2 audit with a Type 1 report due in March and a Type 2 report due in July. We can share our security questionnaire answers under NDA now, and a penetration test summary once the test is done in May." [assumption]

## Open questions

- Who is the engineer who owns this? (CTO)
- What do the two prospects need by when, and will either accept Type 1 as a bridge? (CEO)
- Do the UK and German customers need ISO 27001 or a data processing agreement first? (CEO, then counsel)
