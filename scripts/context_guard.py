#!/usr/bin/env python3
"""Map repository file sizes and report context-risk warnings without edits."""

from __future__ import annotations

import argparse
import os
import sys
from dataclasses import dataclass
from pathlib import Path


IGNORED_DIRS = {
    ".git",
    ".hg",
    ".svn",
    ".mypy_cache",
    ".next",
    ".pytest_cache",
    ".tox",
    ".venv",
    "__pycache__",
    "build",
    "coverage",
    "dist",
    "node_modules",
    "target",
    "venv",
}

SOURCE_EXTENSIONS = {
    ".c", ".cc", ".clj", ".cljs", ".cpp", ".cs", ".dart", ".erl",
    ".ex", ".exs", ".fs", ".fsi", ".fsx", ".go", ".gradle", ".groovy",
    ".h", ".hpp", ".hrl", ".hs", ".java", ".js", ".jsx", ".kt",
    ".kts", ".lhs", ".lua", ".m", ".mm", ".php", ".pl", ".pm",
    ".ps1", ".psd1", ".psm1", ".py", ".r", ".rb", ".rs", ".scala",
    ".sh", ".sql", ".swift", ".ts", ".tsx", ".vb", ".vue", ".zig",
}

TEXT_EXTENSIONS = SOURCE_EXTENSIONS | {
    ".css", ".graphql", ".html", ".json", ".md", ".toml", ".txt",
    ".xml", ".yaml", ".yml",
}

INDEX_NAMES = {
    "feature-list.md",
    "features.md",
    "task-progress.md",
    "功能列表.md",
    "任务进展.md",
}

@dataclass(frozen=True)
class FileInfo:
    path: Path
    relative: str
    size: int
    lines: int


def iter_files(root: Path):
    for current, dirs, files in os.walk(root):
        dirs[:] = sorted(d for d in dirs if d not in IGNORED_DIRS)
        for name in sorted(files):
            path = Path(current) / name
            if path.suffix.lower() not in TEXT_EXTENSIONS:
                continue
            yield path


def count_lines(path: Path) -> int:
    count = 0
    last = b""
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(65536), b""):
            count += chunk.count(b"\n")
            last = chunk[-1:]
    return count + (1 if path.stat().st_size and last != b"\n" else 0)


def collect(root: Path) -> list[FileInfo]:
    infos = []
    for path in iter_files(root):
        try:
            infos.append(
                FileInfo(
                    path=path,
                    relative=path.relative_to(root).as_posix(),
                    size=path.stat().st_size,
                    lines=count_lines(path),
                )
            )
        except (OSError, UnicodeError):
            continue
    return infos


def command_map(args: argparse.Namespace) -> int:
    infos = sorted(collect(args.root), key=lambda item: (-item.lines, item.relative))
    print("bytes\tlines\tpath")
    for info in infos[: args.limit]:
        print(f"{info.size}\t{info.lines}\t{info.relative}")
    return 0


def command_check(args: argparse.Namespace) -> int:
    warnings = []
    for info in collect(args.root):
        suffix = info.path.suffix.lower()
        lower_name = info.path.name.lower()
        if lower_name in INDEX_NAMES and info.lines > args.index_limit:
            warnings.append(
                f"INDEX_LIMIT\t{info.relative}\t{info.lines}>{args.index_limit}"
            )
        elif suffix == ".md" and info.lines > args.doc_limit:
            warnings.append(
                f"DOC_LIMIT\t{info.relative}\t{info.lines}>{args.doc_limit}"
            )
        elif suffix in SOURCE_EXTENSIONS and info.lines > args.source_limit:
            warnings.append(
                f"SOURCE_LIMIT\t{info.relative}\t{info.lines}>{args.source_limit}"
            )
    for warning in sorted(warnings):
        print(warning)
    return 1 if args.strict and warnings else 0


def existing_root(value: str) -> Path:
    path = Path(value).expanduser().resolve()
    if not path.is_dir():
        raise argparse.ArgumentTypeError(f"not a directory: {value}")
    return path


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    subparsers = parser.add_subparsers(dest="command", required=True)

    map_parser = subparsers.add_parser("map", help="list metadata without file contents")
    map_parser.add_argument("root", type=existing_root)
    map_parser.add_argument("--limit", type=int, default=200)
    map_parser.set_defaults(handler=command_map)

    check_parser = subparsers.add_parser("check", help="report context-risk warnings")
    check_parser.add_argument("root", type=existing_root)
    check_parser.add_argument("--source-limit", type=int, default=200)
    check_parser.add_argument("--doc-limit", type=int, default=200)
    check_parser.add_argument("--index-limit", type=int, default=100)
    check_parser.add_argument("--strict", action="store_true")
    check_parser.set_defaults(handler=command_check)
    return parser


def main() -> int:
    args = build_parser().parse_args()
    if getattr(args, "limit", 1) < 1:
        raise SystemExit("--limit must be at least 1")
    return args.handler(args)


if __name__ == "__main__":
    sys.exit(main())
