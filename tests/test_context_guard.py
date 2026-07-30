import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


SKILL_ROOT = Path(__file__).resolve().parents[1]
SCRIPT = SKILL_ROOT / "scripts" / "context_guard.py"


def run_guard(*args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(SCRIPT), *args],
        capture_output=True,
        text=True,
        check=False,
    )


class ContextGuardTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temp_dir = tempfile.TemporaryDirectory()
        self.root = Path(self.temp_dir.name)

    def tearDown(self) -> None:
        self.temp_dir.cleanup()

    def write_lines(self, relative: str, count: int, text: str = "line") -> Path:
        path = self.root / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("\n".join([text] * count) + "\n", encoding="utf-8")
        return path

    def test_map_lists_metadata_without_contents_and_skips_generated_dirs(self) -> None:
        self.write_lines("src/service.py", 3, "SECRET_BODY")
        self.write_lines("node_modules/package/index.js", 20, "IGNORED_BODY")

        result = run_guard("map", str(self.root))

        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("src/service.py", result.stdout)
        self.assertIn("\t3\t", result.stdout)
        self.assertNotIn("SECRET_BODY", result.stdout)
        self.assertNotIn("node_modules", result.stdout)

    def test_map_limit_bounds_output(self) -> None:
        self.write_lines("a.py", 1)
        self.write_lines("b.py", 2)
        self.write_lines("c.py", 3)

        result = run_guard("map", str(self.root), "--limit", "2")

        self.assertEqual(result.returncode, 0, result.stderr)
        rows = [line for line in result.stdout.splitlines() if line and not line.startswith("bytes")]
        self.assertEqual(len(rows), 2)

    def test_map_includes_common_cross_platform_source_extensions(self) -> None:
        self.write_lines("scripts/build.ps1", 2)
        self.write_lines("analytics/model.r", 3)
        self.write_lines("src/main.zig", 4)

        result = run_guard("map", str(self.root))

        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("scripts/build.ps1", result.stdout)
        self.assertIn("analytics/model.r", result.stdout)
        self.assertIn("src/main.zig", result.stdout)

    def test_check_reports_source_document_and_index_thresholds_without_failing(self) -> None:
        self.write_lines("src/large.py", 6)
        self.write_lines("docs/guide.md", 6)
        self.write_lines("功能列表.md", 4)

        result = run_guard(
            "check",
            str(self.root),
            "--source-limit",
            "5",
            "--doc-limit",
            "5",
            "--index-limit",
            "3",
        )

        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("SOURCE_LIMIT", result.stdout)
        self.assertIn("DOC_LIMIT", result.stdout)
        self.assertIn("INDEX_LIMIT", result.stdout)

    def test_check_strict_returns_nonzero_on_warning(self) -> None:
        self.write_lines("src/large.py", 3)

        result = run_guard(
            "check", str(self.root), "--source-limit", "2", "--strict"
        )

        self.assertEqual(result.returncode, 1)

if __name__ == "__main__":
    unittest.main()
