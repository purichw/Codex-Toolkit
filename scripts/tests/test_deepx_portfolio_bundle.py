"""Exercise the archived packer without a live CMS or client materials."""

import base64
import json
from pathlib import Path
import runpy
import tempfile
import unittest
from zipfile import ZipFile


ROOT = Path(__file__).resolve().parents[2]
PACKER = runpy.run_path(str(ROOT / "skills/deepx-portfolio-export/scripts/make_bundle.py"))
PNG = base64.b64decode(
    "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mP8/x8AAwMCAO+aL1sAAAAASUVORK5CYII="
)


class PortfolioBundleTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory(prefix="portfolio-bundle-test-")
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name).resolve()
        self.folder = self.root / "prepared"
        (self.folder / "media").mkdir(parents=True)
        self.output = self.root / "case.zip"
        self.manifest = {
            "version": 1,
            "project": {
                "id": "fixture-project",
                "title": {"th": "Fixture TH", "en": "Fixture EN"},
                "description": {"th": "Fixture TH", "en": "Fixture EN"},
                "detail": {"th": "Fixture TH", "en": "Fixture EN"},
                "imageAlt": {"th": "Fixture TH", "en": "Fixture EN"},
                "image": "media/cover.png",
                "position": "50% 50%",
                "website": "",
                "category": "web",
                "status": "prototype",
                "caseStudy": {"enabled": True},
            },
        }
        (self.folder / "media/cover.png").write_bytes(PNG)
        (self.folder / "sources.md").write_text("Synthetic test fixture only.\n")

    def pack(self):
        (self.folder / "case-study.json").write_text(json.dumps(self.manifest))
        return PACKER["make_bundle"](self.folder, self.output)

    def test_bundle_contains_only_manifest_sources_and_referenced_media(self):
        (self.folder / "media/unused.png").write_bytes(PNG)
        self.assertEqual(self.pack(), self.output)
        with ZipFile(self.output) as archive:
            self.assertEqual(set(archive.namelist()), {
                "case-study.json", "sources.md", "media/cover.png",
            })
            self.assertIsNone(archive.testzip())
            self.assertEqual(json.loads(archive.read("case-study.json")), self.manifest)
            self.assertEqual(archive.read("media/cover.png"), PNG)

    def test_existing_output_is_not_overwritten(self):
        self.output.write_bytes(b"keep existing output")
        with self.assertRaises(FileExistsError):
            self.pack()
        self.assertEqual(self.output.read_bytes(), b"keep existing output")

    def test_mismatched_update_identity_is_rejected(self):
        self.manifest["existingPortfolioUrl"] = "https://deepxworks.com/studio/portfolio/other"
        with self.assertRaisesRegex(ValueError, "project ID"):
            self.pack()

    def test_missing_bilingual_copy_is_rejected(self):
        self.manifest["project"]["title"]["en"] = " "
        with self.assertRaisesRegex(ValueError, "Thai and English"):
            self.pack()

    def test_path_traversal_is_rejected(self):
        self.manifest["project"]["image"] = "media/../../outside.png"
        with self.assertRaisesRegex(ValueError, "under media/"):
            self.pack()

    def test_missing_media_is_rejected(self):
        self.manifest["project"]["image"] = "media/missing.png"
        with self.assertRaisesRegex(ValueError, "Missing file"):
            self.pack()

    def test_invalid_image_signature_is_rejected(self):
        (self.folder / "media/cover.png").write_bytes(b"not a PNG")
        with self.assertRaisesRegex(ValueError, "Image format"):
            self.pack()

    def test_oversize_image_is_rejected(self):
        with (self.folder / "media/cover.png").open("r+b") as image:
            image.truncate(5 * PACKER["MIB"] + 1)
        with self.assertRaisesRegex(ValueError, "exceeds 5 MiB"):
            self.pack()

    def test_empty_sources_are_rejected(self):
        (self.folder / "sources.md").write_text("")
        with self.assertRaisesRegex(ValueError, "publication clearance"):
            self.pack()


if __name__ == "__main__":
    unittest.main()
