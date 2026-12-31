---
name: decision-comparison
description: Compare two or more options (tools, vendors, plans, job offers, purchases) with weighted criteria, honest scores, and a sensitivity check that shows what would flip the result. Use when someone asks "which should I choose?", "help me decide between…", or is stuck going back and forth. Uses only facts the user provides or that are verified, and marks every unknown instead of filling it with a guess.
---

# Decision Comparison

Make a stuck decision decidable: name the criteria that actually
matter, weight them before scoring, and show exactly which assumption
the answer depends on.

中文说明：把“选哪个”变成可算的对比：先定标准和权重、再打分，
最后做敏感性检查——哪个假设一变，结论就翻盘。未知项标“未知”，
不用猜测填空。

## When to use

- The user is choosing between named options and keeps circling.
- A purchase, tool, vendor, plan, or offer needs a side-by-side view.
- A team disagrees and needs the disagreement located, not argued over.
- Do NOT use to dress up a decision already made; if the user only
  wants justification, say so and keep the scoring honest anyway.

## Inputs to look for

- The options, stated exactly as the user names them.
- The user's real constraints: budget ceiling, deadline, must-haves,
  deal-breakers. A deal-breaker eliminates an option before scoring.
- Facts per option: price, features, limits — only from the user or
  a source you can cite. Everything else is "unknown".
- Who decides, and by when. A decision with no deadline can wait for
  the one missing fact that matters most.

## Workflow

1. List options and apply deal-breakers first. An option that breaks
   a hard constraint is out, with the reason written next to it.
2. Agree criteria before scoring. Keep 4–7 criteria; merge overlaps.
   Each criterion must be observable ("monthly cost", not "quality").
3. Weight the criteria (must sum to 100). Ask the user to adjust;
   if they will not, propose weights and label them as your proposal.
4. Score each option 1–5 per criterion, with a one-line reason that
   cites a fact. Unknown facts score "?" and are excluded, with the
   total shown as a range instead of a fake precise number.
5. Compute weighted totals. Show the arithmetic; never hide it.
6. Sensitivity check: find the smallest change that flips the winner
   (one weight moved, one unknown resolved the other way). State it
   plainly: "B wins unless setup time matters twice as much."
7. Recommend, with conditions: the winner, why, what to verify before
   committing, and the trigger to revisit ("if price rises above X").

## Output format

```markdown
# Decision — <question>

## Options and deal-breakers
- <Option A> — in
- <Option B> — out: <hard constraint it breaks> (if any)

## Criteria and weights
| Criterion | Weight | Why it matters here |
|-----------|--------|---------------------|
| <criterion> | 30 | <one line> |

## Scores (1–5, ? = unknown)
| Criterion | A | B | Evidence |
|-----------|---|---|----------|
| <criterion> | 4 | ? | <fact or "not provided"> |

## Totals
- A: <weighted total>   B: <total or range>

## Sensitivity check
- <smallest change that flips the result>

## Recommendation
- Choose <X>, provided <verification step>. Revisit if <trigger>.
```

## Guardrails

- Never invent prices, features, ratings, or contract terms. Unknown
  stays "?" until the user or a cited source supplies it.
- Weights come before scores. Re-weighting after seeing totals to
  favour a preferred option must be disclosed if the user asks for it.
- A tie is a valid result. Say what single fact would break it
  instead of manufacturing a winner.
- Keep the user's values in charge: if they weight cost over speed,
  score that way even if you would choose differently.
- For medical, legal, or financial decisions, structure the comparison
  but recommend qualified professional advice for the final call.

## Example (English)

Input: "Choose between Tool A ($20/mo, exports CSV, no API) and
Tool B ($45/mo, API, CSV export). Budget cap $50/mo. I automate
weekly reports but could do them by hand."

Output highlights:

```markdown
## Criteria and weights
| Criterion | Weight | Why it matters here |
|-----------|--------|---------------------|
| Automation (API) | 40 | Weekly reports are the main pain |
| Monthly cost | 35 | Cap is $50; cheaper leaves headroom |
| CSV export | 25 | Needed for records either way |

## Scores (1–5)
| Criterion | A | B | Evidence |
|-----------|---|---|----------|
| Automation (API) | 1 | 5 | A: no API. B: API included |
| Monthly cost | 5 | 2 | $20 vs $45, both under cap |
| CSV export | 5 | 5 | Both export CSV |

## Totals
- A: 40×1 + 35×5 + 25×5 = 340/500
- B: 40×5 + 35×2 + 25×5 = 395/500

## Sensitivity check
- If automation weight drops below ~25 (hand-doing reports is fine),
  A wins on cost. The decision is really "is automation worth $25/mo?"

## Recommendation
- Choose B if weekly automation will actually be set up; verify the
  API covers report generation, not just reading data, before paying.
```

## 中文示例

输入：“两家云服务器：甲 99 元/月、2 核 4G、流量不限；乙 79 元/月、
2 核 2G、流量 1TB。跑一个小站，图片多。”

输出要点：

- 先过硬约束：预算、备案、地域等没说清的先标待确认，不替用户假设。
- 标准示例：内存 35、流量 35、价格 30（权重先定、用户可改）。
- 未知项（如甲的带宽峰值）打“?”，总分给区间不给假精确数。
- 敏感性：若月流量实际低于 1TB，乙可能反超——先查上月流量再定。
