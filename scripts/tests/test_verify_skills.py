"""Regression tests for archive links, script launch modes and scan boundaries."""

import os
from pathlib import Path
import re
import runpy
import tempfile
import unittest


VERIFIER = runpy.run_path(str(Path(__file__).resolve().parents[1] / "verify_skills.py"))


class MarkdownScopeTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory(prefix="skill-verifier-test-")
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)

    def add(self, path, text):
        target = self.root / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text, encoding="utf-8")
        return target

    def test_only_root_exports_are_excluded_from_link_scan(self):
        paths = ["README.md", "docs/guide.md", "skills/example/SKILL.md",
                 ".agents/skills/native/SKILL.md", "skills/example/exports/notes.md"]
        for path in paths + ["exports/checkpoint/skills/example/SKILL.md", ".git/notes.md"]:
            self.add(path, "[missing](missing.md)\n")
        reporter = VERIFIER["Reporter"]()
        VERIFIER["verify_markdown_links"](self.root, reporter)
        self.assertEqual(len(reporter.errors), len(paths))
        scanned = {p.relative_to(self.root).as_posix() for p in VERIFIER["iter_markdown_files"](self.root)}
        self.assertEqual(scanned, set(paths))

    def test_links_from_maintained_docs_into_exports_are_still_checked(self):
        self.add("README.md", "[missing](exports/missing.md)\n")
        reporter = VERIFIER["Reporter"]()
        VERIFIER["verify_markdown_links"](self.root, reporter)
        self.assertEqual(len(reporter.errors), 1)

    def test_angle_wrapped_relative_paths_with_spaces_and_fragments(self):
        self.add("docs/My Guide.md", "# Guide\n")
        self.add("README.md", "[guide](<docs/My Guide.md#guide>)\n")
        reporter = VERIFIER["Reporter"]()
        VERIFIER["verify_markdown_links"](self.root, reporter)
        self.assertEqual(reporter.errors, [])
        self.assertEqual(reporter.warnings, [])

    def test_missing_angle_wrapped_path_is_still_an_error(self):
        self.add("README.md", "[missing](<docs/Missing Guide.md>)\n")
        reporter = VERIFIER["Reporter"]()
        VERIFIER["verify_markdown_links"](self.root, reporter)
        self.assertEqual(len(reporter.errors), 1)
        self.assertEqual(reporter.warnings, [])

    def test_angle_wrapped_external_path_is_an_outside_repo_warning(self):
        target = self.root.parent / "External Project" / "README.md"
        self.add("README.md", f"[project](<{target}>)\n")
        reporter = VERIFIER["Reporter"]()
        VERIFIER["verify_markdown_links"](self.root, reporter)
        self.assertEqual(reporter.errors, [])
        self.assertEqual(len(reporter.warnings), 1)
        self.assertIn("link points outside repo", reporter.warnings[0])

    def test_exports_remain_in_secret_and_bundled_path_scans(self):
        self.add("exports/example.txt", "-----BEGIN " + "PRIVATE KEY-----\n")
        self.add("exports/plugins/cache/example.txt", "fixture\n")
        reporter = VERIFIER["Reporter"]()
        VERIFIER["verify_high_confidence_secrets"](self.root, reporter)
        VERIFIER["verify_no_bundled_skill_paths"](self.root, reporter)
        self.assertTrue(any("secret pattern" in error for error in reporter.errors))
        self.assertTrue(any("bundled/system" in error for error in reporter.errors))


class ProjectReferenceTests(unittest.TestCase):
    def test_project_paths_are_portable_and_retain_document_anchors(self):
        skills = Path(__file__).resolve().parents[2] / "skills"
        references = {
            "covermate-design-spec/SKILL.md": ["docs/covermate-website-full-design-spec.md"],
            "covermate-design-spec/references/current-design-spec.md": [
                "docs/HANDOFF.md#latest-pickup",
                "docs/CMS_CONTENT_OWNERSHIP.md#faq-collection-editing",
                "exports/poster-v36/README.md",
                "src/visitor/home.css", "src/visitor/runtime.js", "src/visitor/editor-history.js",
            ],
            "glenonchy-website-design/SKILL.md": [
                "docs/website/DESIGN_CONTRACT.md", "docs/website/README.md",
            ],
            "glenonchy-website-new-chat/SKILL.md": [
                "docs/website/NEW_CHAT.md", "docs/website/DESIGN_CONTRACT.md",
                "docs/website/README.md",
            ],
            "numchok-fitness-new-chat/SKILL.md": ["README.md", "docs/release.md"],
        }
        for path, targets in references.items():
            with self.subTest(path=path):
                text = (skills / path).read_text(encoding="utf-8")
                self.assertIsNone(re.search(r"/(?:Users|home)/[^/\s]+/", text))
                for target in targets:
                    self.assertTrue(f"`{target}`" in text, f"missing reference: {target}")


@unittest.skipUnless(os.name == "posix", "requires POSIX executable bits")
class PythonHelperTests(unittest.TestCase):
    def verify(self, source, mode):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            script = root / "skills/example/scripts/tool.py"
            script.parent.mkdir(parents=True)
            script.write_text(source, encoding="utf-8")
            script.chmod(mode)
            reporter = VERIFIER["Reporter"]()
            VERIFIER["verify_python_scripts"](root, reporter)
            return reporter

    def test_direct_and_interpreter_only_helpers(self):
        for source, mode in [
            ("#!/usr/bin/env python3\npass\n", 0o755),
            ("#!/usr/bin/python3.12\npass\n", 0o755),
            ("pass\n", 0o644),
        ]:
            with self.subTest(mode=mode):
                result = self.verify(source, mode)
                self.assertEqual(result.errors, [])
                self.assertEqual(result.warnings, [])

    def test_direct_helper_without_execute_permission(self):
        result = self.verify("#!/usr/bin/env python3\npass\n", 0o644)
        self.assertEqual(len(result.warnings), 1)
        self.assertIn("not executable", result.warnings[0])

    def test_empty_or_non_python_shebang(self):
        for line in ("#!", "#!/bin/sh", "#!/usr/bin/env python2"):
            with self.subTest(line=line):
                result = self.verify(line + "\npass\n", 0o755)
                self.assertEqual(len(result.warnings), 1)
                self.assertIn("Python 3 shebang", result.warnings[0])

    def test_executable_without_shebang(self):
        result = self.verify("pass\n", 0o755)
        self.assertEqual(len(result.warnings), 1)
        self.assertIn("shebang", result.warnings[0])

    def test_interpreter_only_helper_still_requires_valid_python(self):
        result = self.verify("def broken(:\n", 0o644)
        self.assertEqual(len(result.errors), 1)
        self.assertIn("syntax check failed", result.errors[0])


if __name__ == "__main__":
    unittest.main()
