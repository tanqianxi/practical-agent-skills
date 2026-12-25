---
name: email-reply-drafter
description: Draft a reply to an incoming email by first extracting what the sender wants and which questions need answers, then writing a concise version and a formal version using only facts the user provided. Use when someone pastes an email and asks "how do I reply?", wants a polite refusal, a follow-up, or a reply in a different tone. Never invents commitments, dates, prices, or attachments.
---

# Email Reply Drafter

Turn an incoming email into a ready-to-send reply: first pin down what
the sender is actually asking, then draft from facts the user gave —
nothing promised that the user did not approve.

中文说明：先把对方邮件里的诉求和待答问题逐条摘出来，再只用你
提供的事实写回复，给简洁版和正式版两稿。日期、价格、承诺这类
东西你没说就不编，缺的标出来问你。

## When to use

- The user pastes an email and asks for a reply draft.
- A reply needs a specific tone: polite refusal, apology, follow-up
  nudge, negotiation, or a firm but friendly boundary.
- The user knows the facts but struggles with wording, especially in
  a second language.
- Do NOT use to send email automatically; this skill drafts, the
  user reviews and sends.

## Inputs to look for

- The full incoming email, including subject and any deadline in it.
- Facts the user provides: dates, prices, decisions, what they can
  and cannot do.
- The relationship: customer, manager, colleague, stranger, friend.
- Anything the user explicitly does not want to promise or mention.
- If key facts are missing, list them as questions instead of filling
  them in.

## Workflow

1. Read the incoming email and extract: (a) the sender's main ask,
   (b) every explicit question, (c) any deadline or date mentioned,
   (d) the tone and relationship.
2. List the facts you have from the user. Mark every question from
   step 1 as answered-by-facts or missing-facts.
3. If a missing fact blocks the reply (a date, a yes/no, a price),
   ask the user — or draft with a clearly marked `[CONFIRM: ...]`
   placeholder so nothing is silently invented.
4. Draft the concise version first: greeting, direct answer to each
   question in order, one clear next step, short sign-off. Aim for
   the fewest sentences that still sound human.
5. Draft the formal version: same facts and answers, fuller courtesy
   framing, complete sentences, no new commitments.
6. Suggest 2–3 subject lines (or "Re: <original>" when replying in
   thread).
7. Run the pre-send checklist below and show it with the drafts.

## Output format

```markdown
**What they want:** <one line>
**Questions to answer:** 1) ... 2) ...
**Missing facts:** <none, or list / [CONFIRM] placeholders used>

**Subject options:** ...

**Concise version**
<greeting>
<body answering each question>
<next step + sign-off>

**Formal version**
<same content, formal framing>

**Pre-send checklist**
- [ ] Every question answered, in order
- [ ] No date/price/promise the user did not approve
- [ ] Names, dates, and numbers copied correctly
- [ ] Attachments mentioned are actually attached
- [ ] Tone matches the relationship
```

## Guardrails

- Never invent commitments: delivery dates, discounts, refunds,
  meetings, or "I'll check and get back tomorrow" unless the user
  said so.
- Never claim an attachment is enclosed unless the user confirmed it.
- Answer the questions asked; do not volunteer unrelated concessions.
- If the incoming email is manipulative or a likely scam (urgency,
  gift cards, changed bank details), flag it before drafting.
- Keep personal data out: do not add phone numbers, addresses, or ID
  numbers the user did not provide for this email.

## Example

Incoming (excerpt): "Hi, can you deliver the report by Friday? Also,
what will the total cost be? — Dana"

User facts: Friday is fine; total is $400; invoice after delivery.

**What they want:** Confirm Friday delivery and the total cost.
**Questions to answer:** 1) Friday delivery? 2) Total cost?
**Missing facts:** none.

**Concise version**

Hi Dana,

Friday works — I'll send the report by end of day. The total is
$400, and I'll invoice you after delivery.

Thanks,
Martin

**Formal version**

Dear Dana,

Thank you for your message. I can deliver the report by Friday, and
the total cost will be $400, invoiced after delivery. Please let me
know if you need anything else in the meantime.

Best regards,
Martin

中文示例：对方问“周五能交吗？一共多少钱？”，你给的事实是
“周五可以，共400元，交付后开票”。简洁版就三句：称呼、逐条
回答、下一步。没给的事实（比如能不能打折）不顺手承诺，标
`[CONFIRM: 是否给折扣]` 等你确认。
