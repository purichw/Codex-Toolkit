"""Pack a prepared DeepX Portfolio case study for Content Studio."""

import argparse
import json
from pathlib import Path
import re
import sys
from zipfile import ZIP_DEFLATED, ZIP_STORED, ZipFile


MIB = 1024 * 1024
PROJECT_ID = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")
MEDIA_PATH = re.compile(r"media/[a-z0-9][a-z0-9_-]{0,79}\.(?:jpe?g|png|webp)")
PORTFOLIO_URL = re.compile(r"https://deepxworks\.com/studio/portfolio/([a-z0-9-]+)/?")


def file_in(folder: Path, name: str) -> Path:
    path = (folder / name).resolve()
    if not path.is_relative_to(folder) or not path.is_file():
        raise ValueError(f"Missing file in the prepared folder: {name}")
    return path


def check_image(path: Path, name: str) -> None:
    with path.open("rb") as file:
        head = file.read(12)
    if path.stat().st_size > 5 * MIB:
        raise ValueError(f"Image exceeds 5 MiB: {name}")
    signatures = {
        ".jpeg": head.startswith(b"\xff\xd8\xff"),
        ".jpg": head.startswith(b"\xff\xd8\xff"),
        ".png": head.startswith(b"\x89PNG\r\n\x1a\n"),
        ".webp": head.startswith(b"RIFF") and head[8:12] == b"WEBP",
    }
    if not signatures[Path(name).suffix]:
        raise ValueError(f"Image format does not match its path: {name}")


def make_bundle(folder: Path, output: Path | None) -> Path:
    manifest_file = file_in(folder, "case-study.json")
    sources = file_in(folder, "sources.md")
    if manifest_file.stat().st_size > 256 * 1024:
        raise ValueError("case-study.json exceeds 256 KiB")
    if not sources.stat().st_size:
        raise ValueError("Record the sources and publication clearance in sources.md")
    manifest = json.loads(manifest_file.read_text(encoding="utf-8"))
    project = manifest["project"]
    project_id = project["id"]
    if manifest["version"] != 1 or len(project_id) > 96 or not PROJECT_ID.fullmatch(project_id):
        raise ValueError("Use package version 1 and a lowercase project ID with hyphens")

    previous = manifest.get("existingPortfolioUrl")
    if previous:
        match = PORTFOLIO_URL.fullmatch(previous)
        if not match or match[1] != project_id:
            raise ValueError("The existing Portfolio URL must end with the project ID")
    for key in ("title", "description", "detail", "imageAlt"):
        if not all(project[key][language].strip() for language in ("th", "en")):
            raise ValueError(f"Provide Thai and English copy for project.{key}")
    case_study = project["caseStudy"]
    if type(case_study["enabled"]) is not bool:
        raise ValueError("Set caseStudy.enabled to true or false")

    paths = {
        project["image"],
        project.get("listing", {}).get("clientLogo", ""),
        *(row["image"] for row in case_study.get("screens", {}).get("items", [])),
    } - {""}
    media = {}
    for name in sorted(paths):
        if not MEDIA_PATH.fullmatch(name):
            raise ValueError(f"Use an image under media/ with a lowercase name: {name}")
        path = file_in(folder, name)
        check_image(path, name)
        media[name] = path
    if len(media) > 126 or (
        manifest_file.stat().st_size + sources.stat().st_size
        + sum(path.stat().st_size for path in media.values()) + 64 * 1024 > 40 * MIB
    ):
        raise ValueError("The complete ZIP must fit within 40 MiB and 128 entries")

    bundle = output or folder.with_name(f"deepx-portfolio-{project_id}.zip")
    with ZipFile(bundle, "x", compression=ZIP_DEFLATED) as archive:
        archive.write(manifest_file, "case-study.json")
        archive.write(sources, "sources.md")
        for name, path in media.items():
            archive.write(path, name, compress_type=ZIP_STORED)
    return bundle.resolve()


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    try:
        print(make_bundle(args.folder.resolve(), args.output))
        return 0
    except (KeyError, TypeError, ValueError, OSError) as exc:
        print(f"Unable to package case study: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
