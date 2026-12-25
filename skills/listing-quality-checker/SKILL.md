---
name: listing-quality-checker
description: Review an online product listing (title, description, images text, delivery and after-sales notes) for search keywords, clarity of contents, exaggerated or risky claims, and missing buyer information. Use before publishing a listing or when a product gets views but no orders. Platform-neutral; it checks quality, not any one marketplace's rules.
---

# Listing Quality Checker

Score a product listing the way a buyer reads it, then give concrete
fixes instead of vague advice like "make the title better".

中文说明：按买家视角给商品标题和描述做质检——搜索词有没有、
内容清单写没写清、有没有夸大或违规表述、发货售后说没说明白，
逐项打分并给改法。通用电商口径，不针对某个平台规则。

## When to use

- Before publishing a new listing.
- A listing gets views but few orders or many repetitive questions.
- Rewriting old listings in a batch with a consistent standard.
- Do NOT use to help disguise prohibited goods or evade platform
  rules; flag risky claims so they can be removed, not hidden.

## Inputs to ask for if missing

- The full title and description text.
- What the buyer actually receives (files, items, quantities, format).
- Price, delivery method and time, refund/after-sales terms.
- Target buyer and the words they would type into search.

## Workflow

1. Title check:
   - Does it contain the words a buyer would search (product type +
     use case + key spec), in the first half?
   - Is it specific (quantity, format, audience) rather than hype
     ("best ever", "must buy")?
   - Any keyword stuffing, repeated words, or unrelated trending terms?
2. Contents check: can the buyer list exactly what they receive?
   Quantities, formats, sizes, versions, and what is NOT included.
   Vague phrases like "rich materials" fail this check.
3. Claims check: flag absolutes and unverifiable promises ("100%
   effective", "guaranteed income", "official", "No.1") and anything
   that could mislead about results, licensing, or origin.
4. Delivery check: how and when the buyer receives it, what they must
   do (leave a message, check email), and what happens if it fails.
5. After-sales check: refund/replacement conditions stated plainly,
   especially limits (e.g. digital goods) — stated before purchase,
   not discovered after.
6. Readability check: short paragraphs, scannable structure, no wall
   of text; key facts visible without expanding "read more".
7. Score each area 0–2 (missing / weak / good), then list fixes in
   order of impact, each with a rewritten example line.

## Output format

```markdown
# Listing check — <product>
Scores: Title _/2 · Contents _/2 · Claims _/2 · Delivery _/2 ·
After-sales _/2 · Readability _/2 · Total _/12

## Fix first (highest impact)
1. <problem> → <rewritten line>

## Also improve
- ...

## Risky wording to remove
- "<quote>" — why it is risky
```

## Guardrails

- Never help write deceptive claims, fake reviews, or disguised
  prohibited items. Suggest honest replacements instead.
- Do not invent product contents, quantities, or delivery promises;
  mark missing information as a question for the seller.
- Keep advice platform-neutral unless the user names a platform and
  provides its rules; do not fabricate platform policies.
- Judge the listing text given; do not assume images say what the
  text does not.

## Example (English)

Title before: "Amazing super pack!!! Best materials must buy!!!"
Title after: "Resume Templates Pack — 40 Word + PDF Templates with
Cover Letters for New Graduates"

Why: searchable words first (resume templates), quantity and format
stated, audience named, hype removed. Contents section then lists the
40 templates, file formats, and "fonts not included" explicitly.

## 中文示例

标题改前：“超值大礼包！！！必买资料！！！”
标题改后：“简历模板包 40套 Word+PDF 应届生求职 附求职信模板”

问题：原标题没有买家会搜的词，也没说清数量和格式。改后搜索词
在前、数量格式写明；描述里再逐项列清包含什么、不包含什么、
怎么发货、文件打不开怎么办。
