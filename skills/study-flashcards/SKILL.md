---
name: study-flashcards
description: Turn notes, articles, or textbook excerpts into question-and-answer flashcards with one idea per card, self-testable questions, and short answers, plus a spaced-repetition review schedule. Use when someone wants to memorize material, prepare for an exam, or convert study notes into Anki-style cards. Never adds facts that are not in the source material.
---

# Study Flashcards

Convert study material into cards you can actually test yourself
with: one idea per card, a question that forces recall, and an
answer short enough to grade yourself honestly.

中文说明：把笔记或文章拆成一卡一知识点的问答卡，问题要能
自测、答案要短。只用原文里的内容，不自己加料；附间隔复习
排期，帮你把短期记忆变成长期记忆。

## When to use

- The user pastes notes, a chapter, or an article and wants
  flashcards for memorization or exam prep.
- Material must be converted into Anki/quizlet-style cards or a
  printable table.
- The user is learning vocabulary, definitions, formulas, dates, or
  processes and wants active recall instead of re-reading.
- Do NOT use to write the study material itself; this skill turns
  existing material into cards, it does not teach new content.

## Inputs to look for

- The source text. If none is provided, ask for it — do not invent
  a syllabus from the topic name alone.
- The goal: exam date, target number of cards, difficulty level.
- Preferred format: table, CSV-ready lines, or cloze (fill-in-blank).
- Anything to exclude: sections already mastered, optional reading.

## Workflow

1. Read the whole source first. Mark the testable units: definitions,
   cause-effect pairs, steps in a process, contrasts, numbers that
   matter. Skip filler and examples that carry no fact.
2. Split into one idea per card. If an answer needs "and" twice,
   it is probably two cards.
3. Write questions that force recall, not recognition: prefer
   "Why does X happen?" / "What are the three steps of Y?" over
   "Is X true?" Avoid yes/no questions and questions whose wording
   gives away the answer.
4. Keep answers short: one sentence or a tight list. If the source
   explanation is long, put the core in the answer and the detail
   in an optional "note" column.
5. Add cloze cards for exact terms, formulas, and dates where the
   precise wording matters.
6. Tag cards by section/topic so weak areas can be drilled alone.
7. Propose a review schedule: first review same day, then after
   1, 3, 7, 14, and 30 days; cards failed twice in a row go back
   to daily until passed twice. Adjust to the exam date if given.

## Output format

```markdown
**Source:** <title/topic> · **Cards:** n · **Tags:** <list>

| # | Question | Answer | Tag |
|---|---|---|---|
| 1 | ... | ... | ... |
| 2 | ... | ... | ... |

**Cloze cards**
- The capital of ___ is ... (answer: ...)

**Review schedule**
- Today: learn all n cards, one pass.
- Day 1 / 3 / 7 / 14 / 30: review; failed cards repeat next day.
- Exam on <date>: final full pass the day before, light pass only.
```

CSV-ready variant on request: `question;answer;tag` one card per
line, no header, quotes escaped.

## Guardrails

- Never add facts, examples, or explanations that are not in the
  source. If the source is wrong or incomplete, flag it; do not
  silently "correct" it into the cards.
- Do not copy long passages verbatim as answers; paraphrase into
  short recall answers (definitions may keep key terms exact).
- One idea per card — no laundry-list answers that let the learner
  half-remember and still pass themselves.
- If the source is too thin for the requested card count, say so
  and make fewer, better cards instead of padding.
- Keep the learner's language: cards in the language of the source
  unless asked otherwise.

## Example

Source excerpt: "Photosynthesis converts light energy into chemical
energy stored in glucose. It takes place in chloroplasts. The light
reactions produce ATP and NADPH; the Calvin cycle uses them to fix
carbon into sugar."

| # | Question | Answer | Tag |
|---|---|---|---|
| 1 | What does photosynthesis convert, and into what? | Light energy → chemical energy stored in glucose | basics |
| 2 | Where in the cell does photosynthesis take place? | In chloroplasts | basics |
| 3 | What do the light reactions produce? | ATP and NADPH | reactions |
| 4 | What does the Calvin cycle use ATP and NADPH for? | Fixing carbon into sugar | reactions |

中文示例：原文“光合作用在叶绿体中进行，把光能转化为储存在
葡萄糖中的化学能。”拆成两张卡：一问“光合作用在哪里进行？”
答“叶绿体”；一问“光合作用把什么转化成什么？”答“光能→
葡萄糖中的化学能”。原文没写的内容（比如具体反应式）不自己
补进卡片。
