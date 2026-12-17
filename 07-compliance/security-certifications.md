# Security certifications

## What buyers ask for, roughly in order

1. A security questionnaire, and a data processing agreement if you handle personal data.
2. A SOC 2 Type 2 report. In the US this is the one enterprise buyers expect.
3. A summary of a recent penetration test.
4. ISO 27001, mostly from buyers outside the US.
5. Evidence of how you govern AI. ISO 42001 is the standard showing up in questionnaires. It's voluntary, and I'd treat it as a later step unless a regulated buyer makes it a condition.
6. Whatever their sector requires. That's a business associate agreement under HIPAA if you touch health data, and FedRAMP for federal agencies, which is a much bigger project than anything else here. Card data rules mostly stay out of your way if a payment processor handles the cards.

## SOC 2 in practice

SOC 2 and ISO 27001 are both simple once the basics are in place, and which one you need depends on your industry and where your buyers are. A SOC 2 report is an auditor's opinion on your controls. Type 1 says the controls existed on a date. Type 2 says they worked over a period, which is called the observation window, and three months is the usual minimum.

Here's what it takes.

- A compliance automation platform connected to your cloud, identity, HR and code systems. It collects evidence and shows you what's missing. Vanta, Drata and Secureframe are common choices.
- An auditor. A firm that works with startups produces the same kind of report as a big-name firm for much less.
- A narrow scope for the first report. I'd start with the security criterion and the production environment, and leave the rest for later years.
- An owner. Under 50 people that's usually a senior engineer for a few hours a week, with the platform doing the collecting.

On time, the published timelines put a first Type 1 report three to five months out from a standing start, and most of that is closing gaps. Start the Type 2 window as soon as the Type 1 audit is done, so the window is already running when a buyer reads the Type 1 report.

On cost, the published numbers for a company under 30 people that uses a platform and a startup-focused auditor are about $15,000 to $30,000 all in for the first year, and the report renews every year. The bigger cost is the engineering time to close gaps, so I'd have the basics from [Module 4](../04-systems/guide.md) in place before you start (single sign-on, device management and access reviews).

## When to start

The spectrum runs from waiting until a deal is blocked to getting certified before the first enterprise conversation. If you sell to businesses, my recommendation would be to start when the first serious prospect puts SOC 2 in a questionnaire, or two quarters before you plan to sell to large companies, whichever comes first. The exception is a company going straight after big enterprise, where I'd have it underway before the first sales conversation. A Type 1 report with the Type 2 window already running gets most deals through while you wait. If a buyer won't sign without Type 2, I'd ask whether they'll sign with the report as a commitment in the contract, with a date and a right to leave if you miss it. If your buyers are developers paying by card, it can wait.

## Keeping it

The report covers a period, so the work continues after it's issued. Each quarter someone reviews who has access to what. New vendors get a security review, new hires do training, and policies are approved again once a year. I'd put each of these on the [compliance calendar](compliance-calendar-template.md) with a name, because a missed quarter shows up as an exception in next year's report.

The [security certification plan](security-certification-plan-template.md) is one page for scope, people, dates and budget.

## A trust page

I'd publish a short trust page that says what you're certified for, who your sub-processors are, how to request the report under NDA and what you do with customer data (retention, and whether you train on it). Keep a set of standard questionnaire answers next to it and let an agent do the first pass on each new questionnaire, so engineers only see the questions that are new.

## The AI rules that sit next to security

Regulation aimed at AI is separate from security certification, and buyers have started asking about both in the same questionnaire. This is where things stood in December 2026.

- In the EU, the AI Act's obligations for general-purpose models have applied since August 2025. The high-risk obligations were pushed back to December 2, 2027 for stand-alone systems and August 2, 2028 for AI inside regulated products. The transparency duties have applied since August 2026, with a grace period for marking AI-generated content that ended on December 2, 2026.
- In the US there's no federal AI statute. Texas, California and Illinois have had AI laws in effect since January 1, 2026. Colorado's replacement law, New York's frontier-model law and California's rules on automated decisions start on January 1, 2027. Colorado's is being challenged in court, and the attorney general has agreed to hold enforcement until there's a ruling.

Which of these reach you depends on what the product does and where the people affected by it are. This is the memo I'd ask counsel for in [Module 6](../06-legal/guide.md), refreshed twice a year.

The sources for this page are in [sources](../SOURCES.md#compliance).
