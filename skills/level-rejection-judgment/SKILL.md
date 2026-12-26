---
name: level-rejection-judgment
description: Judge whether price truly rejected a level or trend line — a bounce into resistance getting refused, a pullback into support getting refused, or a retest of a broken line — versus merely touching it, sweeping through it, or accepting beyond it. Grade the approach, the candle evidence, and the follow-through before calling a rejection confirmed. Use when someone asks "was that a real rejection?", "did the retest hold?", or wants an entry trigger at a line without chasing the first wick. Never calls a rejection from one unfinished candle.
---

# Level Rejection Judgment

Price reaching a line proves nothing. What matters is what price does
*at* the line: refused and turned away (rejection), accepted and
settled beyond it (acceptance), or just poked through and came back
(sweep). This skill grades that moment — a bounce up into resistance
or a broken trend line being refused, a pullback down into support
being refused — so the call is made on evidence, not on hope.

Companion to trendline-drawing: that skill decides where the line is
and whether it is valid; this one decides what happened when price
met it.

## When to use

- "That bounce into the broken trend line — real rejection or not?"
- "Pullback touched support and bounced. Can I trust it?"
- "Wick through the line, closed back inside. Sweep or break?"
- Grading an entry trigger at a level before acting on it.

## Workflow

### 1. Fix the line and the zone before price arrives

State the level or line price for the current candle (a diagonal line
moves — price it), the timeframe, and a touch zone around it, about
0.1–0.25 ATR wide. Decide in advance what would count as rejection,
acceptance, and invalidation. Criteria invented after the candle
closes are rationalization, not judgment.

### 2. Grade the approach

How price arrives predicts how it behaves at the line:

- **Slow, tired approach** — shrinking candle bodies, overlapping
  candles, volume fading into the line: the attacking side is running
  out of fuel. Rejection is plausible.
- **Fast, expanding approach** — bodies growing, closes at the
  extremes, volume rising into the line: momentum is arriving, not
  leaving. Expect a test through the line or acceptance; a single
  wick against it is weak evidence.
- **First arrival vs repeated hammering** — each successive touch in
  a short span consumes the resting orders at the level. The third
  quick touch is more likely to go through than the first.

### 3. Read the candle evidence at the zone

Judge only closed candles. For a bounce refused at resistance (mirror
everything for a pullback refused at support):

- **Wick share**: upper wick at least ~40% of the candle's range says
  buyers pushed in and were pushed back. Under ~25% is a shrug.
- **Close location**: closing in the lower third of the candle's range
  confirms the refusal; closing mid-range is undecided; closing in
  the upper third near the line is pressure, not rejection.
- **Body**: a small body after a long approach, or a bearish engulfing
  of the prior candle, strengthens the read. A large body closing
  through the line is acceptance until proven otherwise.
- **Volume**: rejection on volume at or above ~1.2× the recent
  average (e.g. 24-candle mean on the same timeframe) means real
  opposing orders showed up. A quiet wick on 0.6× volume is often
  just an empty book, easily revisited.
- **Momentum context**: RSI in a mid zone (roughly 35–60 for a short
  rejection, 40–65 for a long) leaves room to move; extreme RSI
  against you (oversold into resistance rejection) warns the bounce
  may have more fuel.

No single item decides. Require wick + close location together;
volume and body upgrade or downgrade.

### 4. Demand follow-through

A rejection candle is a claim; the next 1–3 closed candles are the
proof:

- **Confirmed**: follow-through candles move away from the line,
  close progressively further, and do not close back into the zone.
  A break of the rejection candle's extreme in the rejection
  direction seals it.
- **Unconfirmed**: price drifts sideways along the line. The level
  is being negotiated, not defended. Wait.
- **Failed**: a candle closes back through the zone, or bodies start
  stacking on the far side. The rejection is void — reclassify as
  acceptance or sweep-and-go, and say so plainly.

### 5. Separate the three outcomes by name

- **Rejection** — approached, refused at the zone, closed away,
  followed through. The line held from its original side, or a broken
  line held on retest from the new side.
- **Sweep** — wick pushed beyond the line (often 0.1–0.5 ATR), then
  closed back inside and moved away. Stops beyond the line were
  harvested; the line itself still holds. A sweep *plus* rejection
  evidence is often stronger than a plain touch — but only after the
  close back inside, never while the wick is still printing.
- **Acceptance** — closes beyond the line, bodies build there, time
  passes there, and a retest from the far side holds. The line has
  flipped role. Fighting acceptance because "the line should hold"
  is how accounts bleed.

### 6. Grade it and state the trigger

- **Confirmed rejection** — approach tired or neutral, wick ≥ ~40%,
  close in the far third, volume ≥ ~1.2×, follow-through away.
- **Strong candidate** — everything but one item (usually volume
  0.8–1.2× or follow-through still pending). Name the missing item
  and what would upgrade it.
- **Weak / no rejection** — small wick, mid-range close, quiet
  volume, or fast approach. Price merely visited the line.
- **Acceptance** — as defined above; the rejection idea is over.

Always finish with numbers: line price now, rejection candle extreme
(the invalidation reference), distance price has moved away in ATR,
and what close would void the read.

## Output format

```
Line / level: <price this candle> (<timeframe>), zone ±<x> ATR
Situation: bounce into resistance / pullback into support /
  retest of broken line from above / from below
Approach: tired / neutral / expanding; touch number <n>
Candle evidence: wick <x>% of range, close in <lower/mid/upper> third,
  body <small/engulfing/large>, volume <x>× average, RSI <value>
Follow-through: confirmed / pending / failed (<what printed>)
Verdict: confirmed rejection / strong candidate (missing: <item>) /
  weak, no rejection / sweep, line holds / acceptance, line flipped
Invalidation: close beyond <price> voids this read
Next check: <candle close or price that decides the upgrade/downgrade>
```

## Guardrails

- Closed candles only. An unfinished wick is a rumor; label any
  intra-candle read as provisional with the candle's close time.
- Never grade a rejection at a line whose own validity is unproven
  (two-touch candidate, forced fit) as if the line were strong —
  carry the line's grade into the verdict.
- Do not move the zone after price arrives to make a touch count.
- A confirmed rejection is a location signal, not a complete trade:
  entry, stop, target, and reward-to-risk still need their own plan,
  and a rejection far from the next opposing level may have no room
  to pay.
- If data (volume, exact OHLC) is unavailable, say which evidence is
  missing and cap the grade at strong candidate.

## Example

Situation: 1H downtrend line broke upward yesterday; price now
retests it from above. Line price this candle 47,050, ATR 420, zone
±60. Approach: three shrinking bodies drifting down into the line,
volume fading — tired. Candle: low 46,990 (60 into the zone), close
47,310 in the upper third, lower wick 52% of range, volume 1.3× the
24-candle mean, RSI 48. Next candle closes 47,520, away from the
line.

Verdict: confirmed pullback rejection — the broken line held as
support on retest. Invalidation: 1H close below 46,990. Distance
moved away: ~1.1 ATR. A wick below 47,050 alone would not void it;
a close below the rejection low would.

中文示例：1小时下降趋势线昨日向上突破，价格现在从上方回踩。
本根线价47050，ATR=420，触区±60。接近过程：三根实体逐根缩小、
量能萎缩地飘向线，属于疲惫接近。回踩K低点46990（探入触区60点），
收47310在上三分之一，下影占全幅52%，量为24根均量1.3倍，RSI 48；
下一根收47520，离开线。判定：确认回踩拒绝——破线回测支撑成立。
失效：1小时收盘跌破46990。影线再刺破47050不算失效，收盘破拒绝
低点才算。
