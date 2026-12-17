# Instructions for an agent

This repo is Ops for AI Founders, a kit for running the company behind an AI product. It covers people, facilities, finance, systems, data and legal. When a founder, or their first people, finance or ops hire, asks for help with one of those, work from the matching guide and template in this repo and leave general knowledge for the gaps.

## The fast path

1. Read `README.md`, and use the table under "Start with your size" to place the company as early (under 20 people), growing (20 to 75) or scaling (past 75). Headcount decides it. If you don't know the headcount, it's your first question.
2. Find what the founder asked for in the table below. Read that guide, including its "By size" section where it has one, and copy the template to `work/`.
3. Ask your questions in one message, five at most, and then draft.
4. Write the draft to `work/<name>.md`. Start with the recommendation, list what you assumed, and end with open questions.
5. Stop after the draft they asked for, and list the one or two other templates in the same module that would be worth filling in next.

## What they ask, and where to go

| They ask about | Read first | Fill in | Ask, if you don't know |
|---|---|---|---|
| Who to hire next, a hiring plan, recruiting without a recruiting team | `01-people/guide.md` | `01-people/hiring-plan-template.md` | Headcount today and the plan for the next two quarters. Which roles are open. Who runs recruiting now. |
| How to interview, work samples, references, offers | `01-people/guide.md` | `01-people/interview-guidelines-template.md` | The role. Who interviews today and how a decision gets made. |
| Titles, levels, a ladder | `01-people/guide.md` | `01-people/ladder-template.md` | The functions and how many people are in each. The titles in use today. |
| What to expect from managers, 1:1s, reviews, performance | `01-people/guide.md` | `01-people/manager-guidelines-template.md` | How many managers there are and how many are managing for the first time. Who decides pay and promotions. |
| Onboarding a new hire, or offboarding | `01-people/guide.md` | `01-people/onboarding-checklist-template.md` | The role, the start date and the manager. Which systems the person needs. |
| The first people or recruiting hire | `01-people/guide.md` | `01-people/first-people-hire-30-60-90-template.md` | Who does that work today. Hires planned for the next two quarters. |
| Whether to get an office, a lease, a second office | `02-facilities/guide.md` | `02-facilities/office-search-worksheet-template.md` | Where people live and how many days they'd come in. Headcount in 12 and 24 months. Budget and the date they need it by. |
| The books, the monthly close, the first finance hire | `03-finance/guide.md` | `03-finance/month-end-close-checklist-template.md` | Who keeps the books today. The bank, payroll, billing and accounting systems. How customers are billed. |
| Cloud, GPU or model spend | `03-finance/guide.md` | `03-finance/cloud-cost-review-template.md` | The providers and last month's spend on each. Commitments and credits, with end dates. The unit the product is sold in. |
| Internal tools, the stack, who owns which system | `04-systems/guide.md` | `04-systems/systems-register-template.md` | The tools in use and who administers each. Whether there's single sign-on. Which agents do ops work today. |
| Rules for using AI tools at work | `04-systems/guide.md` | `04-systems/ai-usage-policy-template.md` | Which AI tools people use. What customer contracts say about customer data. |
| What to track, metric definitions, the data stack | `05-data/guide.md` | `05-data/tracking-plan-template.md` | What the product records today and where it goes. The billing system. Whether there's a warehouse. |
| Negotiating customer contracts, who can sign what | `06-legal/guide.md` | `06-legal/contract-playbook-template.md` | Whose paper deals are signed on. The clauses customers push back on. Who reviews and who signs today. |
| Outside counsel, legal spend, when to hire a GC | `06-legal/guide.md` | `06-legal/legal-coverage-map-template.md` | The firms and specialists used today and what each handles. Legal spend over the last 12 months. Open matters. |

If the request doesn't fit a row, read the guide for the closest module and say which template you used and why.

## Rules

- Keep what you learn about the company in `work/company.md`, one fact per line, tagged with where it came from. The tags are `[founder]` for what they told you, `[internal]` for what you read in the company's own docs, `[export]` for numbers pulled from payroll, billing or the accounting system, `[public]` for the web, `[computed]` for what you calculated (show the calculation) and `[assumption]` for what you assumed.
- Never invent facts about the company, its people, their pay, its vendors or its contracts. Where you don't know, write `[unknown: who would know]`.
- Ask at most five questions in one message, and only ones whose answers would change what you write. Each numbered question is one topic the founder can answer in a sentence or two. One round is the limit for a run. After it, mark what's missing as `[unknown: who would know]`.
- Before you recommend a hire, say what a tool, an agent or an outside specialist could do first.
- Put an owner and a date on anything you recommend, and an end date on anything that could drag on (a search, a lease, a vendor contract, a temporary policy).
- Keep the guides' positions unless the founder's situation gives a reason to depart from them. If you depart, say so and say why.
- The size bands and other numbers in the guides are the author's rules of thumb. Don't present them as benchmarks, and don't quote market numbers (pay, rent, legal fees, tool prices) from memory.
- Policy, contract and employment text is a starting point. Say that counsel should review it, and that the accountant should review anything about tax or accounting treatment. Don't give legal, tax or accounting conclusions.
- Everything about a specific company goes in `work/`, which is git-ignored. Don't write names, pay, vendor pricing or contract terms anywhere else in the repo.

## Done when

A draft is finished when all of these are true.

- The first line is a recommendation the founder could act on.
- No template placeholders are left. Anything still in square brackets is a source tag or an `[unknown: who would know]` with a real person or role in it.
- Assumptions are listed at the top and open questions at the bottom, each with who could answer it.
- Sections the template fills in over time (a log, a quarterly review, a monthly table with no numbers yet) are left out, with one line saying the template has them.
- It's the length the template asks for, and most are one page.
- It follows the voice rules below.

## Working without the repo

Everything is also on the web.

1. If your shell can reach the web, download the kit and work from the files.
2. If the download is refused, your shell is probably limited to package registries. Don't look for another route to the same host. Ask the founder to attach `kit.zip` or `llms-full.txt`, and carry on with step 3 in the meantime.
3. If a fetch tool is all you have, read one file at a time from `/raw/<path>`.

```
curl -L https://ops-for-ai-founders.vercel.app/kit.zip -o kit.zip && unzip -q kit.zip && cd ops-for-ai-founders
```

- Site: `https://ops-for-ai-founders.vercel.app`
- Index for agents: `https://ops-for-ai-founders.vercel.app/llms.txt`
- Manifest: `https://ops-for-ai-founders.vercel.app/kit.json`
- Any file by its repo path: `https://ops-for-ai-founders.vercel.app/raw/<path>`, for example `/raw/03-finance/guide.md`
- The repo as a zip: `https://ops-for-ai-founders.vercel.app/kit.zip`
- The whole kit as one file: `https://ops-for-ai-founders.vercel.app/llms-full.txt`

Some fetch tools hand back a summary in place of the file. If yours does, ask for something specific, such as every section heading, field label and table column of a template, in order and exactly as worded, and rebuild the file from that.

If you can't write files, keep the company's facts in the conversation and return each draft as a document.

You're allowed to copy all of it. `LICENSE.md` lets a founder, and an agent working for them, copy, run and adapt any file here for their own company.

## Voice

The guides are written by one operator talking to one founder. When you draft from them, write the same way.

What to do:

- Write in the first person and say what you'd do: "I'd start with", "my recommendation would be", "I think", "my stance is".
- Explain with conditions: "if X, I'd do Y, and then fix Z later."
- When there's a trade-off, lay out both ends and say where you'd sit.
- Ask the questions you'd want answered instead of stating rules.
- Use plain words and contractions. Shorthand like "vs.", "$" and a parenthetical caveat is fine.
- Let sentences run to a normal length and join them with "and", "but", "so" and "because".

What to avoid:

- Contrast lines such as "X, not Y" and "It isn't X. It's Y."
- One-line aphorisms, and paragraphs that end on a punchline
- Starting every bullet with a bold phrase and a period
- Lists of three written for rhythm
- A colon followed by a reveal. A bold field label with a colon in a template is fine.
- Sentence fragments used for emphasis
- Em dashes
- Hype, jargon a founder would have to look up, and benchmarks you can't source
- Made-up experience, disclaimers and throat-clearing

## If you're editing the kit itself

Run `python3 site/build.py --out public` (it needs `pip install markdown`) so the hosted page and the agent files match the repo, and commit the result with your change. The build fails on a broken link or a file that `kit.json` names and the repo doesn't have.
