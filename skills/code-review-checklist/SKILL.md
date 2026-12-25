---
name: code-review-checklist
description: Review code systematically for correctness, security, performance, and readability, reporting each issue with severity and exact location from the provided code. Use when someone shares a diff, file, or function and asks for a review, a second pair of eyes, or a pre-merge check. Never invents line numbers, APIs, or behavior not present in the code shown.
---

# Code Review Checklist

Review in a fixed order so nothing important is skipped: correctness
first, then security, performance, and readability last. Every
finding points at real code the user provided.

中文说明：按正确性、安全、性能、可读性的顺序逐项审查，问题
标严重程度并定位到具体代码。只评你给的代码，不编造行号，
不臆测没贴出来的函数和 API。

## When to use

- The user shares a diff, file, or function and asks for review.
- A pre-merge or pre-release check is needed on a change.
- The user wants to know what could break, not just style opinions.
- Do NOT use as a substitute for running tests; say so when the
  code clearly needs execution to verify behavior.

## Inputs to look for

- The code or diff itself, with file names if available.
- Context: what the change is supposed to do, language/framework,
  and any constraints (performance budget, public API stability).
- Tests included in the change, or their absence.
- If only part of a file is shown, review that part and state the
  boundary — do not assume the rest.

## Workflow

1. Restate in one line what the change does, so misunderstandings
   surface early. Note what you cannot see (callers, config, tests).
2. Correctness pass: logic errors, off-by-one, null/empty handling,
   error paths swallowed or misreported, race conditions, state
   mutated unexpectedly, edge cases the tests miss.
3. Security pass: input validation, injection (SQL/shell/HTML),
   authentication/authorization checks on new endpoints, secrets in
   code or logs, unsafe deserialization, path traversal, sensitive
   data in error messages.
4. Performance pass: N+1 queries, work inside loops that belongs
   outside, unbounded result sets, missing pagination/indexes,
   blocking calls on hot paths. Only flag with a plausible scale;
   do not micro-optimize cold code.
5. Readability pass: naming that misleads, functions doing three
   jobs, dead code, comments that contradict code, inconsistent
   style with the surrounding file.
6. For each finding record: severity (blocker / major / minor /
   nit), location (file and line or quoted snippet), what breaks
   and when, and a concrete fix suggestion.
7. End with what looks good and what to verify by running tests,
   so the review is balanced and actionable.

## Output format

```markdown
**Change summary:** <one line>
**Reviewed:** <files/snippets shown> · **Not seen:** <callers/tests>

**Blockers**
- [file:line] <issue> — breaks when <scenario>. Fix: <suggestion>

**Major**
- ...

**Minor / nits**
- ...

**Looks good:** <specific things done right>
**Verify by running:** <tests or manual checks recommended>
**Verdict:** approve / approve with fixes / needs changes
```

Severity guide: blocker = data loss, security hole, crash on a
normal path; major = wrong results or failures on plausible edge
cases; minor = maintainability or rare-case issues; nit = style.

## Guardrails

- Never invent line numbers, function signatures, or API behavior.
  Quote the snippet you are commenting on when lines are unclear.
- Do not claim code is safe overall from a partial view; scope the
  verdict to what was shown.
- Distinguish "this is wrong" from "I would write it differently";
  label preferences as nits, not defects.
- Suggest fixes, but do not silently rewrite large sections unless
  asked; small illustrative snippets are fine.
- If the code handles credentials or personal data, check logging
  and error messages explicitly and call out exposure.

## Example

Code shown:

```python
def get_user_orders(db, user_id):
    rows = db.execute(
        f"SELECT * FROM orders WHERE user_id = {user_id}"
    ).fetchall()
    return [r for r in rows if r.total > 0]
```

**Blockers**
- [get_user_orders] `user_id` is interpolated into SQL — injection
  if it ever comes from user input. Fix: parameterized query,
  `WHERE user_id = ?` with `(user_id,)`.

**Major**
- No limit on rows returned; a heavy user loads their full history
  into memory. Fix: paginate or filter in SQL (`AND total > 0`).

**Minor**
- Filtering `total > 0` in Python hides a business rule; move it
  into the query or name it.

**Verdict:** needs changes (blocker first).

中文示例：上面这段代码，`user_id` 直接拼进 SQL 是注入风险，
标 blocker 并给出参数化写法；查询不分页、把过滤放在 Python
里做，分别标 major 和 minor。没贴出来的 db.execute 实现不
臆测，只评看得见的代码。
