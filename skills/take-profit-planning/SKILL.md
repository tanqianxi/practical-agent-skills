---
name: take-profit-planning
description: Set one take-profit target before entry, capped at 1.5 ATR — the nearer of the first opposing structure level (nearest swing high/low, consolidation box edge, or opposing trend line) and 1.5 ATR from entry. If the first level is closer than 1.5 ATR, take profit there; if it is farther, take profit at 1.5 ATR and do not reach for more. Use when someone asks "where do I take profit?" after a trend, pullback zone, and rejection entry are already planned. Never moves the target farther after entry because the move looks strong.
---

# Take-Profit Planning

Entry decides what you can lose; the target decides what you
actually keep. This skill sets **one** take-profit price before
entry, using a deliberately modest rule: take the first opposing
structure level, but never ask for more than 1.5 ATR.

```
take-profit distance = min(distance to first opposing level, 1.5 ATR)
```

Evidence note: in a 180-day BTC perpetual 1H sample, after
EMA21×EMA52 reversal confirmations price travelled at least
1.5 ATR in the trend direction 74% of the time, 3 ATR only 51%,
4 ATR only 36%. The first 1.5 ATR is the highest-probability part
of the move; reaching beyond it trades a likely gain for a coin
flip plus a round trip. Re-measure on your own market/timeframe
before quoting these rates.

Pipeline: trend-reversal-judgment (turn confirmed) →
trendline-drawing (lines priced) → pullback-zone-planning (where
to wait) → level-rejection-judgment (entry trigger) → this skill
(where to get out).

## When to use

- "Where do I take profit on this long/short?"
- Checking whether a planned entry has enough room to be worth it.
- Auditing a target someone set by feel after entering.

## Workflow

### 1. Find the first opposing level — never skip it

For a long, look above price for the nearest of:

- the nearest prior swing high,
- the top edge of the consolidation box overhead,
- a descending trend line price is rising into.

For a short, mirror it below: nearest swing low, box bottom edge,
ascending trend line. This first level is where trapped and
opposing orders are densest and where price most often stalls
first. The target may sit at this level or nearer — never beyond
it. Skipping the first level to quote a farther, prettier
reward-to-risk is the classic way targets become fiction.

### 2. Apply the 1.5 ATR cap

Measure ATR(14) on the entry timeframe and compute:

- **First level nearer than 1.5 ATR** → target is that level,
  front-run by 0.1–0.2 ATR (place the exit slightly before the
  level; exact touches often fall a few ticks short).
- **First level farther than 1.5 ATR** → target is entry ± 1.5 ATR.
  The extra room beyond is not yours to claim; banking the
  high-probability segment beats riding into the first real
  obstacle tired.
- **No opposing level** (new high/low territory) → target is
  entry ± 1.5 ATR. A measured move or extension may be noted for
  context, but the exit stays at the cap.

### 3. Check the arithmetic before entry, not after

Report entry, stop, target, and reward-to-risk together. Because
the target is capped at 1.5 ATR, the stop must be planned
accordingly: a stop wider than ~1 ATR makes the reward smaller
than the risk even when the target is reached. If the first level
is so close that the trade pays under ~1R, the entry location is
too near the obstacle — pass on the trade however clean the
rejection candle looked.

### 4. Exit as planned

- Target reached → exit. Do not move the target farther because
  momentum "looks strong"; that decision was made calmly before
  entry and is not renegotiated mid-trade.
- The only early-exit reasons are structural: an opposing
  rejection at or before the target on the entry timeframe, or
  the reversal premise invalidating. Fear and greed are not
  signals.
- If price stalls just short of the target and prints an opposing
  rejection, taking profit there is following the plan's spirit —
  the level defended itself early. Record it as such.

### 5. Record the outcome against the rule

Log entry, stop, target, which branch of the rule set the target
(level-capped or ATR-capped), and whether price reached it.
Reviewing fifty such records tells you whether 1.5 ATR is the
right cap for your market; adjusting the cap is a between-trades
decision backed by that log, never a mid-trade impulse.

## Output format

```
Direction / entry: long/short at <price> (<timeframe>), ATR <v>
First opposing level: <price> (<swing high/low | box edge | trend line>),
  distance <points> / <x> ATR
Target rule: level nearer than 1.5 ATR → target at level front-run
  | level farther → target capped at 1.5 ATR
Take profit: <price>
Stop: <price> (<x> ATR); reward-to-risk <x>R
Verdict: trade pays enough / pass — first level too close (<1R)
Early-exit triggers: opposing rejection at/before target,
  reversal invalidation; otherwise exit at target, no extension
```

## Guardrails

- One target, set before entry, never extended mid-trade.
- Never skip the first opposing level when quoting reward-to-risk.
- Front-run the level by 0.1–0.2 ATR; do not demand the exact tick.
- If the arithmetic pays under ~1R, pass — a good signal in a bad
  location is still a bad trade.
- Quote reach probabilities only from data measured on that
  market and timeframe; the 1.5 ATR cap is a discipline rule,
  not a promise price gets there.
- Fees, funding, and slippage come out of the 1.5 ATR; on
  high-cost venues, check the target still pays after costs.

## Example

Long planned at 47,100 after a pullback rejection; 1H ATR 420,
stop 46,700 (0.95 ATR). First opposing level: prior swing high
47,980, which is 880 points / 2.1 ATR away — farther than the cap.
Target = 47,100 + 1.5 × 420 = **47,730**, reward-to-risk about
1.6R. Price may well reach 47,980, but the plan banks the
high-probability segment and stops asking. Contrast: if the swing
high were 47,560 (1.1 ATR away), the target would be that level
front-run: about 47,500, and the trade would pay only ~1R —
borderline, size down or pass.

中文示例：回踩拒绝后计划做多47100，1小时ATR=420，止损46700
（0.95倍ATR）。上方第一指引位是前高47980，距离880点、2.1倍ATR，
超过上限，止盈就定在47100+1.5×420=**47730**，赔率约1.6R。
价格也许能到47980，但计划只拿概率最高的那一段。反过来，如果
前高在47560（1.1倍ATR），止盈就放在该指引位前方约47500，
这单只赔约1R，属于勉强，要么减仓要么放弃。
