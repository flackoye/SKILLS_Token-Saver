---
name: token-saver
description: Use when exploring a codebase to locate the code behind a change request. Focuses exploration through a question-driven evidence chain so you gather only what you need and stop when you know enough.
---

# Token Saver

## Core principle

Gather the minimum evidence needed for a correct change. Every read must answer a named question. Stop when all questions are answered — not when everything "might be related."

## Required workflow

1. **Map the project.** Run `scripts/context_guard.py map <root>` to see file sizes and paths without reading contents.
2. **Create the evidence file.** Write `.token-saver/evidence.md` in the project root. Declare the task and your first question.
3. **Search before reading.** Use `rg` with a scoped glob to locate the symbol, error, route, or heading. Never read a file cold.
4. **Read the smallest useful range.** Start with at most 120 lines around the best match. For files over 200 lines, read only targeted ranges.
5. **Record the answer.** After each read, update `.token-saver/evidence.md`: mark the question done, write a one-sentence answer with file:line, and add any new questions the answer raised.
6. **Expand deliberately.** Each new read must answer a named question already in the evidence file. Never re-read the same range.
7. **Stop when the verdict is ready.** The verdict names the target file, the change, and the verification command. If you do not know these three things, keep exploring. If you do, stop.

## Evidence file format

```markdown
# Evidence: <one-line task summary>

## Questions & Answers
- [x] Q: Where is <symbol> defined? → A: <file:line> — <one-sentence fact>
- [ ] Q: Which callers depend on <behavior>? → A: <file:line>, <file:line>
- [ ] Q: What test covers <scenario>? → (searching)

## Verdict
Edit <file:line>. <concrete change>. Verify: <command>.
```

- `[ ]` = unanswered. `[x]` = answered.
- Each answer is one sentence. Include file:line.
- New questions discovered during reading are appended to the list.
- The verdict is written only when all questions are answered.

## Red flags

Stop and narrow the operation when:

- "Reading the whole file is safer."
- "Let me load every related document for completeness."
- A tool result truncates and the response is to repeat the same broad read.
- You are reading without a named question in the evidence file.
- The evidence file has more than 5 unanswered questions — scope is too broad.
- Exploration starts designing unrelated architecture.

## Quick contract

| Situation | Required action |
|---|---|
| Unknown repository | `context_guard.py map` first |
| Known symbol/error | `rg` first; read around matches |
| File over 200 lines | Targeted ranges only |
| Output truncated | Narrow the query; never repeat the broad read |
| All questions answered | Write verdict and stop |
| Unanswered questions > 5 | Narrow the task scope |

## Reference

For detailed search-and-read protocol, see [reading-protocol.md](references/reading-protocol.md). Load it only when exploration stalls, output truncates, or repeated reads occur.