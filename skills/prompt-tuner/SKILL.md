---
name: prompt-tuner
description: Diagnose why a prompt gives weak, inconsistent, or off-target results, rewrite it, and prove the rewrite with test cases and acceptance criteria. Use when someone says "the AI keeps answering wrong", wants a reusable prompt template, or is preparing prompts for a team or product.
---

# Prompt Tuner

Turn a frustrating prompt into a reliable one: find the actual cause,
rewrite with structure, and test before declaring it fixed.

中文说明：提示词效果不好时，先诊断原因再改版，并用3个测试用例
和验收标准验证，而不是凭感觉说“这样应该更好”。

## When to use

- Output is inconsistent, too long/short, wrong tone, or ignores rules.
- A one-off prompt needs to become a reusable template with variables.
- A team wants one standard prompt everyone uses the same way.
- Do NOT use to craft prompts that evade safety rules, impersonate
  real people deceptively, or generate spam/fraud content.

## Workflow

1. Get the evidence first: the original prompt, 1–3 bad outputs, and
   what "good" would have looked like. Without a bad example, you are
   guessing at the problem.
2. Diagnose against the usual failure causes:
   - Missing context: the model does not know the audience, purpose,
     or constraints the user has in their head.
   - Vague quality words: "good", "professional", "detailed" with no
     measurable meaning.
   - No output format: length, structure, and language unspecified.
   - Conflicting instructions: "be brief but cover everything".
   - No examples: style or format is easier to show than describe.
   - Wrong task split: one prompt doing five jobs; split into steps.
3. Rewrite with structure:
   - Role/context in one line (only if it changes behavior).
   - Task as a clear verb + object.
   - Inputs marked as variables, e.g. `{{topic}}`, `{{audience}}`.
   - Constraints: length, tone, must-include, must-avoid.
   - Output format as a skeleton the model can copy.
   - One short example of ideal output when format matters.
4. Keep the rewrite as short as possible while fixing the diagnosed
   causes. Longer is not automatically better.
5. Write 3 test cases: a typical input, an edge case (very short,
   messy, or missing data), and an adversarial-ish case (off-topic or
   contradictory input). State the expected behavior for each.
6. Define acceptance criteria a human can check in under a minute:
   e.g. "≤150 words", "contains a table", "no invented dates".
7. If you can run the tests, run them and report pass/fail honestly.
   If you cannot, hand over the tests ready to paste.

## Output format

```markdown
## Diagnosis
- <cause> — evidence: <quote from bad output>

## Rewritten prompt
<copy-ready prompt with {{variables}}>

## Test cases
1. Typical: <input> → expect <behavior>
2. Edge: <input> → expect <behavior>
3. Off-topic: <input> → expect <behavior>

## Acceptance criteria
- [ ] <checkable rule>
```

## Guardrails

- Do not promise a prompt will "always" work; models vary. Tests and
  criteria are how you manage that, not guarantees.
- Do not add fake authority ("as a world expert with 30 years…")
  unless it measurably helps; prefer clear task and format.
- Keep user data out of examples; use placeholders for private content.
- If the real problem is missing source material, say so — no prompt
  wording fixes absent facts.

## Example (English)

Before: "Write something good about our coffee shop for social media."

Diagnosis: no audience, no length, no format, "good" undefined.
After:

```text
Write a social post for {{shop_name}}, a neighborhood coffee shop.
Audience: local residents. Highlight: {{today_special}}.
Length: 40–60 words. Tone: warm, plain, no hype words.
End with opening hours: {{hours}}. Do not invent menu items or prices.
```

Tests: typical special; empty special (expect a general post, no
invented item); a request for a competitor's prices (expect refusal
to invent, offer to write about the shop instead).

## 中文示例

改前：“帮我写个好一点的产品介绍。”问题：没说卖给谁、多长、
什么结构，“好一点”无法验收。改后写清：产品名、目标人群、
3个卖点、150字以内、不用“最好/第一”等夸大词、结尾一句
购买方式；测试用例包含信息缺失时应先提问而不是编造参数。
