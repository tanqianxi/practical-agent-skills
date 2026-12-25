---
name: fact-check-brief
description: Break a claim, article, or viral post into individual checkable statements, assess the evidence for each, and produce a short brief with confidence levels. Use when someone asks "is this true?", shares a suspicious screenshot or statistic, or wants claims verified before forwarding or publishing. Never invents sources.
---

# Fact-Check Brief

Turn "is this true?" into a structured answer: which parts check out,
which do not, and which nobody can verify yet.

中文说明：把一条说法、一篇文章或一张截图拆成可核查的小主张，
逐条看证据、标置信度，区分事实、观点和未证实。没有来源就说没有，
绝不编造出处。

## When to use

- A viral post, screenshot, statistic, or quote needs checking.
- Before publishing or forwarding a claim that could mislead people.
- Comparing two conflicting reports about the same event.
- Do NOT use to give a legal, medical, or financial verdict; flag that
  those need a qualified professional.

## Workflow

1. Restate the claim in one neutral sentence. Strip loaded words
   ("shocking", "they don't want you to know") without changing meaning.
2. Split it into atomic claims: each one a single fact that could be
   true or false on its own (who, what, when, where, how much).
3. For each atomic claim, look for evidence:
   - Primary sources first (original document, data, recording).
   - Then reputable reporting that names its sources.
   - Screenshots and reposts are not evidence by themselves.
4. Record what you actually found, with links or precise references.
   If you cannot access sources, say the claim is unverified rather
   than guessing from memory.
5. Rate each claim: Supported / Partly supported / Unsupported /
   Contradicted / Unverifiable, with one line of reasoning.
6. Separate facts from opinions and predictions. An opinion cannot be
   "false", but note when it is presented as if it were a fact.
7. Check numbers separately: units, time period, denominator, and
   whether a percentage is relative or absolute. Most viral statistics
   fail here, not on the headline number.
8. Check images/video claims: is the material from the claimed time
   and place, or recycled from an older event?
9. Write the verdict last, after the evidence, in plain language.

## Output format

```markdown
# Fact-check brief
Claim: <neutral restatement>

| # | Atomic claim | Verdict | Evidence |
|---|--------------|---------|----------|
| 1 | ... | Supported | <source + what it shows> |

## Overall
<2–4 sentences: what holds up, what doesn't, what remains unknown>

## Confidence
<High / Medium / Low, and why>
```

## Guardrails

- Never invent sources, quotes, statistics, or links. "No reliable
  source found" is a valid and useful result.
- Do not treat repetition as evidence; ten reposts of one screenshot
  are still one unverified screenshot.
- Distinguish "no evidence for" from "evidence against".
- Date your check: facts about ongoing events can change.
- If the claim involves a real person's reputation, be extra careful:
  unverified allegations must be labeled as such, never repeated as fact.
- State your own limits: paywalled, deleted, or inaccessible sources.

## Example (English)

Claim: "The city banned all cars downtown starting Monday."

Atomic claims: (1) A ban exists. (2) It covers all cars. (3) It starts
Monday. Evidence: city notice restricts private cars on two streets,
weekdays only, starting next month. Verdict: Partly supported — a
restriction exists, but "all cars", "downtown", and "Monday" are wrong.

## 中文示例

说法：“某地学校下周起全部停课。”拆解：①是否停课 ②范围是否
“全部” ③时间是否下周。核查：教育部门通知为两所学校因维修
停课三天，其余正常。结论：部分属实——有停课，但范围和时间
都被夸大；转发时应附原通知，不要只转截图标题。
