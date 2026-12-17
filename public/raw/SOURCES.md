# Where this comes from

This kit is a mix of how I've run these functions myself and what investors and companies have published about running them. This page lists both by module, with what I took from each. Everything here was checked in December 2026.

## My own practice

These parts come from my own work, and none of them carry names or numbers from a company I've worked at or with.

- The [30/60/90 for the first people hire](01-people/first-people-hire-30-60-90-template.md) follows a plan I wrote for onboarding people and talent hires, with the quick wins and the longer investments kept separate.
- The people practices (reviews twice a year with self, peer and manager input, separate IC and management tracks, a buddy who checks in for 15 minutes a day in the first two weeks) are how I've run them as an operator.
- The office process (a broker, a letter of intent, then a lease with a few rounds of redlines) is one I've been through.
- Allocating cloud cost daily, by product and by resource category, in the warehouse is how I've run FinOps.
- The data stance (track everything, analyze when things are going well and you need to repeat it or going badly and you need the root cause) and the legal path (outside counsel, then cost-effective specialists, then a GC) are my own views.
- The tool choices (Rippling for as much of the HR stack as it covers, best-in-class tools for the rest, Deel for hiring abroad and Carta for the cap table) are what I'd use.
- The equity stance (a generous option pool, bands and a budget, care with top-ups between rounds, and a 409A that's as low as it can defensibly be early on) is my own view.

## People

- [Index Ventures, Scaling Through Chaos](https://www.indexventures.com/scaling-through-chaos/attrition-why-are-people-leaving). Under about 50 people there isn't time for a formal review process, so build continuous feedback. Avoid a big-tech system of levels, and do have a consistent approach to titles from early on.
- [Carta's Peter Walker on how many levels a startup needs](https://carta.com/data/linkedin-startup-employee-levels-how-many-needed/). A startup's ladder should be short, with an IC level or two, one management level and a couple of executive levels. Carta's [leveling guide](https://carta.com/learn/startups/compensation/job-leveling/) ties each level to a pay range.
- [Stytch's engineering ladder](https://stytch.com/blog/engineering-levels/). It's written around impact, engineers don't have to tick every skill box at a level, and the two decisions that are hard to reverse are promotions and whether levels are visible.
- [The case against public levels](https://i0exception.substack.com/p/the-case-against-public-levels). An argument that seed and Series A companies publish ladders too early, and that private levels should come first.
- [Cursor's hiring process](https://www.aol.com/inside-cursors-hiring-strategy-no-052015324.html), as its CEO described it to Business Insider. No AI in the early technical screens, and a final step of two days in the office building a real project with the team.

## Facilities

- [Savills and CompStak on AI companies as office tenants](https://www.savills.com/research_articles/229130/394717-0). The leasing volume, the falling share of subleases and the longer lease terms in San Francisco all come from this report.
- [CBRE, The Rise of the AI Tenant](https://www.cbre.com/insights/articles/business-insights-the-rise-of-the-ai-tenant) (December 2026). AI startups are some of the most active tenants, and most of their founders have never signed an office lease.
- [Sierra Ventures' 2026 guide to San Francisco office leasing](https://www.sierraventures.com/ascend/2026-q1-state-of-san-francisco-office-leasing). The square feet per person figures.
- [An earlier CNBC piece on AI startups returning to the office](https://www.nbcnews.com/business/business-news/ai-startups-are-snatching-san-francisco-offices-using-zoom-fatigue-rec-rcna183216). Early-stage San Francisco startups working in person four or five days a week, and using it to recruit.

## Finance

- [Kruze on the first finance hire](https://kruzeconsulting.com/blog/when-to-hire-an-accountant-first-finance-hire-benchmarks/). Most venture-backed startups wait until around Series A, and the first hire is usually a controller or head of finance.
- [a16z on hiring a CFO](https://a16z.com/hire-a-cfo/). Get the control function right first, and look for someone with the potential to become the CFO.
- [CRV on when to hire a CFO](https://www.crv.com/content/when-to-hire-a-cfo) and [Ramp's CEO in Stripe's Atlas guide](https://stripe.com/en-hk/guides/atlas/building-your-finance-team). Both describe first finance hires coming from strategic finance, banking or venture backgrounds, and fractional CFOs becoming more common.
- [Mercury on building a finance team](https://mercury.com/blog/when-to-hire-a-finance-team-for-your-startup). Until you hire a finance person, the founder is the CFO.
- [An independent guide to AI-native ERPs](https://erpresearch.com/en-us/ai-native-erp) for who the vendors are and who backs them, and [a note on what they don't replace](https://www.getaleph.com/answers/ai-native-erp-fpa), which is the planning layer.
- [ICONIQ's 2026 State of AI](https://www.iconiq.com/growth/insights/state-of-ai-2026). AI product gross margins of 45% in 2025, with 53% expected in 2026 and 59% in 2027.

## Systems and how AI-native companies run

- [Emergence Capital, The Small-Team Advantage](https://www.emcap.com/thoughts/the-small-team-advantage) (August 2026). AI-native companies put 11 points more of their headcount into engineering and less into sales, support and finance. AI companies still generate less revenue per employee than their peers at every size, because the organization hasn't caught up with the tools.
- [Microsoft WorkLab on AI-native startups](https://www.microsoft.com/en-us/worklab/what-can-ai-native-startups-teach-the-rest-of-us). They hand AI the everyday work that doesn't set them apart, such as HR policy drafts, payroll processing and contract review, and they run flatter.
- Ramp, on [its own finance team's use of agents](https://ramp.com/applied-ai-solutions) for capital planning, variance analysis, board reporting and close work, and on [procurement agents](https://ramp.com/blog/procurement-ai-agents) that extract contract terms and flag AI vendors that process customer data.

## Data

- [PostHog on the startup data stack](https://posthog.com/blog/modern-data-stack-sucks). What an early stack needs to cover (visitors, signups, product usage, revenue) and how tool sprawl slows a company down later.
- [Optimizely's field notes on analytics architecture](https://www.optimizely.com/field-notes/articles/scalable-analytics-architecture). A warehouse runs a few hundred dollars a month at early volumes, and an early foundation avoids re-architecting later.
- [dbt's guide to analytics for startup founders](https://getdbt.com/blog/the-startup-founder-s-guide-to-analytics). The opposite view for the earliest stage, which I come back to below.

## Legal

- [First Round's guide to hiring lawyers at every stage](https://review.firstround.com/navigating-the-legal-maze-a-founders-guide-to-hiring-lawyers-at-every-stage-of-your-startup/). At the start, nobody in-house, and outside counsel who can move quickly.
- [Lightspeed on whether you need a GC](https://lsvp.com/stories/do-i-need-a-general-counsel-at-my-startup-%f0%9f%a4%94/). The first internal lawyer is typically a contracts attorney or another specialist, and a GC later manages outside counsel and the budget.
- [Uncork Capital's legal playbook](https://uncorkcapital.com/playbook/uncork-legal-representation-playbook/). A fractional GC supplements the law firm on day-to-day work, and Common Paper's standard agreements can cover routine contracts.
- [TechCrunch on when to hire a full-time lawyer](https://techcrunch.com/2022/03/15/when-should-an-early-stage-startup-hire-a-full-time-lawyer/). Check whether the outside spend is a one-off before you hire against it.
- [A fractional GC on when to bring in counsel](https://gc.ai/podcast/jeremy-siegel). The trigger is legal questions that shape product, sales or fundraising decisions.

## Compliance

Thresholds, dates and prices here were checked on December 16, 2026. They change often, so treat each one as a prompt to ask your accountant or counsel.

- [PwC](https://www.pwc.com/us/en/services/tax/library/california-imposes-sales-and-use-tax-on-digital-products-and-saas.html) and [Holland & Knight](https://www.hklaw.com/en/insights/publications/2026/07/the-partys-over-after-more-than-three-decades-california) on California SB 122, which applies sales tax to prewritten software and SaaS from January 1, 2027 and leaves open questions for cloud and bundled products.
- [Anrok](https://www.anrok.com/saas-sales-tax-by-state) and [TaxCloud](https://taxcloud.com/blog/saas-sales-tax-by-state/) on which states tax SaaS. Their counts differ, which is why the page gives a range.
- [Avalara](https://www.avalara.com/us/en/blog/states-eliminating-economic-nexus-transaction-thresholds.html) and [Wolters Kluwer](https://www.wolterskluwer.com/en-hk/expert-insights/state-by-state-economic-nexus-thresholds-under-state-sales-tax-laws) on economic nexus thresholds and the states dropping transaction counts.
- [ADP](https://www.adp.com/resources/articles-and-insights/articles/m/multi-state-compliance-requirements) and [Patriot](https://www.patriotsoftware.com/blog/payroll/out-of-state-remote-workers/) on what a remote employee in a new state sets off.
- [Remote](https://remote.com/blog/eor-peo/eor-vs-entity-setup) and [Vistra](https://www.vistra.com/insights/when-switch-employer-record-legal-entity-and-how-do-it) on employers of record and when to move to an entity. Both sell these services, so read them for the mechanics.
- [Drata](https://drata.com/learn/soc-2/cost) and [Probo](https://www.probo.com/blog/2025-03-04-what-is-soc2-cost) on what SOC 2 costs a small company. The range on the page comes from their published numbers, and the timeline from [ComplyJet](https://www.complyjet.com/blog/soc-2-for-startups).
- [Vanta](https://www.vanta.com/collection/iso-42001/who-needs-iso-42001) on ISO 42001 being voluntary and when buyers ask for it.
- [Gibson Dunn](https://www.gibsondunn.com/eu-ai-act-omnibus-agreement-postponed-high-risk-deadlines-and-other-key-changes/) and the [AI Act Explorer](https://artificialintelligenceact.eu/ai-act-explorer/digital-omnibus/) on the EU's Digital Omnibus and the new dates for high-risk obligations.
- [Chambers](https://chambers.com/practice-guides/guides/artificial-intelligence-2026/usa-colorado/trends-and-developments) on the court challenge to Colorado's law and the hold on enforcement.
- Two trackers of US state AI laws, from [Arckadl](https://www.arckadl.com/insights/us-state-ai-laws-2026/) and [Dotwork](https://dotwork.com/ai-governance/us-state-laws), for what's in effect and what starts in 2027.
- The [Delaware Division of Corporations](https://corp.delaware.gov/paytaxes/) and [DLA Piper](https://www.dlapiper.com/insights/publications/accelerate/formation/delaware-franchise-tax) on the March 1 filing and the two ways to calculate the franchise tax.
- [FinCEN](https://fincen.gov/boi) on US-formed companies being exempt from beneficial ownership reporting.
- The [Texas Workforce Commission](https://efte.twc.texas.gov/thresholds_for_coverage.html) for the federal employment laws that start at 15, 20, 50 and 100 employees.

## Equity

Figures here were checked on December 16, 2026.

- Carta's [founder's guide to the 409A](https://carta.com/learn/startups/equity-management/409a-valuation) for what the valuation is, the safe harbor, how long it holds and what a standalone one costs.
- a16z's [16 things to know about the 409A valuation](https://a16z.com/16-things-to-know-about-the-409a-valuation/) for why to use an independent firm and why the auditor gets involved later.
- [Eqvista](https://eqvista.com/409a-valuation-gap-industry-stage/) for the gap between common and preferred prices in its own valuation data. It's one provider's sample, so read it as an illustration.
- Carta on [sizing an option pool](https://carta.com/learn/startups/equity-management/option-pool/) from the hiring plan and on the roughly 20 months between a seed round and a Series A, and its pool medians by stage as reported by [Equidam](https://www.equidam.com/option-pool-size/).
- Peter Walker at Carta on [pushing back on a 20% pool](https://carta.com/data/linkedin-seed-option-pool-push-back-20-percent/) at seed.
- [BPM](https://www.bpm.com/insights/pulley-is-shutting-down/) on Pulley shutting down on December 8, 2026 and the migration to Carta.

## Where I land differently

- On data, dbt's guide says to do the least you can get away with early and that a warehouse is too soon at 10 to 20 people. I'd hold back on analysis the same way, and I'd still capture and store everything from the start.
- On the option pool, Carta's Peter Walker argues that 10 to 12% is enough at seed and that founders should push back when an investor asks for 20%. I'd size it from the hiring plan and still err generous, because running out between rounds costs more than the extra dilution.
- On levels, a lot of seed and Series A companies publish a full ladder early. I'd keep it short and private until it's working.
- On the first finance hire, the published advice splits between a controller and a strategic finance person. I'd choose based on whether the problem is trusting the numbers or using them.
