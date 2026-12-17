# Module 5: Data

My stance on data is simple to say. You need best-in-class data infrastructure from the get-go, and you should track everything. You shouldn't analyze everything. The analysis waits until you need it, and there are two times you will. One is when things are going well and you need to repeat it. The other is when things are going badly and you need the root cause.

The reason to capture early is that you can't go back for it. If usage took off in one segment last quarter and you never recorded which segment each account was in, the answer is gone. Storage is cheap and an analyst's time is expensive, so I'd spend on the first and hold back on the second.

## What "track everything" covers

- Every request to the product, recorded on the server, with the account, the user, the time, the product or feature, the model, the units of work (tokens, minutes, requests), latency, errors and what it cost you to serve.
- Every billing event, which means invoices, credits, payments, plan changes and cancellations.
- Cost data from your cloud and model providers, at the most detailed level they export.
- The journey before someone is a customer, from site visits and signups through activation and the first real usage.
- CRM and support activity.
- Later on, recruiting and people data from the ATS and HRIS.

It doesn't automatically cover what your customers send through the product. Their prompts, files and outputs are their data, and whether you store them, for how long and what you can do with them is a contract and privacy decision ([Module 6](../06-legal/guide.md)). I'd capture the metadata by default and the content only where the customer has agreed.

## The things to get right on day one

1. Use one account ID and one user ID everywhere. The product, billing, the CRM and support all need to carry the same IDs, or nothing joins later. If I could only do one thing on this list, this would be it.
2. Record events on the server. Client-side tracking alone misses API usage, and for most AI products that's where the usage is.
3. Keep a tracking plan, which is a short document that names each event and its properties and says who owns it. The [tracking plan](tracking-plan-template.md) is a starting point.
4. Land the raw data in a warehouse and don't change it. Clean it and model it in a separate layer, so you can always go back to what was recorded.
5. Write down the definition of each metric you report. The first time two people present different revenue numbers, you'll want one page that says which is right.
6. Set an alert for a sharp drop in event volume. Tracking breaks quietly, and you find out months later when you need the data.

## The stack by size

| | Early (under 20) | Growing (20 to 75) | Scaling (past 75) |
|---|---|---|---|
| Capture | Server events, a product analytics tool, billing and cloud cost exports | The same, with a tracking plan someone owns | Schemas with owners, and checks when they change |
| Store | A warehouse, loaded from day one | The warehouse, with connectors from every system of record | The same, with access controls and retention rules |
| Model | Nothing yet | A handful of modeled tables behind the weekly metrics | A maintained model layer with tests |
| Look at | Five or six numbers a week | A weekly metrics page and a board set | Self-service for every team, and agents that can query |
| Who | An engineer, part time | A first analytics engineer | A data team |

A warehouse costs a few hundred dollars a month at early volumes, so the cost of starting is mostly an engineer's afternoon.

## What to look at in the meantime

I'd look at a handful of numbers every week. For most AI companies that's revenue, usage by product, gross margin, new and active accounts, retention and pipeline. I wouldn't build dashboards beyond that until someone has a question the weekly numbers can't answer.

## The two moments

### When things are going well

Something is working and you need to know what, so you can do more of it. The questions are which segment, which use case, which channel and which accounts look like the ones that expanded. The four questions I ask about revenue in the GTM kit (net new vs. conversion, margin profile, likelihood to expand, repeatability) all depend on this data already being there.

### When things are going badly

Churn went up, margin dropped, conversion fell or a cost line jumped. You need the root cause quickly, and it's often something other than the first guess. With the raw data in place you can find out which customers, which product, which week and what changed.

### How I'd run either one

In both cases I'd run it the same way. Write the question down in one sentence, pull the data, write up what you found on a page and end with a decision. Then save the queries, because you'll be asked again.

## Why this matters more now

An agent can do most of that analysis today if the data is clean, the IDs join and the metric definitions are written down. That makes the capture and the definitions worth more than they used to be. A founder with a documented warehouse can ask a question in plain language and get a decent first answer in minutes.

## Where I land differently

dbt's guide to analytics for startup founders says an early company should do the least it can get away with and that a warehouse is too early at 10 to 20 people. I agree with half of that. I wouldn't spend time on analysis or modeling early either. Where I differ is on capture and storage, which I'd do from the start, because warehouses have gotten cheap and an AI company's usage data is also its revenue and its cost.

## The first data hire

I'd make it when questions are coming every week and engineers are getting pulled off the product to answer them. The profile I'd look for first is an analytics engineer who can own the tracking plan, the model layer and the metric definitions, and who's comfortable having agents do a lot of the querying.
