---
name: trendline-drawing
description: Draw, grade, and maintain trend lines on a price chart without fooling yourself — pick real swing anchors, fix one anchoring rule, measure slope in ATR per candle instead of screen angle, count honest touches, and judge breaks by closes plus structure. Use when someone shares a chart or OHLC data and asks where the trend line goes, whether a line is valid, whether it broke, or where it will sit next candle. Never moves a line after the fact to keep a view alive.
---

# Trendline Drawing

A trend line is a claim about the *rate* of a move: price keeps
bouncing off the same diagonal. Two points always make a line, so the
skill is not drawing — it is refusing to draw lines the data does not
support, and grading the ones it does.

## When to use

- "Where does the trend line go on this chart?"
- "Is this line valid, or am I forcing it?"
- "Did price break the trend line, or just poke through?"
- "What price is the line at now / next candle / in 10 candles?"
- Reviewing someone else's chart markings before trusting them.

## Workflow

### 1. Read the structure before touching a line

Name the swing sequence first. Rising swing lows (higher lows) can
carry an uptrend line underneath price; falling swing highs (lower
highs) can carry a downtrend line above price. If the swings do not
form a sequence — chopping sideways, overlapping ranges — say there is
no trend line to draw. A line across a range is decoration.

Work on one stated timeframe. A line drawn on the 1-hour chart is a
1-hour claim; do not silently mix anchors from different timeframes.
On long histories where price multiplied, check whether the chart is
log scale before comparing slopes across eras.

### 2. Pick anchors that are real swings

- A swing low is a candle whose low is below the lows of at least two
  candles on each side; a swing high is the mirror image. Minor dips
  inside a leg are not anchors.
- Choose the two most obvious, well-separated swings of the sequence —
  a visible rally or drop between them, ideally 5+ candles apart.
  Two lows three candles apart define noise, not a rate.
- Prefer the swings that started each leg of the move. If you have to
  squint to find the second anchor, the line is not there yet.

### 3. Fix one anchoring rule and keep it

Decide before drawing: **wick to wick** (the extreme tips — the line
most watchers see) or **body to body** (open/close edges — better when
one news spike or sweep wick would tilt the whole line). Then apply
that rule to every anchor and every touch. Switching rules mid-line to
make a touch fit is the most common way people lie with trend lines.

Audit the result: the line should rest against the anchor wicks or
bodies without slicing through the bodies of candles between and
around the anchors. Occasional wick pokes through are normal; bodies
closing across it mean the anchors or the rule are wrong — redraw
honestly or drop the line.

### 4. Measure slope in ATR per candle, not degrees

Screen angle depends on zoom and aspect ratio, so "45 degrees" means
nothing portable. Compute instead:

```
slope per candle = (anchor2 price − anchor1 price) / candles between anchors
slope in ATR     = slope per candle / ATR(14) of the same timeframe
```

As a working scale: under ~0.05 ATR/candle is a shallow, durable
line; 0.05–0.15 is a normal working trend; above ~0.2 the line is
steep — it will break soon, and its break usually means the move is
*slowing to a normal rate*, not reversing. Report the number so the
line can be compared across charts and timeframes.

### 5. Count touches honestly and grade the line

Extend the line forward. A touch counts when price comes within a
small buffer of the line — about 0.1–0.25 ATR — and reacts (rejects
away), not when it merely passes nearby on its way through. Grade:

- **Candidate** — exactly 2 touches (the anchors). A hypothesis, not
  evidence. Say so.
- **Working** — 3+ touches spread over time, reactions clear, no body
  slicing. This is the first grade worth planning around.
- **Strong** — 4+ touches over a long span, shallow-to-normal slope,
  touches arriving at a steady rhythm.
- **Weak** — forced fit, bunched touches, extreme slope, or anchors
  that are not real swings. Name the flaw instead of upgrading it.

Watch the rhythm: touches arriving faster and faster while the line
steepens is exhaustion behavior, even before any break.

### 6. Price the line, every time

A diagonal line has a different price each candle. Always report:
the line's price at the latest closed candle, its price next candle,
and the distance from current price in points and in ATR. "Price is
near the line" without numbers is not analysis.

### 7. Judge breaks by closes plus structure

- A wick through the line that closes back on the correct side is a
  **test or sweep**, not a break. Do not redraw for it.
- A **break** is a candle closing clearly beyond the line — body
  beyond, not a marginal tick. It means more when swing structure
  breaks with it (a lower low after an uptrend line breaks) and when
  the break candle has range and volume behind it.
- A steep line breaking while a shallower line from the same origin
  holds is **deceleration**. Both breaking is a trend change.
- After a genuine break, the line flips role: broken support is
  watched as resistance on a retest, and vice versa. Judge the retest
  reaction; do not assume it.

### 8. Maintain without chasing

- Redraw at most once for a minor anchor refinement, and say you did.
  If price has closed through your line and you keep re-anchoring to
  newer swings to keep the trend "alive", the trend already told you
  it ended. A fan of three successively shallower lines all breaking
  is a reversal sequence, not three fresh starts.
- A parallel line through the opposite swings makes a **channel**;
  it needs its own touches (2 per side minimum) before it means
  anything. Do not borrow the main line's grade for the channel.

## Output format

```
Timeframe / scale: 1H, linear
Structure: higher lows since <time>; sequence intact / broken
Anchoring rule: wick to wick
Anchors: <time, price> → <time, price> (<n> candles apart)
Slope: <points>/candle = <x> ATR/candle (shallow / normal / steep)
Touches: <n> at <times>; reactions clear / marginal
Grade: candidate / working / strong / weak — <one-line reason>
Line price now: <price> (next candle <price>); distance <points> / <x> ATR
Break rule: 1H close beyond <line price> (+ structure) = broken;
  wick through and close back = test, line holds
Invalidation / next check: <what would change this read, and when>
```

## Guardrails

- Never invent swing prices or times. If only a chart image is given,
  read values approximately and label them approximate; if data is
  missing, ask for OHLC or a clearer chart instead of guessing.
- Never move anchors after a close through the line to preserve a
  conclusion. Report the break, then draw the next honest line.
- A trend line is not a trade by itself: no entry, stop, or target
  without a separate plan (position, confirmation, reward-to-risk).
  This skill grades the line; it does not promise the bounce.
- State the timeframe and anchoring rule in every report — a line
  without them cannot be checked by anyone else.

## Example

Input: 1H candles, ATR(14) = 420. Swing lows at 46,120 (Mon 08:00)
and 46,540 (Tue 02:00), 18 candles apart; price later dipped to
within 60 points of the extension twice and bounced.

Output (abridged): Structure: higher lows, intact. Wick to wick.
Slope = 420 / 18 ≈ 23 points/candle ≈ 0.06 ATR/candle — shallow,
durable. Touches: 4 (2 anchors + 2 reactions inside 0.15 ATR).
Grade: strong. Line price now 47,050, next candle 47,073; price
47,310 is 260 points / 0.6 ATR above it. Break rule: 1H close below
the line plus a lower low; a wick below that closes back above is a
sweep, line holds.

中文示例：1 小时图，ATR=420。摆动低点 46120（周一08:00）与
46540（周二02:00），相隔18根；之后价格两次跌到延长线 60 点以内
被弹起。结论：更高低点结构完好，影线对影线；斜率约23点/根
≈0.06倍ATR/根，属浅而耐久；触点4个，评级强；当前线价47050，
下一根47073，现价在其上方260点（0.6倍ATR）。跌破判定看1小时
收盘站到线下并创更低低点；影线刺穿又收回只是扫损测试，线仍有效。
