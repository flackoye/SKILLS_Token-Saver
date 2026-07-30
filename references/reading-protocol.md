# Bounded reading protocol

Use this protocol when locating code, debugging, reviewing, or recovering from truncated tool output.

## 1. Map without contents

Identify governing instructions, manifests, entry points, candidate directories, and large files before opening task files.

```text
python <skill>/scripts/context_guard.py map <root> --limit 200
rg --files <root> -g 'AGENTS.md' -g '!node_modules' -g '!dist' -g '!build'
```

The map output contains only bytes, line counts, and paths. Do not print a recursive tree with unbounded results.

## 2. Form an evidence question

Every content read must answer one specific question, such as:

- Where is this symbol defined?
- Which callers depend on this behavior?
- What assertion describes the expected result?
- Which configuration selects this implementation?

“Understand the whole project” is not a bounded question.

## 3. Search, then preview

Use a targeted pattern and scoped glob. Limit matches when a tool supports it.

```text
rg -n "RefundValidator|validate_refund" src tests
rg -n "^## |FEAT-[0-9]+" docs/功能列表.md
```

Read at most 120 lines around the best match first. For a file of 200 lines or fewer, a full read is acceptable only when most of the file is relevant.

## 4. Expand deliberately

Expand one dependency edge at a time: definition, direct caller, contract, test, configuration. Before expanding, name the missing fact. Reuse facts already captured; do not re-read unchanged ranges.

If output truncates:

1. Do not repeat the command.
2. Narrow by directory, extension, symbol, heading, or line range.
3. Resume after the last confirmed range only when contiguous context is necessary.

## 5. Stop condition

Stop reading when all are known:

- the target behavior and owner;
- direct dependencies affected by the change;
- the smallest edit surface;
- the verification command or acceptance check.

Unknown unrelated architecture is not a reason to continue.

## Exceptions

- Follow higher-priority platform rules that require complete reads of governing instruction or selected skill files.
- Generated files, vendored sources, lock files, and large data artifacts should normally be inspected through metadata, search, schemas, or generators rather than opened.
- Security audits and migrations may require broad coverage, but still use indexed searches and bounded result batches.

## Common mistakes

| Mistake | Correction |
|---|---|
| Read every file mentioned by another file | Follow only the reference required for the current question |
| Read all tests before locating the production symbol | Search the symbol in source and tests together |
| Repeat a truncated read in chunks from line 1 | Narrow the query or continue after the last confirmed line |
| Keep exploring after the edit is known | Stop and implement or report |
| Maintain a verbose reading diary | Keep only file, range, fact, and unresolved question |
