---
name: meeting-actions
description: Turn messy meeting notes, transcripts, or chat threads into clear decisions and action items with owners and deadlines. Use after any meeting, call, or long discussion when someone asks "what did we decide?", "who does what?", or wants a follow-up summary. Never invents owners or dates that were not stated.
---

# Meeting Actions

Convert raw meeting material into a short, trustworthy record: what was
decided, what is still open, and who does what by when.

中文说明：把会议记录、录音转写或群聊讨论整理成“已决定 / 未决定 /
行动项（负责人+截止）/ 待确认”四部分。没说清的负责人和日期一律标
“待确认”，绝不替人编。

## When to use

- The user pastes meeting notes, a transcript, or a chat export and wants a summary.
- Someone asks who is responsible for what after a discussion.
- A recurring meeting needs a follow-up list to check next time.
- Do NOT use for writing minutes in a formal/legal style unless asked;
  this skill produces an action record, not a verbatim record.

## Inputs to look for

- Attendees and their roles (only if stated in the material).
- Explicit decisions ("we'll go with…", "agreed", "final call is…").
- Commitments ("I'll send…", "X will check…") and any dates attached.
- Open questions, disagreements, and parked topics.
- If the material is ambiguous about who spoke, say so instead of guessing.

## Workflow

1. Read the whole input once before writing anything. Note the meeting
   topic, date, and attendees only if they appear in the text.
2. Extract decisions. A decision needs an outcome, not just a discussion.
   "We talked about pricing" is not a decision; "Price stays at $20" is.
3. Extract action items. Each item needs a verb, an owner, and a deadline.
   If the owner or deadline was not stated, write `Owner: TBD` /
   `Due: TBD` and move it to the "Needs confirmation" list too.
4. Separate open questions: anything raised but not resolved, with the
   person who raised it if known.
5. Flag contradictions: if two parts of the notes disagree (e.g. two
   different deadlines), list both and mark for confirmation. Do not
   silently pick one.
6. Keep wording close to the source. Shorten, but do not upgrade a
   tentative "maybe" into a firm commitment.
7. End with a one-line "next check-in" only if a follow-up meeting or
   review date was actually mentioned.

## Output format

```markdown
# Meeting record — <topic> (<date if known>)

## Decisions
- <decision> (decided by: <name/group, if stated>)

## Action items
| # | Action | Owner | Due |
|---|--------|-------|-----|
| 1 | <verb + object> | <name or TBD> | <date or TBD> |

## Open questions
- <question> — raised by <name if known>

## Needs confirmation
- <item where owner/date/meaning was unclear, and what to ask>
```

If a section is empty, write "None recorded." instead of deleting it,
so readers can tell it was checked.

## Guardrails

- Never invent owners, deadlines, attendees, or decisions.
- Never present a suggestion ("we could…") as an agreed decision.
- Quote numbers, prices, and dates exactly as written in the source.
- If the input is a partial transcript, say coverage may be incomplete.
- Do not add your own recommendations unless the user asks for them;
  if you do, put them under a separate "Suggestions (not from the meeting)" heading.
- Keep personal remarks and off-topic chatter out of the record.

## Example (English)

Input excerpt: "Sam: Let's keep the launch on Friday. Priya, can you
update the help page? Priya: Sure, by Thursday. Sam: And someone should
tell support… we'll figure that out later."

Output:

```markdown
# Meeting record — Launch check-in

## Decisions
- Launch stays on Friday.

## Action items
| # | Action | Owner | Due |
|---|--------|-------|-----|
| 1 | Update the help page | Priya | Thursday |

## Open questions
- Who informs the support team about the launch?

## Needs confirmation
- Support notification: no owner or deadline was assigned.
```

## 中文示例

输入节选：“老王：下周三之前把报价单发给客户。小李你负责。小李：
好。老王：还有合同谁跟进？先放着，下次再说。”

输出要点：

- 已决定：下周三前发出报价单。
- 行动项：发送报价单 — 负责人小李 — 截止下周三。
- 未决定：合同跟进人未定，列入待确认，不替任何人认领。
