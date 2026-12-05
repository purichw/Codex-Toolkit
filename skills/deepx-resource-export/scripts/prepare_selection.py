#!/usr/bin/env python3
"""Build or check a local DeepX Resource Library selection."""

import argparse
import hashlib
import json
import re
import sys
from pathlib import Path, PurePosixPath, PureWindowsPath


CATEGORIES = {"design", "ux-qa", "engineering", "ai-research", "operations"}
EXTENSIONS = {".png", ".jpg", ".jpeg", ".webp", ".pdf", ".txt", ".md", ".json", ".mp3", ".zip"}
TEXT_LIMITS = {"title": 180, "description": 600, "project": 100, "version": 40, "attribution": 160}
REQUIRED_FIELDS = {"id", "category", "tags", "file", *TEXT_LIMITS}
RESOURCE_ID = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")
FILENAME = re.compile(r"[a-zA-Z0-9][-a-zA-Z0-9_.]{0,119}")
SHA256 = re.compile(r"[0-9a-f]{64}")
MAX_BYTES = 10 * 1024 * 1024


def reject_json_constant(_value):
    raise ValueError("JSON must use finite numbers")


def read_json(path):
    try:
        return json.loads(path.read_text(encoding="utf-8"), parse_constant=reject_json_constant)
    except ValueError as error:
        raise ValueError(f"{path.name} must contain valid UTF-8 JSON") from error


def text_field(value, name, limit):
    value = value.strip() if isinstance(value, str) else ""
    # Zod's string limits count JavaScript UTF-16 code units.
    if not value or len(value.encode("utf-16-le")) > 2 * limit:
        raise ValueError(f"{name} requires nonblank text up to {limit} characters")
    return value


def asset_path(root, value):
    if not isinstance(value, str) or not value or "\\" in value or "\x00" in value:
        raise ValueError("file requires a relative path with forward slashes")
    local = PurePosixPath(value)
    if local.is_absolute() or PureWindowsPath(value).drive or local.as_posix().startswith("..") or ".." in local.parts:
        raise ValueError("file must stay inside the packet")
    path = root
    for part in local.parts:
        path = path / part
        if path.is_symlink():
            raise ValueError("file must be a regular packet file without symlinks")
    if not local.parts or not path.is_file():
        raise ValueError("file is missing or is not a regular file")
    if not FILENAME.fullmatch(path.name):
        raise ValueError("file basename must start with a letter or digit and use up to 120 portable characters")
    if path.suffix.lower() not in EXTENSIONS:
        raise ValueError("file extension is unsupported by the Resource Library")
    return path


def prepare_resource(row, root, require_hash):
    if not isinstance(row, dict):
        raise ValueError("expected a resource object")
    missing = REQUIRED_FIELDS - row.keys()
    unexpected = row.keys() - (REQUIRED_FIELDS | {"sha256"})
    if missing or unexpected:
        details = []
        if missing:
            details.append("missing " + ", ".join(sorted(missing)))
        if unexpected:
            details.append("unsupported " + ", ".join(sorted(unexpected)))
        raise ValueError("Invalid manifest fields (" + ", ".join(details) + ")")
    resource_id = row["id"]
    if not isinstance(resource_id, str) or len(resource_id) > 100 or not RESOURCE_ID.fullmatch(resource_id):
        raise ValueError("id requires a lowercase slug up to 100 characters")
    category = row["category"]
    if not isinstance(category, str) or category not in CATEGORIES:
        raise ValueError("category must be an existing Resource Library category")
    tags = row["tags"]
    if not isinstance(tags, list) or len(tags) > 12:
        raise ValueError("tags requires an array of up to 12 tags")
    metadata = {
        field: text_field(row[field], field, limit)
        for field, limit in TEXT_LIMITS.items()
    }
    path = asset_path(root, row["file"])
    with path.open("rb") as asset:
        data = asset.read(MAX_BYTES + 1)
    if not 0 < len(data) <= MAX_BYTES:
        raise ValueError("file size must be between 1 byte and 10 MiB")
    if path.suffix.lower() == ".json":
        try:
            json.loads(data.decode("utf-8"), parse_constant=reject_json_constant)
        except ValueError as error:
            raise ValueError("JSON resource must contain valid UTF-8 JSON") from error
    digest = hashlib.sha256(data).hexdigest()
    if require_hash or "sha256" in row:
        expected = row.get("sha256")
        if not isinstance(expected, str) or not SHA256.fullmatch(expected):
            raise ValueError("sha256 requires 64 lowercase hexadecimal characters")
        if digest != expected:
            raise ValueError("SHA-256 mismatch. Review the changed file before preparing a new selection")
    return {
        "id": resource_id,
        **metadata,
        "category": category,
        "tags": [text_field(tag, "tag", 40) for tag in tags],
        "file": path.relative_to(root).as_posix(),
        "sha256": digest,
    }


def prepare_selection(source, root, require_hash):
    rows = read_json(source)
    if not isinstance(rows, list) or not rows:
        raise ValueError("selection requires a nonempty JSON array")
    prepared = []
    ids = set()
    ids_by_hash = {}
    for index, row in enumerate(rows, 1):
        try:
            resource = prepare_resource(row, root, require_hash)
            resource_id = resource["id"]
            if resource_id in ids:
                raise ValueError(f"duplicate resource ID {resource_id}")
            digest = resource["sha256"]
            if digest in ids_by_hash:
                raise ValueError(f"identical file already selected as {ids_by_hash[digest]}")
            ids.add(resource_id)
            ids_by_hash[digest] = resource_id
            prepared.append(resource)
        except (OSError, ValueError) as error:
            raise ValueError(f"Resource {index} failed validation. {error}") from error
    return prepared


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("packet", type=Path, help="folder with the files to deliver")
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--from-review", type=Path, metavar="JSON", help="reviewed local resource rows")
    mode.add_argument("--check", action="store_true", help="check the existing selection and hashes")
    args = parser.parse_args()

    root = args.packet.resolve(strict=True)
    if not root.is_dir():
        raise ValueError("packet must be a folder")
    manifest = root / "selection.json"
    if manifest.is_symlink():
        raise ValueError("selection.json must be a regular packet file")
    if args.check:
        if not manifest.is_file():
            raise ValueError("selection.json is missing or is not a regular file")
        selected = prepare_selection(manifest, root, require_hash=True)
        print(f"Verified {len(selected)} resources and their SHA-256 hashes.")
        return

    if not args.from_review.is_file():
        raise ValueError("review input must be a JSON file")
    selected = prepare_selection(args.from_review, root, require_hash=False)
    contents = json.dumps(selected, ensure_ascii=False, indent=2) + "\n"
    try:
        with manifest.open("x", encoding="utf-8") as output:
            output.write(contents)
    except FileExistsError:
        if not manifest.is_file() or manifest.read_text(encoding="utf-8") != contents:
            raise ValueError("selection.json already contains a different selection. Prepare a fresh packet") from None
    print(f"Prepared {len(selected)} resources in {manifest}")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError) as error:
        print(error, file=sys.stderr)
        sys.exit(1)
