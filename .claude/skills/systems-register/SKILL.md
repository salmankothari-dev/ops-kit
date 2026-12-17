---
name: systems-register
description: Draft the systems register or an AI usage policy, from the Systems module. Use when someone asks about the internal stack, who owns which tool, what agents are allowed to do, or rules for using AI tools at work.
---

# Systems register

## Before you start

Read `work/company.md` if it exists and use what's there before asking for anything. If it doesn't exist, run the `start-here` skill first.

## Which document to write

| They asked about | Fill in | Write to |
|---|---|---|
| The stack, owners or agents doing ops work | `04-systems/systems-register-template.md` | `work/systems-register.md` |
| Rules for using AI tools at work | `04-systems/ai-usage-policy-template.md` | `work/ai-usage-policy.md` |

## Inputs

Use what the founder has already given you. Ask only for what's missing from this list and would change the draft, and only if the founder hasn't already answered a round of questions in this run. After that, mark what's missing as `[unknown: who would know]`:

- The tools in use and who administers each
- Whether there's single sign-on and device management
- Which agents do ops work today and what each can change
- Which AI tools people use
- What customer contracts say about customer data

## Steps

1. Read `04-systems/guide.md`, including "How I'd choose a tool" and "By size".
2. For the register, write one row per tool the founder named, with an owner. Don't add tools they didn't mention. List the gaps the guide would expect at this size as open questions.
3. For the policy, fill in the template from what the founder said about tools and customer commitments.
4. If a customer is asking for SOC 2 or another certification, list the `compliance-calendar` skill as next.
5. Lead with a recommendation the founder could act on this week, then the assumptions, then the document, then open questions with who could answer each.

## Output

- The file in the table above for the document you wrote

## Guardrails

- Don't say a tool has a feature, an API or a certification unless the founder told you or you read it on the vendor's site.
- Don't quote tool prices from memory.
- The policy is a starting point. Say that counsel should review it before it goes out.
