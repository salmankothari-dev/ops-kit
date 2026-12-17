# Module 4: Systems

This module is about the internal stack, which is the set of tools the company runs on. If you're choosing it today I'd choose it for agents as much as for people, because a lot of the ops work in the other modules only stays small if an agent can read from and write to the systems where the work happens.

## What I mean by an AI-native stack

Every employee has an assistant that can reach the company's systems, and agents do the repeatable work across those systems while people approve the parts that matter. That only works if the tools allow it. Emergence Capital's 2026 report on small teams makes the point that most startups adopted AI tools faster than they redesigned the company around them, and you can see it in the stack. A tool with no API and no way to export is a place where work has to be done by hand.

## How I'd choose a tool

- It has an API, and ideally a connector an assistant can use directly (MCP is the common standard for that now).
- It's the system of record for one kind of data, and nothing else claims the same data.
- It supports SSO, so access is added and removed in one place.
- You can get your data out in bulk, on a schedule, into the warehouse.
- The contract is short or monthly, and the renewal date is written down somewhere you'll see it.

## The stack by job

| Job | System of record | What an agent does there | What a person approves |
|---|---|---|---|
| Identity and devices | Identity provider, password manager, device management | Sets up and removes access when someone joins or leaves | Exceptions and admin rights |
| People | HRIS and ATS | Scheduling, chasing feedback, the weekly recruiting report, onboarding tasks | Offers, pay, performance decisions |
| Money | Bank, cards, ledger, billing | Coding transactions, chasing receipts, reconciliations, variance notes | Payments and the close |
| Customers | CRM, support desk, billing | Call notes, routing, first drafts of replies and proposals | Pricing exceptions and anything contractual |
| Contracts | A contract repository | First-pass review against the playbook, renewal reminders | Non-standard terms and signatures |
| Knowledge | Docs, chat, meeting notes | Answers, summaries, keeping pages current | What's official |
| Product and data | Warehouse and product analytics | Queries, the weekly metrics, investigations | Metric definitions |

I'm deliberately leaving vendor names out of this table. They change every few months, and the rules above matter more than the pick.

## AI tools for everyone

- An assistant for every employee, connected to the systems in the table, with the same access that person already has.
- A coding agent for anyone who writes code, and increasingly for people who don't.
- A shared repo of prompts, skills and small internal tools, so one person's good workflow becomes everyone's.
- A budget per person, and a look at who's using it. Low usage tells you where to help.
- A one-page [AI usage policy](ai-usage-policy-template.md) that says which tools are approved and what data can go into them.

## Agents doing ops work

The places I'd start are the ones in the other modules. Recruiting coordination, expense review, the first pass on a contract, reconciliations, cost reports and the weekly numbers are all good candidates.

Two rules I'd hold to. A person signs off on anything that moves money, makes an offer or binds the company. And every agent's work is logged somewhere a person can read, so you can check it and improve it.

Ramp is a good public example of the end state. Its finance team uses agents for capital planning, variance analysis, board reporting and close work, and its procurement agents pull out terms like auto-renewal and liability caps and flag AI vendors that process customer data.

## Security and compliance

- SSO and multi-factor authentication on everything from the first hire.
- Device management on every laptop once you're past 20 people, or earlier if a customer's security review asks for it.
- Access removed the same day someone leaves, starting with the identity provider.
- A vendor check before any new AI tool is approved, covering whether the vendor trains on your data, how long it keeps it and where it's processed.
- SOC 2 when enterprise buyers start asking, which for most companies selling to businesses is early. A compliance automation tool shortens the work a lot, and [security certifications](../07-compliance/security-certifications.md) covers how to run it.

## Build or buy

Coding agents have made small internal tools cheap to build. I'd still buy the systems of record, because you don't want to maintain a ledger or an HRIS, and I'd build the glue between them, which means the reports, the syncs and the little workflows that are specific to how you run.

## By size

| | Early (under 20) | Growing (20 to 75) | Scaling (past 75) |
|---|---|---|---|
| Who owns it | A founder | An ops or IT lead, often with an outside IT provider | IT and a business systems team |
| What exists | SSO, a password manager, the basic tools, an assistant for everyone | A systems register, device management, SOC 2, the first ops agents | A systems roadmap, access reviews, agents with owners and logs |
| What can wait | A register, formal reviews | A dedicated systems team | Not much |

## The register

The [systems register](systems-register-template.md) is one table with every tool, its owner, what it's the system of record for and its renewal date. I'd review it once a quarter. It's also the first thing a new ops, finance or security hire will ask for.
