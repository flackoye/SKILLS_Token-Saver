---
name: token-saver
description: Use when exploring, reviewing, debugging, or changing a codebase where large files, broad searches, repeated reads, oversized project documents, or premature file splitting could waste context.
---

# Token Saver

## Core principle

Gather the minimum evidence needed for a correct change. More context is not more certainty when it is irrelevant, duplicated, or truncated.

**For repository task files, search before reading and expand only to close a named evidence gap.** Violating this rule for speed or completeness violates its purpose.

## Required workflow

1. Read governing repository instructions. If the platform requires a selected instruction or skill file to be read completely, comply; do not automatically load its optional references.
2. Map paths and sizes without printing contents. Run `scripts/context_guard.py map <root>` from this skill when useful.
3. Search for the requested symbol, error, route, heading, or caller with bounded `rg` results.
4. Read the smallest useful range, initially no more than 120 lines per file.
5. For files over 200 lines, do not read the whole file. Expand around relevant matches only.
6. Before another read, state the unresolved question it will answer. Never re-read the same range in one task.
7. Stop exploring when the change, dependencies, and verification path are known.

## Change discipline

- Treat 200 lines as a responsibility warning, not an automatic split command.
- Preserve an existing project's architecture and conventions unless the task explicitly changes them.
- Split only when the resulting units have clear responsibilities and interfaces.
- Keep unrelated cleanup outside the task.
- Use `scripts/context_guard.py check <root>` for line-limit warnings. Review L0-L3 dependency direction from the architecture contract; generic cross-language import regexes are not reliable. The script never edits files.

## Load references only when needed

- Repository exploration or repeated/truncated reads: [reading-protocol.md](references/reading-protocol.md)
- New modules, architecture, dependency direction, or splitting: [four-layer-architecture.md](references/four-layer-architecture.md)
- Naming or comment decisions: [naming-and-comments.md](references/naming-and-comments.md)
- `功能列表.md`, `任务进展.md`, feature lists, progress logs, or oversized Markdown: [document-pagination.md](references/document-pagination.md)

Do not read all references by default.

## Red flags

Stop and narrow the operation when any of these occurs:

- "Reading the whole file is safer."
- "Load every related document for completeness."
- A tool result truncates and the response is to repeat the same broad read.
- A required-background link is treated as permission to load every linked file.
- A file exceeds 200 lines, so it is split before responsibilities are identified.
- Exploration starts designing unrelated architecture.

## Rationalization checks

| Excuse | Reality |
|---|---|
| "The whole file is safer." | Irrelevant lines add noise; search and targeted context preserve evidence. |
| "Every linked document is required background." | Load only mandatory instructions and references routed for the current question. |
| "The result truncated, so repeat it in chunks." | Narrow the query or resume after the last confirmed range. |
| "Over 200 lines means it must be split." | Size triggers a cohesion review; responsibilities determine boundaries. |

## Quick contract

| Situation | Required action |
|---|---|
| Unknown repository | Map names and sizes; inspect governing instructions |
| Known symbol/error | `rg` first; read around matches |
| File over 200 lines | Targeted ranges only |
| Output truncated | Narrow the query; never repeat the broad read |
| Enough evidence | Stop reading and act or report |
| Large file found | Assess cohesion before proposing a split |

## Example

For “change refund validation,” first search for `refund`, its validator, tests, and callers. Read only the matched definitions and surrounding control flow. Do not open the complete service, controller, repository, feature list, and progress log merely because they may be related.
