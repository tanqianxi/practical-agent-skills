# Practical Agent Skills

Free, practical skills for AI assistants — small, focused instruction
packs you can drop into an AI agent and use immediately. No account,
no payment, no lock-in. Take them, adapt them, share them.

Each skill is a single `SKILL.md` file: when to use it, a step-by-step
workflow, a copy-ready output format, guardrails, and worked examples
in English and Chinese.

## The skills

| Skill | What it does |
|---|---|
| [meeting-actions](skills/meeting-actions/) | Turns meeting notes or transcripts into decisions, action items with owners and deadlines, and open questions — without inventing owners or dates. |
| [plain-language-editor](skills/plain-language-editor/) | Rewrites bureaucratic or jargon-heavy text into plain language while keeping every fact, number, and condition intact. |
| [fact-check-brief](skills/fact-check-brief/) | Splits a claim into checkable statements, weighs the evidence, and reports verdicts with confidence levels. Never invents sources. |
| [listing-quality-checker](skills/listing-quality-checker/) | Scores an online product listing for search keywords, clarity of contents, risky claims, and delivery/after-sales notes, with concrete rewrites. |
| [prompt-tuner](skills/prompt-tuner/) | Diagnoses why a prompt underperforms, rewrites it with structure, and proves the fix with test cases and acceptance criteria. |
| [email-reply-drafter](skills/email-reply-drafter/) | Extracts what the sender wants, then drafts concise and formal replies from only the facts you provide — no invented commitments. |
| [spreadsheet-cleanup-plan](skills/spreadsheet-cleanup-plan/) | Diagnoses duplicates, format mixes, blanks, and formula risks, then plans the cleanup with backups and before/after reconciliation. |
| [study-flashcards](skills/study-flashcards/) | Turns notes or articles into one-idea-per-card Q&A flashcards with a spaced-repetition review schedule. |
| [resume-bullet-polisher](skills/resume-bullet-polisher/) | Rewrites resume bullets verb-first and results-led, using only your real numbers — never invented metrics. |
| [code-review-checklist](skills/code-review-checklist/) | Reviews code for correctness, security, performance, and readability, with severity levels and exact locations. |
| [trendline-drawing](skills/trendline-drawing/) | Draws and grades price-chart trend lines honestly — real swing anchors, one anchoring rule, slope in ATR per candle, touches counted, breaks judged by closes plus structure. |
| [level-rejection-judgment](skills/level-rejection-judgment/) | Judges whether price truly rejected a level or trend line — bounce refused at resistance, pullback refused at support, retest of a broken line — grading approach, candle evidence, and follow-through against sweep and acceptance. |
| [trend-reversal-judgment](skills/trend-reversal-judgment/) | Judges trend reversals in three stages — EMA9×EMA52 warning, EMA21×EMA52 confirmation with slope agreement, then the pullback to EMA21 — with structure, separation, and ADX grading strength. |
| [pullback-zone-planning](skills/pullback-zone-planning/) | Defines the waiting zone for a confirmed reversal's pullback or bounce — breakout base edge, EMA21, and 38.2–61.8% retracement overlap — then stages entries on the lower timeframe inside the zone. |
| [stage-structure-strategy](skills/stage-structure-strategy/) | Stage and Structure Strategy（阶段和结构策略）: structure-only framework — short structure breaks, trade long; long structure breaks, trade short. Three-batch entries, signal-based exits, no rejection-candle filter. |
| [error-log-triage](skills/error-log-triage/) | Triages errors, stack traces, and logs into proven facts, ranked hypotheses with confidence labels, and the smallest next check. |
| [decision-comparison](skills/decision-comparison/) | Compares options with deal-breakers first, weighted criteria, honest scores, and a sensitivity check showing what would flip the result. |
| [content-repurposer](skills/content-repurposer/) | Turns one finished piece into summaries, posts, FAQs, and checklists that trace back to the source — no invented facts, quotes, or numbers. |

## How to use

**With an AI assistant that supports skills** (a skills directory):
copy the skill folder you want into your assistant's skills directory.
The assistant reads the `name` and `description` in the frontmatter
and loads the skill when a task matches.

**With any other AI chat:** open the `SKILL.md`, copy its full text,
and paste it as your first message (or into the system/custom
instructions if your tool has them), then give your task. The
workflow and output format work as plain instructions.

**Just want the templates?** Each skill's "Output format" section is
a copy-ready template you can use by hand.

## Validate the skills

A zero-dependency checker verifies every skill's frontmatter and
required sections:

```bash
python3 scripts/validate_skills.py
```

It prints pass/fail per skill and exits non-zero if anything fails —
handy if you add your own skills in the same format.

## Contributing

Issues and pull requests are welcome. New skills should follow the
same shape: frontmatter with `name` and a trigger-clear
`description`, then When to use / Workflow / Output format /
Guardrails / Example. Practical beats clever: a skill should solve a
recurring real task, say what not to fabricate, and show a realistic
example. Run the validator before submitting.

## 中文说明

这是一个免费分享的实用 AI 智能体技能合集：18 个拿来就能用的技能，
每个都是一个 `SKILL.md` 文件，包含使用场景、操作步骤、输出模板、
注意事项和中英示例。支持技能目录的 AI 助手把文件夹放进去即可；
不支持的，把 `SKILL.md` 全文粘贴给 AI 当指令一样能用。全部免费，
欢迎取用、改编和分享。

## License

[MIT](LICENSE) — free to use, copy, modify, and share, including
commercially, with the copyright notice kept.

Created with AI assistance; reviewed and maintained by a human.
