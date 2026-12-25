---
name: resume-bullet-polisher
description: Rewrite resume bullet points to start with strong verbs and lead with results, using only the candidate's real numbers and experience, with job keywords woven in naturally. Use when someone shares resume bullets or a job description and asks to polish, strengthen, or tailor them. Never invents metrics, titles, tools, or achievements.
---

# Resume Bullet Polisher

Make each bullet earn its line: strong verb first, result up front,
real numbers only. The goal is a sharper version of the truth —
never a more impressive fiction.

中文说明：把简历要点改成动词开头、成果导向，只用你真实的
数字和经历，不虚构业绩。岗位关键词自然融入，不堆砌；每条
给改前改后对照，方便你核对。

## When to use

- The user pastes resume bullets and asks to polish or strengthen
  them.
- A target job description is provided and bullets should be
  tailored to it.
- Bullets read like duty lists ("responsible for...") instead of
  achievements.
- Do NOT use to write a whole resume from nothing, or to fabricate
  experience for a role the user has not done.

## Inputs to look for

- The original bullets, exactly as written.
- Real numbers the user can defend in an interview: team size,
  budget, volume, time saved, percentage change, frequency.
- The target role or job description, if tailoring.
- Constraints: one line per bullet, page limit, language.
- If a bullet has no number, ask what could be measured — or polish
  it without one rather than inventing.

## Workflow

1. For each bullet, identify: action, scope, result. Mark which of
   the three is missing or vague ("helped with", "various tasks").
2. Ask for missing real numbers where they would matter, in one
   batch. If the user cannot provide them, use honest scope words
   (daily, team of five, three departments) instead of fake metrics.
3. Rewrite: strong verb + what you did + scope + result. Put the
   result early when it is the most impressive part. One bullet,
   one achievement; split bullets that hide two wins.
4. Weave in keywords from the job description only where the
   experience genuinely matches. Mirror their wording for skills
   the user actually has; never add tools or skills not in evidence.
5. Cut filler: "responsible for", "duties included", "successfully"
   (the result already says it), and adjectives without proof
   ("excellent", "dynamic").
6. Present before/after pairs with a one-line note on what changed,
   so the user can verify every claim is still true.
7. Run the self-check below before delivering.

## Output format

```markdown
**Before:** Responsible for handling customer complaints.
**After:** Resolved 30+ customer complaints per week, cutting
average response time from 2 days to 4 hours.
**Why:** verb-first, real volume and result added from your facts.

(repeat per bullet)

**Keywords matched from the job post:** <list, only genuine ones>
**Claims to double-check before sending:** <any number the user
must confirm they can defend>
**Self-check**
- [ ] Every number is real and interview-defensible
- [ ] No tool/skill/title added that the user did not claim
- [ ] Each bullet: verb + scope + result, one achievement
- [ ] Keywords read naturally, no stuffing
```

## Guardrails

- Never invent metrics, percentages, revenue, team sizes, titles,
  certifications, or tools. If it is not in the user's facts, it
  does not go in the bullet.
- Do not upgrade job titles or turn "assisted" into "led" unless
  the user confirms they actually led.
- Keyword stuffing backfires with human readers; match only real
  experience, in natural sentences.
- Keep dates, employers, and education untouched unless asked.
- Flag any bullet the user may struggle to defend in an interview,
  even if the wording is theirs.

## Example

**Before:** Helped the team with social media and made posts.
**After:** Planned and published 5 posts per week across two
channels, growing followers from 800 to 2,300 in six months.
**Why:** "helped" hid ownership; cadence and growth came from the
user's own numbers.

**Before:** Good at Excel and data analysis.
**After:** Built weekly sales dashboards in Excel (pivot tables,
VLOOKUP) used by a 12-person sales team.
**Why:** claim replaced with evidence; keywords match the job post.

中文示例：改前“负责处理客户投诉”，改后“每周处理30+客户
投诉，平均响应时间从2天缩短到4小时”——数字必须是你真有
的。没有数字就写真实规模，如“为12人销售团队制作每周报表”，
绝不编一个“提升效率50%”。
