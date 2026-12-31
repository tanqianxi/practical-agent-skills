---
name: content-repurposer
description: Turn one finished piece of content (article, talk, report, video transcript, newsletter) into several shorter formats — summary, social posts, FAQ, checklist, slide outline — without inventing facts, quotes, or numbers that were not in the source. Use when someone says "repurpose this", "make posts from this article", or "turn this into a thread / FAQ / checklist". Every output traces back to a source passage.
---

# Content Repurposer

One good source, several honest derivatives. The skill's core rule:
shorter formats may select and rephrase, but they may never add.

中文说明：把一篇已完成的内容（文章、演讲稿、报告、视频转写、通讯）
改成摘要、帖子、问答、清单、提纲等短形式。只做选取和改写，
绝不新增原文没有的事实、引言或数字；每条产出都能指回原文出处。

## When to use

- The user has a finished long piece and wants shorter versions.
- A talk or transcript needs posts, a FAQ, or a one-page summary.
- The same material must fit several channels with different lengths.
- Do NOT use to write new content from a topic alone; without a source
  text, this skill has nothing to stay faithful to.

## Inputs to look for

- The full source text (or the exact excerpt to work from).
- Target formats and length limits, if the user states them.
- Audience per format, if different from the source's audience.
- Anything that must survive verbatim: names, numbers, disclaimers,
  a call to action the user provides.
- If the source is partial, say which parts you cannot see.

## Workflow

1. Read the whole source first. Write a private inventory: main claim,
   supporting points, concrete numbers, named examples, caveats.
2. Mark load-bearing facts: numbers, dates, names, quoted words.
   These may be copied exactly or dropped, never rounded or "improved".
3. For each target format, pick only the inventory items that fit its
   job: a summary keeps the claim and caveats; a checklist keeps
   steps; a FAQ keeps questions the source actually answers.
4. Draft each format in the source's own stance. Do not strengthen
   hedges ("may help" stays "may help", never becomes "will fix").
5. Traceability pass: for every sentence in every output, point to the
   source passage it came from. Any sentence with no source is cut
   or moved to a clearly labelled "suggested additions" list.
6. Length and format pass: respect stated limits, keep one idea per
   post/card/slide, and put the strongest true point first.
7. Deliver with a coverage note: what was left out of each format and
   why (length, audience, repetition), so nothing vanishes silently.

## Output format

```markdown
# Repurposed — <source title>

## Source inventory
- Main claim: <one sentence>
- Key facts/numbers: <exact list>
- Caveats: <limits the source itself states>

## <Format 1, e.g. 100-word summary>
<text>

## <Format 2, e.g. 5 social posts>
1. <post>
2. <post>

## <Format 3, e.g. FAQ>
Q: <question the source answers>
A: <answer from the source>

## Coverage note
- Left out: <material omitted per format, and why>
- Suggested additions (NOT in source, needs your approval): <list or none>
```

## Guardrails

- Never invent statistics, quotes, testimonials, or results. If a
  format "needs" a number the source lacks, write around it or flag it.
- Never change the meaning of a quote by trimming; ellipses must not
  remove a negation or a condition.
- Keep attribution attached: "the report found…" must not become a
  bare fact if the source only reported someone else's claim.
- Do not add medical, legal, financial, or safety advice the source
  does not contain, even if the format seems to invite it.
- Respect the user's rights in the source: if they did not write it
  and have no permission to republish, flag that before producing
  publish-ready derivatives.

## Example (English)

Source excerpt: "We tested the new onboarding flow with 42 users in
March. Completion rose from 61% to 74%. The gain came mostly from
removing the optional survey; support tickets about signup did not
change. Results may not generalise beyond self-serve signups."

Output:

```markdown
## Source inventory
- Main claim: New onboarding flow raised completion in a March test.
- Key facts/numbers: 42 users; completion 61% → 74%; survey removal
  drove most of the gain; signup support tickets unchanged.
- Caveats: May not generalise beyond self-serve signups.

## Social post
We tested our new onboarding with 42 users in March: completion rose
from 61% to 74%, mostly by removing the optional survey. Signup
support tickets didn't change. (Self-serve signups only — your
mileage may vary.)

## FAQ
Q: What caused the improvement?
A: Mostly removing the optional survey, per the March test.

## Coverage note
- Left out: nothing material; the caveat is kept in the post.
- Suggested additions: none.
```

Note what did NOT happen: no "13-point boost" headline without the
base rates, no claim about revenue, no dropped caveat.

## 中文示例

原文节选：“本店手冲豆每周三烘焙，建议养豆 7 天后饮用，开封后
请在 30 天内喝完。冷萃比例可用 1:12。”

输出要点：

- 清单版只保留可执行项：周三烘焙、养豆 7 天、开封 30 天内喝完、
  冷萃 1:12，数字原样保留不改写成“约一周”。
- 问答版的问题必须原文答过，如“冷萃怎么配比”，不编造水温建议。
- 原文没写的产地、风味、价格一律不补；需要就列入“建议补充”待确认。
