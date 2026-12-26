---
name: contract-trading-strategy
description: A complete futures/contract trading strategy in one pipeline — judge the trend reversal in stages (EMA9×EMA52 warning, EMA21×EMA52 confirmation), draw honest trend lines, define the pullback/bounce waiting zone from the breakout base, EMA21, and retracement overlap, trigger in two batches when price rejects the zone (15m rejection small, then 1H rejection or 15m structure confirmation main), and take profit at the nearer of the first opposing level and 1.5 ATR. Use when someone wants one end-to-end plan — direction, waiting zone, entry trigger, stop, and target — instead of separate indicators. Never chases extension after confirmation and never moves the target farther mid-trade.
---

# Contract Trading Strategy（合约交易策略）

One pipeline, five stages. Each stage answers one question and hands
a number to the next:

1. **Has the trend turned?** — reversal judgment in stages.
2. **Where are the lines?** — honest trend lines, priced.
3. **Where do I wait?** — the pullback/bounce zone.
4. **Has price rejected the zone?** — the entry trigger.
5. **Where do I get out?** — one target, capped at 1.5 ATR.

The philosophy: confirmation is late by design, so never chase it;
the money is made waiting at a pre-defined zone, entering on
rejection, and banking the highest-probability segment of the move.

Evidence base (BTC perpetual 1H, 180 days, 4,298 closed candles;
re-measure on your market/timeframe): EMA9×EMA52 warnings later
confirmed 87% of the time but whipsawed 31%; EMA21×EMA52
confirmations whipsawed 18%, 12% with slope agreement; at
confirmation price sat a median 1.33 ATR from EMA21; after
confirmation price travelled ≥1.5 ATR 74% of the time, ≥3 ATR
only 51%.

## When to use

- "Give me the full plan: direction, where to wait, entry, stop,
  target."
- Running a watchlist state machine each candle close:
  no signal → warning → confirmed → zone watch → triggered →
  in trade → exited/invalidated.
- Auditing a trade idea for the stage it is actually in.

## Workflow

### Stage 1 — Trend reversal: warning, then confirmation

Read structure first: higher highs/lows = uptrend, lower highs/lows
= downtrend, overlapping swings = range. A reversal must eventually
flip the swing sequence.

- **Warning**: EMA9 crosses EMA52 on a closed candle. Report
  "reversal warning", start watching, do not act. If swing
  structure is still intact against the warning, grade it weak.
  If EMA9/21/52 are tangled within ~0.2 ATR, it is a range and
  crosses are noise — say so.
- **Confirmation**: EMA21 crosses EMA52 **and** EMA52's slope over
  the last ~6 candles points the same way. Supporting evidence:
  price closing beyond EMA52, first flipped swing (higher low /
  lower high), 12-candle closing extreme. Only now report
  "reversal confirmed", with time and values.
- **Strength**: separation (EMA21−EMA52) in ATR — near zero is
  newborn/fake, widening is establishing, price >2 ATR from EMA21
  is extended. ADX(14) <20 = range, downgrade; ADX rising through
  20–25 is the strongest combination. MACD is EMA arithmetic —
  never count it as independent confirmation.
- One parameter set, stated in every report. EMA20×EMA50 behaves
  almost like EMA21×EMA52; pick one and keep it.

### Stage 2 — Trend lines: drawn honestly, priced every candle

- Anchors are real swings: a swing low is below the lows of at
  least two candles on each side (mirror for highs), well separated
  with a visible leg between them. Rising swing lows carry an
  uptrend line underneath; falling swing highs carry a downtrend
  line above. No swing sequence, no line.
- Fix one anchoring rule — wick to wick, or body to body when one
  spike wick would tilt the line — and keep it for every anchor and
  touch. The line must not slice through candle bodies; if it does,
  the anchors are wrong.
- Slope is measured in ATR per candle, not screen degrees:
  under ~0.05 shallow/durable, 0.05–0.15 normal, above ~0.2 steep
  (its break usually means deceleration, not reversal).
- Grade by honest touches (reaction within 0.1–0.25 ATR of the
  line): 2 = candidate, 3+ = working, 4+ over a long span = strong.
- A wick through that closes back is a test/sweep, not a break.
  A break is a close beyond the line, stronger when structure
  breaks with it. After a break the line flips role on retest.
- Never re-anchor repeatedly to keep a view alive. Report the
  line's price this candle and next, and distance in ATR.

### Stage 3 — Pullback/bounce zone: where to wait

Confirmation arrives extended, so define the waiting zone from
three references (turn up shown; mirror for turn down):

1. **Breakout base edge** — top of the consolidation box price
   broke from, or last swing high before the break. Densest
   orders; a pullback here is a breakout retest.
2. **EMA21** — the dynamic mean; redraw the zone as it moves.
3. **Retracement band** — 38.2–61.8% of the impulse leg from the
   reversal's starting swing to the post-confirmation extreme.
   Deeper than 61.8% with no rejection = probably a fake turn.

Overlap of the three = **standard zone**, width ~0.5–1 ATR.
No overlap → two tiers: shallow (EMA9/38.2%, strong trends only,
first batch only) and standard (EMA21 + base edge + ~50%).
Report zone top/bottom, width in ATR, defining references, and
distance from price. Never widen the zone after price arrives.

### Stage 4 — Rejection trigger: two batches inside the zone

Outside the zone, lower-timeframe signals are ignored. Inside it,
drop to ~1/4 of the main timeframe (1H → 15m):

- **Batch 1 — lower-timeframe rejection (small size)**: closed 15m
  candle in the zone, rejection wick ≥ ~40% of range, close in the
  far third away from the zone's far edge, volume expanding vs
  recent 15m average. Fast but noisy — this batch buys presence,
  sized to survive a second dip toward the stop.
- **Batch 2 — confirmation (main size)**, either path qualifies:
  (a) a closed **main-timeframe (1H) rejection candle** in the zone
  — long rejection wick, close in the far third, volume expanding;
  or (b) **15m structure stepping the right way** after the first
  rejection — successively higher lows for a long, successively
  lower highs for a short. If neither appears, batch 2 never
  fills; a stopped batch 1 then costs only the small size. In a
  Dec 2026 BTC 1H sample, 15m-only triggering took 5 trades
  (3 wins), 1H-only took 2 (both wins) but missed most setups —
  the two batches split the difference.
- Grade the rejection with three evidence layers: approach
  (tired/shrinking into the zone vs expanding momentum), candle
  (wick share, close location, body, volume ≥ ~1.2× average,
  RSI mid-zone), follow-through (next 1–3 closes moving away).
  Name the outcome precisely: **rejection** (refused + follow-
  through), **sweep** (wick beyond, close back inside — line/zone
  still holds, often stronger), **acceptance** (closes beyond,
  bodies stack, retest holds — premise over, stand aside).
- Total risk across both batches is fixed before batch 1 fills.
  Stop sits beyond the zone's far edge plus ~0.3 ATR buffer,
  total stop distance preferably ≤ ~1 ATR (see Stage 5).

### Stage 5 — Take profit: first level or 1.5 ATR, whichever nearer

```
take-profit distance = min(distance to first opposing level, 1.5 ATR)
```

- First opposing level for a long: nearest prior swing high, box
  top edge overhead, or descending trend line (mirror for shorts).
  Never skip it to quote a farther target.
- Level nearer than 1.5 ATR → target there, front-run 0.1–0.2 ATR.
- Level farther → target at entry ± 1.5 ATR. Do not reach for
  more; the first 1.5 ATR is the highest-probability segment.
- No opposing level (new territory) → target at ±1.5 ATR.
- Arithmetic gate: if the target pays under ~1R against the planned
  stop, pass on the trade however clean the signal.
- Exit at target. Never extend mid-trade because momentum looks
  strong. Early exit only on structural grounds: opposing
  rejection at/before target, or reversal invalidation.

### Invalidation and state resets

- Warning invalidated: EMA9 crosses back, structure never flipped.
  Back to no signal; warnings fail often, that is their job.
- Confirmation invalidated: close back across EMA52 against the
  turn **plus** structure breaking back. One wick is not enough.
- Zone failure: main-timeframe close beyond the zone's far edge
  (back inside the box / past 61.8%). Plan void, no averaging down.
- No pullback: price runs without returning. Missed is missed;
  chasing extension converts a miss into a loss.

## Output format

```
Timeframe: 1H main / 15m trigger (closed candles only)
Stage: no signal | warning | confirmed | zone watch | triggered
  batch 1/2 | in trade | invalidated
Structure: HH/HL | LH/LL | range; last swing flip <what, when>
Averages: EMA9 <v> / EMA21 <v> / EMA52 <v>; separation <x> ATR;
  EMA52 slope up/flat/down; ADX <v> rising/falling
Trend line: anchors <time,price>→<time,price>, rule wick/body,
  slope <x> ATR/candle, touches <n>, grade, line price now/next
Waiting zone: <bottom>–<top> (<x> ATR wide) defined by
  <base edge / EMA21 / retracement>; distance <points>/<x> ATR
Trigger: 15m rejection evidence <wick %, close third, volume ×>
  → batch 1; 15m structure / 1H close out of zone → batch 2
Plan: entry ref <price>, stop <price> (<x> ATR),
  first opposing level <price> (<x> ATR),
  take profit <price> (level-capped | 1.5 ATR-capped), <x>R
Invalidation: <close + structure condition that voids the plan>
Next check: <candle close or event that changes the stage>
```

## Guardrails

- Closed candles only; intra-candle crosses/wicks are provisional
  and labeled with close time.
- Warning ≠ confirmation ≠ entry ≠ exit. Name the stage every time.
- Confirmation is not an entry: extended price is never chased.
- Lower-timeframe triggers count only inside the pre-defined zone.
- One parameter set, one zone, one target — all fixed before entry,
  none renegotiated mid-trade to fit hope.
- In a range regime, stand down: serial reversal calls in chop are
  how accounts bleed slowly.
- This strategy plans and grades; it does not promise profit.
  Position sizing, leverage, fees, and funding are separate
  decisions that must still leave the 1.5 ATR target profitable
  after costs. Quote probabilities only from measured data.

## Example

BTC 1H, ATR 420. Downtrend structure. Mon 14:00 EMA9 crosses above
EMA52 at 46,840, swings still lower lows → weak warning, watch only.
Tue 02:00 EMA21 crosses above EMA52, EMA52 slope turned up, price
47,610, first higher low 47,120, ADX 23 rising → reversal confirmed,
but price is 1.6 ATR above EMA21: extended, no chase. Impulse leg
46,120 → 47,980; box top 47,050, EMA21 47,090, 50% retracement
47,050 → standard zone 46,990–47,160. Price pulls in Wed 09:15;
15m candle prints 52% lower wick, closes upper third, volume 1.4×
→ batch 1 at ~47,100. Next 15m higher low forms → batch 2. Stop
46,700 (0.95 ATR). First opposing level: swing high 47,980,
2.1 ATR away → target capped at 47,100 + 1.5×420 = 47,730,
about 1.6R. Exit there; invalidation was a 1H close below 46,830.

中文示例：BTC 1小时，ATR=420，原下降结构。周一14:00 EMA9上穿
EMA52（46840），摆动仍更低低点——弱预警，只盯。周二02:00 EMA21
上穿EMA52、EMA52斜率转上、价格47610、打出更高低点47120、ADX 23
上升——转多确认，但现价高出EMA21约1.6倍ATR，已延伸不追。
推动段46120→47980，箱体上沿47050、EMA21 47090、50%回撤47050，
标准回踩区46990–47160。价格回踩进区后切15分钟：拒绝K下影52%、
收上三分之一、放量1.4倍，进第一批约47100；15分钟更高低点确认
进第二批。止损46700（0.95倍ATR）。上方第一指引位前高47980，
距离2.1倍ATR超过上限，止盈定在47100+1.5×420=47730，约1.6R，
到了就走。失效条件原为1小时收盘跌破46830。
