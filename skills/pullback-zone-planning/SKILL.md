---
name: pullback-zone-planning
description: Define where a confirmed trend reversal should pull back to (or bounce back to) before acting — the waiting zone where the breakout base edge, EMA21, and the 38.2–61.8% retracement of the impulse leg overlap — then trigger in two batches on the lower timeframe inside that zone instead of waiting for the slow timeframe's rejection candle. Use after a reversal is confirmed and price is extended, when someone asks "where do I wait for the pullback?" or "how deep is too deep?". Never widens the zone after price arrives to make a touch count.
---

# Pullback Zone Planning

A confirmed reversal is usually already extended: in a 180-day BTC
perpetual 1H sample, price sat a median 1.33 ATR from EMA21 at the
confirmation candle, and 29% of the time ran another 2 ATR before
ever touching EMA21 again. Chasing that is how good direction calls
become bad entries. This skill defines the **waiting zone** in
advance — where the pullback (turning up) or bounce (turning down)
should be met — and stages the trigger inside it.

Pipeline: trend-reversal-judgment says the trend turned;
trendline-drawing prices the lines; this skill sets the zone;
level-rejection-judgment grades the candle when price arrives.

## When to use

- Reversal confirmed, price extended: "Where do I wait?"
- "How deep can this pullback go before the turn is probably fake?"
- Planning staged entries: first batch on the fast timeframe inside
  the zone, second batch on structure confirmation.
- Auditing a waiting zone someone else drew.

## Workflow

### 1. Anchor the zone on three references, not one

For a turn up (mirror everything for a turn down):

1. **The breakout base edge** — the top of the consolidation box
   price broke out of, or the last swing high before the break.
   This is the densest order area: trapped shorts covering, sidelined
   buyers waiting. A pullback here is a breakout retest, the
   highest-quality version of the trade.
2. **EMA21** — the dynamic mean the new trend should defend. It
   moves every candle, so the zone must be redrawn as it moves;
   a static price level waited on all day goes stale.
3. **Retracement band of the impulse leg** — from the reversal's
   starting swing to the post-confirmation extreme, the 38.2–61.8%
   retracement band. Shallower than 38.2% and rejecting means a
   strong trend; deeper than 61.8% with no rejection means the
   "reversal" is probably failing.

### 2. Build the zone from the overlap

- Where the three references overlap is the **standard zone** —
  the main waiting area. Keep its width between ~0.5 and 1 ATR;
  wider than that is not a zone, it is a hope.
- If they do not overlap, split into two tiers and label them:
  - **Shallow tier** — EMA9 / 38.2% retracement area. Only in a
    visibly strong trend (ADX rising, separation widening). First
    batch only.
  - **Standard tier** — EMA21 + base edge + ~50% retracement
    confluence. Main size lives here.
- Report the zone in numbers every update: top, bottom, width in
  ATR, which references define each edge, distance from current
  price in points and ATR. Redraw when EMA21 moves materially;
  never widen the zone after price arrives to manufacture a touch.

### 3. Switch to the lower timeframe only inside the zone

Waiting for the 1H rejection candle means entering after price has
already left. Instead, when price enters the zone, drop to 15m
(or roughly one quarter of the main timeframe) and stage the entry:

- **First batch — 15m rejection**: a closed 15m candle inside the
  zone with a rejection wick ≥ ~40% of its range, closing in the
  far third away from the zone's far edge, volume expanding versus
  recent 15m average. Fast but noisy — that is why it only earns
  the first batch.
- **Second batch — structure confirmation**: 15m prints a higher
  low (turn up) or lower high (turn down) after the rejection, or
  the 1H candle closes back out of the zone on the trend side.
  Structure, not another wick, earns the second batch.
- Outside the zone, lower-timeframe signals are ignored entirely.
  The zone is the filter that makes the fast timeframe usable;
  without it, 15m noise will talk you into trades all day.

### 4. Define "too deep" before price gets there

- **Zone failure**: a main-timeframe close beyond the zone's far
  edge — for a turn up, closing back inside/below the breakout box
  top and past the 61.8% retracement. The pullback plan is void;
  do not average down into a failing reversal.
- **Time failure**: price slices through the zone on expanding
  bodies and volume without any 15m rejection — that is acceptance
  through the zone, not a pullback. Stand aside and re-judge the
  reversal itself.
- **No-pullback case**: price runs without returning. The turn was
  real, the entry was missed. Record it and wait for the next
  structure; chasing extension converts a missed trade into a
  losing one.

### 5. Keep the plan arithmetic attached to the zone

Every zone report carries: entry reference (zone mid or rejection
candle close), invalidation price (beyond the far edge plus a
buffer of ~0.3 ATR), first opposing level as target reference, and
the resulting reward-to-risk. A beautiful zone with under ~1.5R to
the first target is a pass, however clean the rejection looks.

## Output format

```
Reversal state: confirmed turn up/down at <time> (from reversal skill)
Impulse leg: <start swing price> → <extreme price>; ATR <v>
References: base edge <price>; EMA21 <price> (moving);
  38.2% <price> / 50% <price> / 61.8% <price>
Waiting zone: <bottom>–<top> (width <x> ATR)
  defined by: <which references overlap>
  shallow tier (if split): <bottom>–<top>, first batch only
Distance: price <v> is <points> / <x> ATR from the zone
Trigger plan: inside zone → 15m rejection candle = batch 1;
  15m higher low / lower high or 1H close out of zone = batch 2
Invalidation: 1H close beyond <price> voids the pullback plan
Arithmetic: entry ref <price>, stop ref <price>, target ref <price>,
  reward-to-risk <x>R
Next update: redraw zone at next 1H close or when EMA21 moves >0.25 ATR
```

## Guardrails

- Zone first, trigger second. No zone, no lower-timeframe watching.
- Never widen or drag the zone to meet price. If price rejects
  above the zone, that was a shallow-tier event or a miss — label
  it honestly instead of redrawing history.
- First batch is sized for noise: the 15m rejection fails often.
  Total risk across both batches is decided before batch 1 fills.
- A pullback into the zone during a range regime (ADX < ~20,
  averages tangled) is not a trend pullback; the reversal premise
  itself is weak — say so and stand down.
- This skill plans location and staging; final entry still needs
  the rejection grade and a full risk plan. It does not promise
  the zone will hold.

## Example

Turn up confirmed Tue 02:00 at 47,610; ATR 420. Impulse leg from
swing low 46,120 to extreme 47,980. References: breakout box top
47,050; EMA21 now 47,090 and rising; retracements 38.2% = 47,270,
50% = 47,050, 61.8% = 46,830. Overlap of box top, EMA21, and 50%
gives the standard zone **46,990–47,160** (0.4 ATR wide, widened to
the 61.8% side only as invalidation reference). Price 47,610 is
450 points / ~1.1 ATR above the zone. Plan: if price pulls into
the zone, watch 15m for a rejection candle (lower wick ≥40%, close
in upper third, expanding volume) for batch 1; 15m higher low or
1H close above 47,160 for batch 2. Invalidation: 1H close below
46,830. Arithmetic: entry ref 47,100, stop ref 46,700, target ref
47,980, about 2.2R.

中文示例：周二02:00转多确认于47610，ATR=420。推动段自摆动低点
46120至极值47980。参照：突破箱体上沿47050；EMA21现47090且上行；
回撤38.2%=47270、50%=47050、61.8%=46830。箱体上沿、EMA21与50%
回撤三者重合，标准等待区定为**46990–47160**。现价47610在区上方
450点、约1.1倍ATR。计划：价格回踩进区后切15分钟，出现拒绝K
（下影≥40%、收上三分之一、放量）进第一批；15分钟打出更高低点
或1小时收回47160上方进第二批。失效：1小时收盘跌破46830。
账目：入场参照47100、止损参照46700、目标参照47980，约2.2R。
