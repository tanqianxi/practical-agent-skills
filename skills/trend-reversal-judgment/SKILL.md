---
name: trend-reversal-judgment
description: Judge whether a trend is actually reversing — turning up or turning down — in three stages instead of trusting one moving-average cross. EMA9 crossing EMA52 is the warning, EMA21 crossing EMA52 with the slow line sloping the same way is the confirmation, and the pullback or bounce back to EMA21 is where an entry is judged. Structure sets direction, EMA alignment confirms, slope and ADX grade strength. Use when someone asks "has it turned?", "is this a reversal or a bounce?", or wants a disciplined warning-to-confirmation read on a chart. Never calls a reversal confirmed on the warning cross alone.
---

# Trend Reversal Judgment

Reversals are a process, not a candle. Fast signals are early and
often wrong; slow signals are reliable and late. This skill separates
the two jobs: a **warning** stage that says "start watching", a
**confirmation** stage that says "the trend has turned", and a
**pullback** stage that decides where acting on the turn makes sense.
Companion skills: trendline-drawing for the lines and zones,
level-rejection-judgment for the pullback entry.

Evidence note: on BTC perpetual 1H data over 180 days (4,298 closed
candles), EMA9×EMA52 warned 104 times, 87% later confirmed, median
4 hours before confirmation, but 31% whipsawed within 12 hours.
EMA21×EMA52 confirmed 72 times with an 18% whipsaw rate; requiring
the slow line's slope to agree cut whipsaws to 12%. Numbers will
differ by market and timeframe — re-measure before quoting them
elsewhere, and never present any cross as certainty.

## When to use

- "Has it turned up / turned down yet?"
- "Is this a reversal or just a bounce inside the old trend?"
- "The fast average crossed — do I act now or wait?"
- Building a watchlist state machine: no signal → warning →
  confirmed → pullback watch → invalidated.

## Workflow

### 1. Read structure first — it sets the direction claim

Name the swing sequence: higher highs and higher lows is an uptrend,
lower highs and lower lows a downtrend, overlapping swings a range.
A reversal claim must eventually flip this sequence (first higher low
after a downtrend, first lower high after an uptrend). If structure
and averages disagree, say so and grade down — averages lagging a
structure break is normal; averages crossing inside an intact range
is usually noise.

### 2. Warning: EMA9 crosses EMA52

The fast average crossing the slow one is the earliest systematic
sign the rate of the move changed. On the warning candle close:

- Report **reversal warning**, direction, and the price/EMA values.
- Check structure: if the swing sequence is still intact against the
  warning, downgrade to "weak warning".
- Check separation: if EMA9, EMA21, and EMA52 are tangled within
  ~0.2 ATR of each other, the market is ranging and crosses are
  coin flips. Say "range — crosses not meaningful" instead.
- Do not act on the warning alone. Its job is to start the clock
  and define what confirmation would look like.

### 3. Confirmation: EMA21 crosses EMA52, slope agrees

The medium average crossing the slow one is the confirmation event.
Require both:

- EMA21 closes across EMA52 in the reversal direction.
- EMA52's slope over the last ~6 candles points the same way. A
  cross against a still-opposing slow slope is the old trend
  absorbing a bounce, not a turn.

Supporting (not required) evidence: price closing beyond EMA52,
a 12-candle closing extreme in the new direction, the first flipped
swing (higher low / lower high). Report **reversal confirmed** with
the confirming candle's time and values, and state plainly that
confirmation is late by design — price has usually already moved
away from the averages.

Parameter note: EMA20×EMA50 and EMA21×EMA52 behave almost
identically (in the sample above, 21/52 whipsawed slightly less and
lagged ~1 hour on average). Pick one pair, state it, and keep it;
switching pairs to make a signal appear is self-deception.

### 4. Grade strength with slope, separation, and ADX

- **Separation**: (EMA21 − EMA52) in ATR units. Near zero = newborn
  or fake turn; widening = trend establishing; very wide (price
  > ~2 ATR from EMA21) = mature/extended, chasing is dangerous.
- **ADX(14)**: below ~20 the market is ranging — downgrade any
  cross. ADX rising through 20–25 with the cross is the strongest
  combination. ADX above ~25 means a strong trend already exists;
  useful for sizing confidence, too late as a trigger.
- **Volume**: expansion on the confirmation leg supports the turn;
  a cross printed on shrinking volume deserves a lower grade.
- MACD is EMA arithmetic in another costume — do not count it as
  independent confirmation. RSI crossing 50 can describe the regime;
  it does not confirm a reversal by itself.

### 5. Wait for the pullback — confirmation is not an entry

After confirmation, price typically sits extended from EMA21. The
tradable moment is the first pullback to the EMA21 zone (turning up)
or bounce to it (turning down), judged with level-rejection-judgment:
tired approach, rejection candle (wick share, close location,
volume), follow-through. Report the waiting zone in numbers —
EMA21 price now, zone width in ATR, distance from current price —
and update it each candle, because the zone moves.

If price never pulls back and runs, the turn was real and the entry
was missed. Say that; do not chase extension and call it the plan.

### 6. Invalidation — write it before you need it

- Warning invalidated: EMA9 crosses back and structure never flipped.
  Return to "no signal" without embarrassment; warnings fail ~1 time
  in 3 in the sample.
- Confirmation invalidated: a close back across EMA52 against the
  turn **plus** structure breaking back (lower low after a confirmed
  turn up). One wick through is not invalidation.
- After invalidation, the state machine resets. A later cross is a
  new signal with its own warning stage, not a continuation.

## Output format

```
Timeframe: 1H (closed candles only)
Structure: higher highs/lows | lower highs/lows | range;
  last swing flip: <what, when>
Averages: EMA9 <v> / EMA21 <v> / EMA52 <v>; separation <x> ATR;
  EMA52 slope (6 candles): up / flat / down
Stage: no signal | reversal warning (EMA9×EMA52 at <time>) |
  reversal confirmed (EMA21×EMA52 at <time>, slope agrees) |
  confirmed, pullback watch | invalidated
Strength: ADX <v> rising/falling; volume <expanding/fading>;
  grade: weak / normal / strong — <one-line reason>
Waiting zone: EMA21 <price>, zone ±<x> ATR, distance <points>/<x> ATR
  (only after confirmation)
Invalidation: close beyond <price/line> + structure break voids the turn
Next check: <candle close or event that changes the stage>
```

## Guardrails

- Closed candles only; an intra-candle cross is provisional and must
  be labeled with the candle's close time.
- Warning ≠ confirmation ≠ entry. Report the stage by name every
  time; never upgrade a stage because the move "looks strong".
- One parameter set, stated in the report. No pair-shopping.
- In a range (ADX < ~20, averages tangled), crosses are noise —
  report the range instead of serial reversal calls.
- A confirmed reversal still needs a separate entry plan (location,
  stop, target, reward-to-risk) before any trade; this skill judges
  the turn, it does not promise profit.
- Quote false-signal rates only from data you actually measured for
  that market/timeframe.

## Example

BTC 1H, ATR 420. Downtrend structure (lower highs/lows). Mon 14:00
close: EMA9 crosses above EMA52 at 46,840; swings still lower lows —
**weak reversal warning**, start watching, no action. Tue 02:00
close: EMA21 crosses above EMA52, EMA52 slope over 6 candles turned
up, price 47,610 closes beyond EMA52, first higher low printed at
47,120 — **reversal confirmed**, ADX 23 and rising, separation
0.3 ATR and widening, grade normal. Price is 1.6 ATR above EMA21
(47,050): extended, do not chase. Waiting zone 46,990–47,110 for
the first pullback; judge the rejection candle there before any
entry. Invalidation: 1H close below EMA52 plus a lower low under
47,120.

中文示例：BTC 1小时，ATR=420，原为下降结构。周一14:00收盘EMA9
上穿EMA52（46840），但摆动仍是更低低点——弱预警，只盯不做。
周二02:00收盘EMA21上穿EMA52，EMA52近6根斜率转上，价格47610
收在EMA52上方，并打出第一个更高低点47120——转多确认，ADX 23
上升中，均线间距0.3倍ATR且在拉开，强度正常。现价高出EMA21
（47050）约1.6倍ATR，已延伸不追；等待区46990–47110，等第一次
回踩到区内看拒绝K再谈进场。失效：1小时收盘跌回EMA52下方且
跌破47120创更低低点。
