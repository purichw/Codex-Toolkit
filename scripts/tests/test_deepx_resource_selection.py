"""Exercise resource-packet validation with synthetic local files only."""

import hashlib
import json
from pathlib import Path
import runpy
import subprocess
import sys
import tempfile
import unittest


SCRIPT = Path(__file__).resolve().parents[2] / "skills/deepx-resource-export/scripts/prepare_selection.py"
HELPER = runpy.run_path(str(SCRIPT))


class ResourceSelectionTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory(prefix="resource-selection-test-")
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name).resolve()
        self.packet = self.root / "packet"
        (self.packet / "files").mkdir(parents=True)
        self.asset = self.packet / "files/guide.md"
        self.asset.write_text("# Synthetic guide\n", encoding="utf-8")
        self.review = self.root / "review.json"
        self.row = {
            "id": "fixture-guide-v1", "title": "Fixture guide",
            "description": "Synthetic validation fixture", "category": "engineering",
            "project": "Fixture", "version": "1.0.0", "attribution": "Synthetic",
            "tags": ["reference-only"], "file": "files/guide.md",
        }

    def prepare(self, rows=None, require_hash=False):
        self.review.write_text(json.dumps(rows if rows is not None else [self.row]), encoding="utf-8")
        return HELPER["prepare_selection"](self.review, self.packet, require_hash)

    def cli(self, *args):
        return subprocess.run([sys.executable, str(SCRIPT), str(self.packet), *args],
                              capture_output=True, text=True)

    def test_cli_prepares_checks_and_repeats_without_overwriting(self):
        self.prepare()
        result = self.cli("--from-review", str(self.review))
        self.assertEqual(result.returncode, 0, result.stderr)
        manifest = self.packet / "selection.json"
        original = manifest.read_bytes()
        rows = json.loads(original)
        self.assertEqual(rows[0]["sha256"], hashlib.sha256(self.asset.read_bytes()).hexdigest())
        self.assertEqual(self.cli("--check").returncode, 0)
        self.assertEqual(self.cli("--from-review", str(self.review)).returncode, 0)
        self.row["title"] = "Changed selection"
        self.prepare()
        result = self.cli("--from-review", str(self.review))
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("different selection", result.stderr)
        self.assertEqual(manifest.read_bytes(), original)

    def test_tampered_file_is_rejected(self):
        rows = self.prepare()
        self.asset.write_text("Changed bytes\n", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "SHA-256 mismatch"):
            self.prepare(rows, require_hash=True)

    def test_check_requires_a_hash(self):
        with self.assertRaisesRegex(ValueError, "sha256 requires"):
            self.prepare(require_hash=True)

    def test_duplicate_ids_and_identical_files_are_rejected(self):
        with self.assertRaisesRegex(ValueError, "duplicate resource ID"):
            self.prepare([self.row, dict(self.row)])
        with self.assertRaisesRegex(ValueError, "identical file"):
            self.prepare([self.row, {**self.row, "id": "another-guide"}])

    def test_escaping_paths_are_rejected(self):
        for path in ("../guide.md", "/outside.md", "C:/outside.md", "files/../guide.md"):
            with self.subTest(path=path), self.assertRaises(ValueError):
                self.prepare([{**self.row, "file": path}])

    def test_symlink_is_rejected(self):
        (self.packet / "files/link.md").symlink_to(self.asset)
        with self.assertRaisesRegex(ValueError, "without symlinks"):
            self.prepare([{**self.row, "file": "files/link.md"}])

    def test_nonfinite_json_resource_is_rejected(self):
        (self.packet / "files/data.json").write_text('{"value": NaN}', encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "valid UTF-8 JSON"):
            self.prepare([{**self.row, "file": "files/data.json"}])

    def test_utf16_text_limit_and_unknown_fields_are_rejected(self):
        with self.assertRaisesRegex(ValueError, "title requires"):
            self.prepare([{**self.row, "title": "\U0001f600" * 91}])
        with self.assertRaisesRegex(ValueError, "unsupported"):
            self.prepare([{**self.row, "unexpected": True}])

    def test_empty_and_oversize_files_are_rejected(self):
        for size in (0, HELPER["MAX_BYTES"] + 1):
            with self.subTest(size=size):
                with self.asset.open("wb") as asset:
                    asset.truncate(size)
                with self.assertRaisesRegex(ValueError, "file size"):
                    self.prepare()


if __name__ == "__main__":
    unittest.main()
