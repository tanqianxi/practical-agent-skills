---
name: stage-structure-strategy
description: "Stage and Structure Strategy（阶段和结构策略）: structure-only trading framework — judge market stage from swing structure, momentum, then position; when the short structure breaks trade long, when the long structure breaks trade short; enter in three batches, exit by signals instead of fixed multiples, no rejection-candle filter. Use when analysing a chart for trend stage, planning entries around a structural turn, sizing staged positions, or deciding when to take profit."
---

# Stage and Structure Strategy（阶段和结构策略）

Core idea: **stage and structure come before indicators.** A structural
signal appears first, so express the judgement with a small first batch
instead of waiting for a lagging indicator cross. Indicators only verify
afterwards and justify adding size; they are not the entry/exit switch.
The edge comes from position sizing and reward-to-risk, not from win rate.

中文核心：阶段和结构先于指标。结构信号先出现就小仓表达判断，
不等均线交叉等滞后指标确认；指标只作事后验证和加仓依据。
靠仓位管理和盈亏比赚钱，不靠胜率。

## When to use

- Judging whether a market is rising, falling, ranging at highs, or
  ranging at lows, and whether the move is early, mature, or decaying.
- Planning entries around a possible structural turn (lower highs with
  fading momentum at highs; higher lows with strengthening momentum at
  lows) without waiting for a moving-average cross.
- Staging position size across two chances instead of one all-in entry.
- Deciding take-profit by market signals rather than a fixed multiple.
- Writing an hourly (or per-candle) market report and a per-trade review.

Not for: guaranteeing returns, copying someone else's account sizing, or
placing orders on the user's behalf. This is an analysis and planning
framework; execution stays with the account owner.

## Workflow

### 1. Judge the stage first (most important)

Judge the higher timeframe (e.g. 4H) and the trading timeframe (e.g. 1H)
separately, then talk about entries. Four stages: **rising, falling,
ranging at highs, ranging at lows**; inside a trend, grade **early /
mature / decaying**.

Use only three inputs, in this order — never reverse it:

1. **Structure: the swing high/low sequence.** Higher highs + higher
   lows = rising. Lower highs + lower lows = falling. Lower highs +
   higher lows + narrowing range = converging range. Structure is the
   first signal.
2. **Momentum: volume-price agreement.** Volume expanding in the trend
   direction and shrinking against it means the trend is real; the
   reverse warns of a turn. Volume ratio = this candle's volume / mean
   of the previous 20; >= 1.2 is expansion, <= 0.8 is contraction.
   A volume push that cannot hold the high (long upper wick) is buying
   exhaustion; a volume smash that cannot make a new low is selling
   exhaustion.
3. **Position: distance to support/resistance.** Never chase longs into
   resistance at highs or shorts into support at lows. Position decides
   the reward-to-risk; if the arithmetic fails, even a good signal is
   not a trade.

Decay recognition (turn precursors):

- At highs: long upper wicks on pushes, second push makes a lower high,
  up-candles shrink in volume while down-candles expand, EMA spread
  narrows.
- At lows: long lower wicks on smashes, second probe makes a higher
  low, down-candles shrink while up-candles expand, EMA spread narrows.

Why structure first: in one recorded BTC 1H example, highs stepped down
with push exhaustion a full 14 hours before the EMA21/52 death cross,
by which time price had already fallen over 2,000 points; the mirror
case at lows turned structurally about 13 hours before the golden cross.
Waiting for the cross means paying for confirmation with most of the move.

### 2. Entries: two chances, three batches

Split one wave into three batches with a hard total cap (example sizing:
batch A 2%, batch B 2%, batch C 1% of margin, 5% total cap — adapt the
numbers to your own account and risk rules; the proportions and the cap
are the point, not the exact figures). Preset stop and take-profit logic
on every batch.

- **Batch A — structural turn, first expression.** Decay signal is
  established (lower high + fading momentum to short; higher low +
  strengthening momentum to long). Enter at the resistance/support zone
  as soon as the structure turn is established. Do not wait for the
  cross, and do not wait for a rejection candle — wick shape is not a
  trigger in this strategy.
- **Batch B — bounce/pullback into the zone, add.** In a downtrend,
  price bounces into the resistance overlap zone while the short
  structure (lower highs, lower lows) is still intact; in an uptrend,
  price pulls back to the support overlap zone while the long structure
  holds. Add the second batch at the zone — no rejection candle needed.
- **Batch C — confirmed, add last.** After EMA21 crosses EMA52 confirms
  the trend, price pulls back to the EMA band and holds (long) or
  bounces to the band while the short structure holds (short). Add the
  final batch.

If a batch's chance never comes, do not force the full size. In a strong
trend the post-confirmation pullback may be shallow or absent, which is
exactly why batch A must express the view first — never make the
confirmed entry the only plan. If batches B and C land in the same zone,
trade one batch there, not both stacked.

Entry guardrails:

- Reward-to-risk >= 1.5R or no entry. The multiple only tests whether
  the entry is worth it; it is not the take-profit rule.
- Stop beyond the structure invalidation point with a buffer, roughly
  0.7–1.5 ATR. Never tighten the stop just to manufacture 1.5R.
  Single-trade actual loss at the stop <= about 1.5% of account; if the
  stop distance breaks that, cut the batch size, not the stop.
- Position must be an overlap zone (EMA band, prior high/low flip,
  retracement area confirming each other). Touching a moving average
  alone is not a zone.
- Structure only, no rejection-candle filter: entry triggers are the
  swing sequence turning (higher lows + higher highs to long; lower
  highs + lower lows to short), momentum agreement, and position in
  the overlap zone with reward-to-risk >= 1.5R. Wick length and close
  location of a single candle neither trigger nor veto an entry. If
  price misses the planned zone but the structure turn is established,
  judge it on its merits and recompute reward-to-risk from the actual
  entry — do not wait for a dead price.
- Flip rule: when the short structure breaks (lows and highs both step
  up), trade long; when the long structure breaks (lows and highs both
  step down), trade short. The break of the opposing structure is the
  signal — a plan built on the old structure is cancelled even if its
  price zone is reached afterwards, because structure outranks position.
- One location, one attempt. Once tested, it is used up.
- A pre-placed limit may float toward price by a small fixed amount
  (e.g. 50 points on BTC 1H) only if reward-to-risk stays >= 1.5R.
- Never chase the first breakout candle. For converging-triangle
  breaks, wait for stability (close holds, pullback holds, or bounce
  refused) to avoid two-sided wicks.
- The higher timeframe is background only; do not wait for it to flip.
  Size belongs to the trading timeframe.

### 3. Take profit: three signals, whichever arrives first

Structural entries have room to run; do not truncate profit at a fixed
1.5R/2R multiple.

1. At about **1R**, take half off and bank it; move the remaining stop
   into profit and trail it with structure.
2. Exit the remainder on whichever signal arrives first:
   - price reaches obvious support/resistance (prior low/high, double
     low/high, EMA band);
   - volume-climax exhaustion (after a confirmed turn with no bounce,
     wait for the volume smash to exhaust and fail to make a new low,
     then exit; mirror for climax pushes at highs);
   - trend reversal confirmed (shorts wait for structure turning up —
     higher low + high breakout + momentum strengthening; longs mirror).
3. If structure invalidates or clearly reverses, exit early; do not wait
   for every signal to align.

### 4. Execution and review

- When rules are met, act and report the full detail: entry, stop,
  take-profit logic, size, reward-to-risk, invalidation. Read the result
  back and verify; never report an unverified fill.
- A resting order is not valid forever. Cancel and wait for new
  structure when: structure invalidates, price reaches the take-profit
  area without filling, or price converges into a triangle between entry
  and target. Do not chase.
- Per-candle report order: higher-timeframe stage -> trading-timeframe
  stage -> trend/position/signal/reward-to-risk -> plan and size ->
  execution -> review of the previous round plus one lesson.
- Review every trade, win or lose: which link in the chain failed and
  what changes next time; what worked and can be reused. A loss that
  teaches nothing is the only wasted loss.

## Output format

```text
Stage: 4H [rising/falling/high range/low range, early/mature/decaying]
       1H [same], structure [swing sequence], momentum [volume ratio,
       exhaustion signs], position [distance to support/resistance]
Signal: [batch A/B/C or none], direction, trigger candle/zone
Plan: entry [price/zone], stop [price, ATR distance], size [batch %],
      reward-to-risk to first level [x.xR], 1R half-out [price],
      remainder exit signals [level / climax / reversal], invalidation
Review: previous round [what happened], one lesson [change next time]
```

## Guardrails

- Judge stage before signal, structure before momentum before position.
  Reversing the order turns the framework into indicator-chasing.
- Closed candles only for confirmation; label an unclosed candle as such.
- No entry under 1.5R, no stop-tightening to fake the arithmetic, no
  chasing the first breakout candle, no reusing a tested location.
- Cap total size across batches; a missing batch is information, not a
  reason to oversize the next one.
- Backtests and replays are hindsight: exits chosen at climax-candle
  closes flatter results, and two good waves prove nothing. Report
  sample size, fees/slippage treatment, and what would invalidate the
  read. Never promise win rate or profit.
- Keep personal account details (exchange, balances, exact margin) out of
  shared versions; publish proportions and rules, not private sizing.

## Examples

Example 1 (turn down): 1H highs step 50227 -> 50123 -> 50446, then
50313 and 50287 with 48–59% upper wicks and shrinking volume on pushes:
stage = high range decaying. A bounce into the zone at 49818 only pays
1.27R to support, so no entry. Next session a 59% upper-wick candle
closes 50174 with volume ratio 0.62: batch A short, stop 50550, 2.3R to
support. Half out at 1R; remainder exits after a 2.88x volume smash
exhausts at the prior low area. The EMA death cross arrives hours
later, after most of the fall — confirmation, not the trigger.

Example 2 (no trade): price bounces into the EMA band after a volume
climax low, higher lows forming, but the swing high is still lower than
the previous one and the 4H background is still down. Structure has not
turned; a long here is counter-structure. The plan is the mirror batch:
wait for a bounce into the resistance overlap zone while the short
structure is still intact, or
stand aside if price closes through the prior swing high, which
invalidates the short plan and reopens the long question on a pullback.

中文示例：高位高点逐步降低、冲高长上影、涨K缩量，先判高位横盘
衰减；只看结构：空结构未破坏时反弹到均线带与前高翻转重叠区开B批空，
不看拒绝K，空结构一破坏就翻多，赔率不足
1.5R 就等；约1R走一半，剩余看支撑、放量高潮衰竭、结构转多
哪个先到走哪个。每轮汇报先报4H阶段、再报1H阶段，最后才是计划。

## Three stages after a structural turn (complete version, 2026-12-30)

After the structure flips, the new direction runs through three stages.
Down and up are mirror images. One wave offers two to three chances,
all in the early and mature stages; the decay stage opens no new
same-direction batch.

Down direction (after flipping short):
1. Early decline: 1H closes through support, script flips short; highs
   start stepping down, lows step down, down-volume expands. Batch A:
   short into the bounce at resistance.
2. Mature decline: highs and lows step down steadily, EMA21 crosses
   below EMA52 confirming, down-volume dominates. The fattest part;
   every bounce is a chance. Batch B.
3. Decay: lows keep rising, double low holds, down-volume shrinks,
   price closes above EMA7. Stop shorting; wait only for a flip or for
   decay to end.

Up direction (after flipping long):
1. Early rise: 1H closes above the invalidation line, script flips
   long; lows rise, highs rise, up-volume expands. Batch A: long the
   pullback at support.
2. Mature rise: highs and lows step up steadily, EMA21 crosses above
   EMA52 confirming, up-volume dominates. Every pullback is a chance.
   Batch B.
3. Decay: highs step down, up-volume shrinks, long upper wicks. Stop
   longing; wait only for a flip or for decay to end.

Cycle: decay has only two exits — the structure flips into the opposite
direction's early stage, or decay ends and the original structure
re-confirms and continues (for example, short-side decay ends with a
close through support, returning to mature decline).

Hard rule: only trade and only give a strategy in the early and mature
stages after a structural turn. In the decay stage, do not trade and do
not give a strategy at all — decay-stage entries get stopped out and
swept. During decay, report only the stage judgement and the two exit
conditions (flip level, continuation level).
