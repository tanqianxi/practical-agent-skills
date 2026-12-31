---
name: error-log-triage
description: Triage an error message, stack trace, crash log, or failing test output into what broke, the evidence for it, and the smallest next check. Use when someone pastes a log and asks "why did this fail?", "what does this error mean?", or "where do I start?". Separates proven facts from guesses and never invents log lines, versions, or file contents.
---

# Error Log Triage

Turn a wall of log text into a short, honest diagnosis: what the log
actually proves, what it only suggests, and the one check that would
tell the difference.

中文说明：把报错、堆栈、崩溃日志或测试失败输出，整理成“日志能证明
什么 / 只是猜测什么 / 下一步最小验证是什么”。不编造日志里没有的
行、版本号或文件内容。

## When to use

- The user pastes an error, stack trace, or log excerpt and wants help.
- A build, test run, or deploy failed and the output is long or cryptic.
- Several errors appear at once and it is unclear which one came first.
- Do NOT use as a substitute for reading the code when the user can
  share it; this skill triages evidence, it does not guess the codebase.

## Inputs to look for

- The exact error text, including codes, paths, and line numbers.
- Timestamps and ordering: the first failure often causes the rest.
- What changed recently, if the user says so (deploy, upgrade, config).
- Environment facts only if stated: OS, runtime, version, command run.
- If the log is truncated, note where it cuts off instead of filling in.

## Workflow

1. Restate the failure in one plain sentence: what operation failed,
   where, and with what error. Quote the key line exactly.
2. Find the first error, not the loudest one. Later errors are often
   fallout (timeouts, retries, "connection closed") from the first.
3. Build an evidence list. Each item is a fact visible in the log:
   a code, a path, a value, a timestamp. No fact, no claim.
4. Rank hypotheses. For each, write: the hypothesis, the evidence for
   it, the evidence against it, and a confidence label
   (proven / likely / possible / speculation).
5. For the top hypothesis, name the smallest check that could prove
   it wrong: one command, one file to open, one value to print.
   Prefer checks that take under two minutes and change nothing.
6. Only after the check, suggest a fix — and mark it as conditional:
   "If the check shows X, then change Y." Never present an untested
   fix as the answer.
7. List what is still unknown and what extra material would settle it
   (full log, config file, the command that was run).

## Output format

```markdown
# Triage — <one-line failure summary>

## What the log proves
- <fact quoted or paraphrased exactly, with line/code if present>

## First error vs. fallout
- First: <earliest real failure>
- Fallout: <later errors probably caused by the first, or "none seen">

## Hypotheses (ranked)
| # | Hypothesis | For | Against | Confidence |
|---|------------|-----|---------|------------|
| 1 | <cause> | <evidence> | <evidence> | likely |

## Smallest next check
- Run/open: <exact command or file>
- If it shows <A>: <conclusion + conditional fix>
- If it shows <B>: <next hypothesis to test>

## Still unknown
- <gap, and what to paste or check to close it>
```

## Guardrails

- Never invent log lines, error codes, versions, paths, or config
  values. If it is not in the input, label it unknown.
- Never claim a root cause is proven when the log only suggests it.
  Confidence labels are mandatory, not decoration.
- Do not tell the user to delete data, force-push, disable security
  checks, or run destructive commands as a "quick fix".
- Redact secrets if they appear in the log (tokens, passwords, keys):
  refer to them as `<redacted>` and warn the user they were exposed.
- If the log is from a system you cannot identify, say so and ask for
  the command or tool name instead of guessing the stack.

## Example (English)

Input excerpt: "2026-01-04 09:12:03 ERROR connect db: timeout after
5s host=db.internal port=5432 … 09:12:08 ERROR request failed:
no database connection … 09:12:09 WARN retry 1/3"

Output:

```markdown
# Triage — App cannot connect to its database; requests then fail.

## What the log proves
- A connection attempt to db.internal:5432 timed out after 5s at 09:12:03.
- A request failed at 09:12:08 because there was no database connection.

## First error vs. fallout
- First: the 09:12:03 connection timeout.
- Fallout: the 09:12:08 request failure and the retry warning.

## Hypotheses (ranked)
| # | Hypothesis | For | Against | Confidence |
|---|------------|-----|---------|------------|
| 1 | Database host unreachable from the app | Timeout, not refusal | No network data in log | likely |
| 2 | Wrong host/port in config | Would also time out | Config not shown | possible |

## Smallest next check
- Run/open: from the app host, test reachability of db.internal:5432.
- If unreachable: check network/DNS/firewall before touching app code.
- If reachable: compare the configured host/port with the real ones.

## Still unknown
- Whether the database process itself is running; no DB-side log given.
```

## 中文示例

输入节选：“npm ERR! code E404 … 'my-private-pkg@1.2.0' is not in
this registry.”

输出要点：

- 日志能证明：安装失败是因为注册表中找不到该包名与版本（E404）。
- 假设排序：包名拼写错误 / 私有源未配置 / 版本号不存在，均标置信度。
- 最小验证：先核对包名拼写与当前 registry 地址，再谈改配置。
- 不编造：日志没写的私有源地址一律标“未知，请提供 .npmrc 内容”。
