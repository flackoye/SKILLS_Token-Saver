# Project-document pagination

Use an index plus bounded detail pages so status questions do not require loading an entire history.

## `功能列表.md`

Keep the root file under 100 lines. It contains:

- status totals and legend;
- stable feature IDs;
- one-line title and current status;
- links to domain pages.

Store details in pages such as `docs/features/payments.md` or `docs/features/accounts.md`. Keep each page under 200 lines; split by cohesive domain before using arbitrary page numbers.

## `任务进展.md`

Keep the root file under 100 lines. It contains only:

- active tasks;
- next actions;
- blockers and decisions needed;
- links to history pages.

Archive completed entries by month, for example `docs/progress/2026-07.md`. Start a new page before 200 lines.

## Stable entry shape

```text
ID | Status | Owner | Summary | Detail link
```

Use the same ID in the index, detail page, commits, and tests. Store the full description in one place; do not duplicate it into the index.

## Reading workflow

1. Read the root index.
2. Select entries relevant to the task.
3. Load only linked domain or history pages for those entries.
4. Search by stable ID before reading a page broadly.

## Update workflow

1. Update the canonical detail entry.
2. Update the root status and one-line summary.
3. Move completed progress entries into the current archive page.
4. Verify every root link resolves and no stable ID is duplicated.

## Avoid

- Copying full feature descriptions into both index and detail pages.
- One ever-growing Markdown file.
- Arbitrary page boundaries that split one feature across files.
- Reading all archives to answer current-status questions.
- Renumbering stable IDs when reorganizing pages.
