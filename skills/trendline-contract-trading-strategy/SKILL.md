---
name: trendline-contract-trading-strategy
description: "趋势线合约交易策略 — a complete trendline-based futures/contract trading strategy in one system: draw an honest trend line from real swings, wait for a body-close break through it, wait for price to retest the broken line (pullback or bounce), enter in two batches on rejection (15m rejection small, then 1H rejection or 15m structure confirmation main), and take profit at the nearer of the first opposing level and 1.5 ATR. Use when someone wants the trendline system end to end. Separate from the EMA-based contract strategy; never enters on the break itself and never chases a retest that never comes."
---

# Trendline Contract Trading Strategy（趋势线合约交易策略）

One pipeline, four stages:

1. **Draw the line honestly** — real swing anchors, one fixed rule.
2. **Body-close break** — the line actually breaks, not a wick poke.
3. **Retest and rejection** — price returns to the broken line and
   refuses it; enter in two batches.
4. **Take profit** — first opposing level or 1.5 ATR, whichever nearer.

This is a separate system from the EMA-based contract strategy
(EMA trend confirmation → pullback → rejection → take profit).
Do not mix the two: a trendline break is not an EMA confirmation,
and an EMA cross does not validate a trendline trade.

Evidence note: in a Dec 2026 BTC 1H sample, trendline
break-and-retest produced far fewer qualified trades than the EMA
system (4 trades, 1 win vs 5 trades, 3 wins) because range markets
fake-break lines often. The retest-rejection filter and the
arithmetic gate below are what keep this system honest; expect
long quiet stretches with no trade. Re-measure on your own market.

## When to use

- "Give me the trendline plan: line, break, retest entry, stop,
  target."
- Running a watchlist state machine: line candidate → working line
  → broken → retest watch → triggered batch 1/2 → exited/invalidated.
- Auditing whether a break was real and whether the retest entry
  was actually earned.

## Workflow

### Stage 1 — Draw the line

- Anchors are real swings: a swing low sits below the lows of at
  least two candles on each side (mirror for highs), well separated
  with a visible leg between them. Rising swing lows carry an
  uptrend (support) line underneath; falling swing highs carry a
  downtrend (resistance) line above. No swing sequence, no line.
- Fix one anchoring rule — wick to wick, or body to body when one
  spike wick would tilt the line — and keep it for every anchor and
  touch. The line must not slice through candle bodies.
- Slope in ATR per candle, not screen degrees: under ~0.05
  shallow/durable, 0.05–0.15 normal, above ~0.2 steep — a steep
  line's break usually means deceleration, not reversal; treat
  steep-line breaks as weak signals.
- Grade by honest touches (reaction within 0.1–0.25 ATR): 2 =
  candidate, 3+ = working, 4+ over a long span = strong. Only
  working or strong lines qualify for this strategy.
- Report the line's price this candle and next, slope, touches,
  grade, and distance from price in ATR. Never re-anchor repeatedly
  to keep a view alive; at most one redraw, declared.

### Stage 2 — Body-close break

- The break is a **closed candle body beyond the line**: close on
  the far side, ideally with the body clearly through, volume
  expanding vs recent average, and swing structure breaking with it
  (first higher high after a resistance break, first lower low
  after a support break).
- A wick through that closes back is a test/sweep, not a break.
  It strengthens the line; it does not start this strategy.
- Record break time, line price at the break, closing price, and
  how far beyond the line price closed, in ATR. A close barely
  past the line (< ~0.1 ATR) is a weak break — demand a cleaner
  retest rejection or pass.
- **Never enter on the break candle.** Breaks are extended by
  definition; the entry is the retest.

### Stage 3 — Retest, rejection, two batches

After the break the line flips role: broken resistance becomes
support, broken support becomes resistance. Define the retest zone
as the line price ± 0.25 ATR, redrawn each candle as the line
moves. Wait for price to return into the zone — if it never
returns within a reasonable window (e.g. ~48 main-timeframe
candles), the setup expires; missed is missed, do not chase.

Inside the zone only, drop to ~1/4 of the main timeframe
(1H → 15m):

- **Batch 1 — 15m rejection (small size)**: closed 15m candle in
  the zone, rejection wick ≥ ~40% of range, close in the far third
  away from the line, volume expanding. This batch buys presence,
  sized to survive a second dip toward the stop.
- **Batch 2 — confirmation (main size)**, either path qualifies:
  (a) a closed **main-timeframe (1H) rejection candle** at the
  line — long rejection wick, close in the far third, volume
  expanding; or (b) **15m structure stepping the right way** after
  the first rejection — successively higher lows for a long,
  successively lower highs for a short. If neither appears, batch
  2 never fills.
- Grade the rejection in three layers: approach (tired into the
  line vs expanding momentum through it), candle (wick share,
  close location, body, volume ≥ ~1.2× average), follow-through
  (next 1–3 closes moving away). Name the outcome: **rejection**
  (refused + follow-through — trade), **sweep** (wick back through
  the line, close back on the break side — line still holds,
  often stronger), **acceptance** (closes back through the line,
  bodies stack, retest from the other side holds — break failed,
  stand aside, no averaging down).
- Stop sits beyond the line and the rejection extreme, plus
  ~0.3 ATR buffer; total stop distance preferably ≤ ~1 ATR.
  Total risk across both batches is fixed before batch 1 fills.

### Stage 4 — Take profit: first level or 1.5 ATR, whichever nearer

```
take-profit distance = min(distance to first opposing level, 1.5 ATR)
```

- First opposing level for a long: nearest prior swing high or box
  top edge overhead (mirror for shorts). Never skip it to quote a
  farther target.
- Level nearer than 1.5 ATR → target there, front-run 0.1–0.2 ATR.
- Level farther → target at entry ± 1.5 ATR. Do not reach for more.
- Arithmetic gate: if the target pays under ~1R against the planned
  stop, pass however clean the retest looked. In range markets
  this gate rejects most trendline setups — that is its job.
- Exit at target; never extend mid-trade. Early exit only on
  structural grounds: opposing rejection at/before target, or
  acceptance back through the line.

## Invalidation and state resets

- Line invalidated before break: structure flips against it or
  touches stop respecting it. Erase and redraw from new swings.
- Break failed: acceptance back through the line (closes beyond,
  retest holds from the original side). The old line resumes its
  original role; any batch already filled exits at its stop.
- Retest never comes: setup expires after the window; record it
  as missed, do not chase extension.
- Range regime: lines break back and forth. Serial trendline
  trades in chop are how accounts bleed; stand down or demand
  strong-line + clean-retest + arithmetic all at once.

## Output format

```
Timeframe: 1H main / 15m trigger (closed candles only)
Stage: line candidate | working line | broken | retest watch |
  triggered batch 1/2 | in trade | invalidated | expired
Line: anchors <time,price>→<time,price>, rule wick/body,
  slope <x> ATR/candle, touches <n>, grade, line price now/next
Break: <time>, line price <v>, close <v> (<x> ATR beyond),
  volume ×<v>, structure flip <what>
Retest zone: <bottom>–<top> (line ±0.25 ATR), distance <x> ATR,
  expires <time>
Trigger: 15m rejection evidence <wick %, close third, volume ×>
  → batch 1; 1H rejection / 15m structure → batch 2
Plan: entry ref <price>, stop <price> (<x> ATR),
  first opposing level <price> (<x> ATR),
  take profit <price> (level-capped | 1.5 ATR-capped), <x>R
Invalidation: acceptance back through the line / expiry
Next check: <candle close or event that changes the stage>
```

## Guardrails

- Closed candles only; wick pokes are tests, not breaks.
- Working/strong lines only; candidate lines are watch-only.
- Never enter on the break; the retest rejection is the entry.
- Lower-timeframe triggers count only inside the retest zone.
- One line, one zone, one target — fixed before entry, none
  renegotiated mid-trade.
- Keep this system separate from the EMA contract strategy;
  do not borrow confirmation from one to justify the other.
- This strategy plans and grades; it does not promise profit.
  Position sizing, leverage, fees, and funding must still leave
  the capped target profitable after costs.

## Example

BTC 1H, ATR 430. Descending line through swing highs 45,594
(Dec 22 05:00) and 45,887 (Dec 22 11:00 area) — working line,
three touches. Dec 22 06:00 closes at 45,510 through the line at
45,018 on expanding volume: body-close break up, no chase. Retest
zone 44,910–45,126. Price returns; 07:30 a 15m candle prints a
long lower wick in the zone and closes in the upper third →
batch 1 long 44,967. Stop 44,717 (below line + buffer). First
opposing level 45,220 is nearer than entry + 1.5 ATR (45,612),
so take profit 45,220, about 1.0R — reached 10:00. No 1H
rejection or 15m structure confirmation appeared before the
target, so batch 2 never filled; the fast target is the design,
not a flaw.

中文示例：BTC 1小时，ATR=430。下降趋势线连接摆动高点，三个
触点，工作线。12月22日06:00收盘实体突破45018的线、放量——
破位成立，不追。回踩区44910–45126。价格回踩进区，07:30的
15分钟K长下影、收上三分之一，第一批小仓多44967。止损44717
（线下方加缓冲）。上方第一指引位45220比1.5ATR封顶45612近，
止盈45220，约1.0R，10:00到达。目标到之前没出现1小时拒绝K
或15分钟结构确认，第二批没补——止盈定得近、走得快，是设计
如此，不是缺陷。
