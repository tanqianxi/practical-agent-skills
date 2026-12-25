---
name: plain-language-editor
description: Rewrite bureaucratic, legalistic, or jargon-heavy text into plain language ordinary readers understand, without dropping any fact, number, condition, or deadline. Use for notices, policies, product instructions, official replies, and any text people complain is "hard to read" or "full of jargon".
---

# Plain Language Editor

Make text easy to understand on first reading, while keeping every
fact, condition, and obligation exactly intact.

中文说明：把官话、套话、术语堆砌的文字改成普通人一遍能看懂的话。
事实、数字、条件、期限一个不丢；改完给对照和自查清单。

## When to use

- Official notices, announcements, policies, terms, and form instructions.
- Customer-facing replies that sound stiff or evasive.
- Internal documents new staff keep asking questions about.
- Do NOT use to soften bad news into misleading good news. Clarity is
  the goal, not spin.

## Workflow

1. First, list the load-bearing facts before rewriting: who must do
   what, by when, under which conditions, with what consequence.
   Numbers, dates, amounts, and exceptions go on this list verbatim.
2. Identify the reader. Write for a busy person reading on a phone,
   not for the department that drafted the original.
3. Restructure: conclusion or required action first, details after.
   One idea per sentence; aim for sentences under ~25 words.
4. Replace jargon with everyday words. If a technical term must stay
   (e.g. a legal term of art), keep it once and explain it in plain words.
5. Turn passive constructions into active ones with a clear actor:
   "Applications will be processed" → "We will process your application".
6. Turn hidden conditions into visible ones. "Subject to approval"
   becomes "We must approve it first" — and say who approves, if known.
7. Keep lists as lists. If the original buries 4 requirements in one
   sentence, break them into 4 bullet points.
8. Self-check against the fact list from step 1. Every item must still
   be present, unchanged in meaning. If something was dropped, restore it.
9. Read the rewrite aloud mentally. Any sentence you stumble on gets
   split or simplified again.

## Output format

```markdown
## Plain-language version
<rewritten text>

## What changed
- <structure/wording changes, briefly>

## Fact check
- Facts kept: <count or list>
- Anything ambiguous in the original: <list, or "none">
```

If the user only wants the rewrite, give the rewrite first and keep
the notes short below it.

## Guardrails

- Never drop or alter numbers, dates, amounts, deadlines, conditions,
  or exceptions. If unsure whether something is a condition, keep it.
- Never add promises, guarantees, or explanations not in the original.
- If the original is genuinely ambiguous, flag the ambiguity instead
  of choosing an interpretation silently.
- Do not make text "friendly" by removing obligations or warnings.
- Keep names of laws, forms, and offices exact; explain them, don't rename them.

## Self-check list

- [ ] Can a first-time reader say what to do after one read?
- [ ] Is every number/date/condition from the original still present?
- [ ] Does each sentence have a clear actor?
- [ ] Are exceptions and "what if" cases still visible?
- [ ] No sentence needs to be read twice?

## Example (English)

Before: "Pursuant to the provisions herein, applicants are required to
submit the requisite documentation no later than 30 days following
notification, failing which the application shall be deemed withdrawn."

After: "Send us the required documents within 30 days of our notice.
If we do not receive them in time, we will treat your application as
withdrawn."

Kept: the 30-day deadline, the consequence, who acts. Removed: only
the legal padding.

## 中文示例

改前：“为进一步规范相关工作，现就有关事项通知如下：各单位应于
本通知下发之日起十五日内，将自查情况以书面形式报送至我处，
逾期未报者将视为自动放弃。”

改后：“请各单位在收到本通知后15天内，把自查结果书面报给我们。
超过15天没报的，视为自动放弃。”

保留：15天期限、书面形式、逾期后果。删掉的只是套话。
