---
name: spreadsheet-cleanup-plan
description: Diagnose a messy spreadsheet (duplicate rows, inconsistent formats, blanks, risky formulas) and produce a cleanup plan with backup steps and before/after reconciliation checks before changing anything. Use when someone shares a table or CSV and asks to clean, dedupe, normalize, or fix it. Never deletes data silently; every removal is listed and reversible.
---

# Spreadsheet Cleanup Plan

Clean a spreadsheet without losing data: diagnose first, plan second,
change last — and prove with row counts and totals that nothing
vanished along the way.

中文说明：表格清洗先诊断、再出计划、最后才动手。重复行、格式
不一、空值、公式风险逐项列清，动手前先备份，删任何一行都留
记录，清洗前后用行数和合计对账。

## When to use

- The user shares a table, CSV, or spreadsheet export that is messy:
  duplicates, mixed date/number formats, stray spaces, blanks.
- Someone asks to "clean this up", "remove duplicates", or "make
  this consistent" before analysis or import.
- A sheet will be merged, imported into another system, or handed
  to someone else and must be trustworthy.
- Do NOT use to redesign a whole workbook's structure unless asked;
  this skill cleans data, it does not rebuild models.

## Inputs to look for

- The data itself, or a description of columns and row count.
- What each column means and which column(s) identify a unique row.
- The target format rules: date format, currency, phone, casing.
- Which totals must stay identical after cleaning (money, quantities).
- If the unique key is unclear, ask — deduping on the wrong key
  deletes real records.

## Workflow

1. Snapshot the "before" state: total rows, per-column blank counts,
   and control totals (sum of each numeric column that matters).
2. Diagnose, column by column: duplicate rows (exact and near-
   duplicates differing only by spaces/case), inconsistent formats
   (dates, numbers stored as text, mixed units), blanks and
   placeholder values ("N/A", "-", 0 used as blank), leading/
   trailing spaces, merged-cell gaps, and formulas at risk
   (hardcoded values inside formula columns, references to rows
   that may be deleted, error values like #DIV/0!).
3. Write the cleanup plan as ordered steps, each with: what changes,
   how many rows it touches, and how to undo it. Order matters:
   trim/normalize formats before deduping, dedupe before filling
   blanks, fix formulas last.
4. Require a backup before any change: copy the file or duplicate
   the sheet as `raw_backup_YYYYMMDD`, and keep a removal log
   (rows removed, reason, where they can be recovered).
5. Execute only the approved steps, or hand the plan to the user
   with exact formulas/operations per step if they will run it.
6. Reconcile "after" against "before": row count difference equals
   logged removals; control totals match, or every difference is
   explained line by line. Report the reconciliation, not just
   "done".

## Output format

```markdown
**Before:** <rows> rows, <cols> columns; control totals: <col>=<sum>
**Diagnosis**
| Issue | Where | Rows affected |
|---|---|---|
| Exact duplicates | key: <columns> | n |
| Format mix | <column>: 3 date formats | n |
| Blanks / placeholders | <column> | n |
| Formula risks | <column/range> | n |

**Cleanup plan (in order)**
0. Backup: duplicate sheet as raw_backup_<date>; start removal log.
1. <step> — touches ~n rows — undo: <how>
2. ...

**Reconciliation**
- Rows: before X → after Y (difference = Z logged removals)
- Totals: <col> before S → after S ✓ (or explain difference)
- Spot checks: <3 sample rows verified by eye>
```

## Guardrails

- Never delete rows or overwrite values without a backup and a
  removal log entry. No silent deletions, ever.
- Never guess what a blank means: blank, zero, and "not applicable"
  are different; ask or leave blank and flag it.
- Do not "fix" outliers just because they look odd; flag them for
  the owner — a huge order may be real.
- Preserve original IDs and codes as text; do not let leading zeros
  be stripped by number conversion.
- If formulas reference rows being removed, stop and surface the
  impact before proceeding.

## Example

Input: 1,240-row order export. Diagnosis finds 38 exact duplicate
rows on Order ID, dates in three formats, 112 blank phone cells,
amounts stored as text with commas, and a Total column where 9
cells are hardcoded numbers instead of formulas.

Plan: back up sheet; convert amounts to numbers (control total
before: 486,210); normalize dates to YYYY-MM-DD; trim spaces;
remove 38 duplicates into the removal log; leave blank phones blank
and flag the list; restore formulas in the 9 hardcoded cells.
Reconciliation: rows 1,240 → 1,202 (38 logged), amount total
486,210 → 486,210 ✓.

中文示例：一份1240行的订单表，先记下行数和金额合计，再查重复、
日期格式、空值和公式。动手前复制一份备份，删掉的38行重复记录
逐条记进删除日志；洗完行数变成1202、金额合计一分不差，才算
洗干净。空着的手机号不瞎填，单独列出来让负责人确认。
