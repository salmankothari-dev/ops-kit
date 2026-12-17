# Module 3: Finance

This module goes from the first set of books to a finance function with real systems, and it covers FinOps, which matters a lot at an AI company because compute is such a large share of cost. Until you hire a finance person, the founder is the CFO, so the early version has to be something a founder can run in an hour or two a month.

## By size

| | Early (under 20) | Growing (20 to 75) | Scaling (past 75) |
|---|---|---|---|
| Books | An outside bookkeeper closes every month | A close on a calendar, reviewed by someone senior | A close in days, and an audit |
| People | A founder and an outside accountant | A fractional CFO, then a first finance hire | A controller, planning and a finance leader |
| Systems | Bank, cards, payroll, a small-business ledger, billing | Bill pay, spend controls, revenue recognition, a planning model | An ERP, a planning tool, procurement |
| What you look at | Cash, burn, runway, margin | Budget vs. actuals, margin by product, a board package | Forecasts, unit economics by customer |
| FinOps | Tag everything, and see the bill by product | Daily cost by product in the warehouse, with unit costs | Commitments, forecasts and an owner per product |

## The first set of books

What I'd set up in the first month:

- A business bank account, and cards with limits for anyone who spends.
- A payroll provider that also handles state registrations.
- An outside bookkeeper who closes the books every month. Monthly matters, because quarterly books are too old to act on.
- A chart of accounts that fits an AI company (more on that below).
- A cap table tool, and a 409A valuation before you grant options.
- A tax accountant who files the returns and claims the R&D credit.
- One folder where every contract, invoice and receipt goes.

The chart of accounts is the piece most worth getting right early. I'd ask the bookkeeper to keep the compute that serves customers (inference, hosting, third-party model APIs, payment fees, support) in cost of revenue, and to keep the compute you use for research, training and internal work in operating expenses. If those are mixed together you can't read your gross margin, and that number decides your pricing. How to split shared infrastructure is a question for your accountant, and I'd ask it in month one.

## What to look at each month, early

Cash, burn, runway, revenue and gross margin. If you're running on cloud or model credits, look at margin both with the credits and without them. Credits run out, and the margin you'll have then is the one to plan around.

## Usage-based revenue

Revenue at an AI company is mostly usage, and that changes a few things for finance.

- The billing system is the source for revenue, and it has to tie to the books every month. If it doesn't tie when you're small it will be much worse later.
- Prepaid credits and commits aren't revenue when the cash arrives. Ask your accountant how they should be recognized before you sell the first one.
- Usage has to be attributable to a customer and a product, which is a data question as much as a finance one ([Module 5](../05-data/guide.md)).

## Growing: the close and the first hire

Once there's a board and a budget, I'd put the close on a calendar with a checklist and a date. The [month-end close checklist](month-end-close-checklist-template.md) is one page. A good target early is books closed within ten working days, and then you work it down from there.

A fractional CFO is useful when the work is a financial model, a fundraise or a board package, and you don't have enough of it for a full-time person.

On the first full-time hire, the published advice mostly agrees on timing and splits on the profile.

- Kruze, which does the books for a lot of startups, says most venture-backed companies wait until around Series A, and that the first hire is usually a controller or head of finance who owns the close, the cash forecast and board reporting.
- a16z's advice is to get the control function right first, since that's how you know the score, and to hire someone with the potential to grow into the CFO job.
- CRV and Ramp's CEO lean the other way and say first finance hires increasingly come from strategic finance, banking or venture backgrounds.

Where I land is that it depends on which problem you have. If you don't trust the numbers, I'd hire the controller. If the numbers are fine and you can't plan or price with them, I'd hire the strategic finance person and keep the accounting outside for longer.

## Scaling the systems

You'll outgrow a small-business ledger when you have more than one entity, revenue recognition that takes a spreadsheet to explain, an audit coming, or a close that depends on one person's memory. That's when to move to an ERP.

There's a newer group of AI-native ERPs (Rillet, Campfire and Light are the names that come up most) that automate a lot of the ledger and the close, and I'd look at them alongside NetSuite. Accel, where I work, is an investor in Campfire, so weigh that mention accordingly. They don't replace a planning tool, so you'll still need a model or a planning layer on top.

The rest of the stack at this stage is bill pay and spend management with approval rules, a planning tool, and procurement once the vendor count gets large. A lot of this work can be done by agents now. Ramp says its own finance team relies on agents for capital planning, variance analysis, board reporting and close work, with people signing off. I'd set it up the same way and have agents prepare while a person approves anything that moves money.

Your first audit usually comes when an investor, a lender or a large customer requires it. It goes much better if the close has been disciplined for a year before.

## FinOps

After payroll, compute is usually your biggest cost, and it moves with usage. I'd treat it as its own practice from early on.

- Tag every resource by product and environment from the first day. Untagged spend is almost impossible to allocate after the fact.
- Get the billing exports from your cloud and model providers into the warehouse, and allocate cost daily by product and by resource category (compute, networking, storage, other). Daily matters because a monthly number hides the spike that explains it.
- Work out a cost per unit of work for each product, in whatever unit you price in. That number is the floor under your pricing.
- Report gross margin by product, and by customer once you can.
- Treat model-provider spend the same way as cloud spend. It's cost of revenue, it needs an owner and it needs a forecast.
- Make commitments (reserved capacity, committed-use discounts, GPU reservations) as a joint decision between engineering and finance, with a utilization number you agree on beforehand.
- Give every product a cost owner in engineering, and review the numbers together once a month.

The [cloud cost review](cloud-cost-review-template.md) is the monthly meeting on a page.

For context on where margins are heading, ICONIQ's 2026 survey has AI product gross margins at 45% in 2025, 53% expected in 2026 and 59% in 2027. I've said elsewhere that margins on early deals are relative and what matters is conviction in the future margin profile. FinOps is how you get that conviction, because you can see what a unit costs today and what would have to change for it to cost less.
