# Sales tax

For a long time a software company could mostly leave sales tax alone, because its home state didn't tax software delivered over the internet and nobody was checking the other states. I wouldn't count on that anymore.

## What changed

- California starts taxing prewritten software, including SaaS, on January 1, 2027 under SB 122, which was signed in June 2026. If you're based in California you already have a presence there, so if your product is taxable you'd be collecting from your California customers from that date. Sellers outside the state come in once they pass $500,000 of California sales.
- Roughly half the states tax SaaS in some form. The counts I've seen run from 22 to 26 states plus DC, depending on how you count the ones that tax it partly, and a few cities (Chicago and Denver) tax it on their own.
- California's law has three details worth knowing before you talk to an advisor. The exemption for services only covers work that is mainly human effort, so it doesn't reach access to SaaS. Infrastructure where the customer runs its own software on your platform is left out of the tax. And once one buyer spends more than $5 million a year with one seller, the buyer pays the tax to the state directly.
- Whether an AI product is taxable software, a service or something else isn't settled in a lot of states. I'd get your product classified in writing by a sales tax advisor and not guess.

## When a state can make you collect

There are two ways you end up with an obligation in a state, and the term for it is nexus.

The first is physical presence, which means an employee, an office or equipment in the state. A single remote hire can create it, so I'd read this page together with [hiring across states](hiring-across-states.md).

The second is economic nexus, which means your sales into the state passed its threshold. Most states set it at $100,000 a year, a few are higher, and states have been dropping the separate test based on the number of transactions. Some states count sales that aren't taxable toward the threshold, so ask before you assume a state doesn't matter.

## What I'd do, in order

1. From the first invoice, capture each customer's billing address and where they use the product (state, city and ZIP, or country), and report sales by state every month. This is the part that's expensive to reconstruct later.
2. Pay a sales tax advisor for a one-time study that says where you have nexus, where your product is taxable and what you owe for past periods, if anything.
3. Register in a state before you collect tax there.
4. Put a sales tax tool on top of billing to calculate, file and pay. Anrok, Numeral, Stripe Tax, TaxJar and Avalara are common choices, and the ones built for software companies handle usage-based billing better.
5. Collect exemption and resale certificates from customers who claim them, and keep them where the tool can read them.
6. Say in your order form that prices exclude taxes, so the tax is added to the invoice and doesn't come out of your price.

The [sales tax tracker](sales-tax-tracker-template.md) holds all of this by state.

## If you're behind

If the study shows you should have been collecting somewhere, most states have a voluntary disclosure program that limits how far back they look and reduces penalties when you come to them first. Your advisor runs that process.

There's a spectrum here. At one end you wait until diligence or an audit finds it, and at the other you register in every state on day one. Where I'd land is to track from day one, register when you cross a threshold in a state that taxes your product, and clean up any past exposure before a financing or an acquisition, because a buyer will find it and take it out of the price.

## Outside the US

Most countries with a VAT or GST tax digital services sold to their residents. Sales to businesses are often handled by the customer under a reverse-charge rule, and sales to consumers can require you to register from the first sale. If you sell self-service to individuals abroad, ask your advisor about it early, or use a merchant of record that takes on the tax for those sales.

The sources for this page are in [sources](../SOURCES.md#compliance).
