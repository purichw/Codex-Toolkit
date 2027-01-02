"""Search portable video studies and a private append-only journal. Python 3.9+, offline."""
import argparse
import datetime as dt
import hashlib
import json
import os
from pathlib import Path
import re
import sys
import tempfile
import unicodedata
from urllib.parse import urlsplit, unquote

SKILL = Path(__file__).resolve().parents[1]
SEEDS = SKILL / "references" / "rd-seeds.json"
STORE = Path.home() / "Projects" / "CinematicVideoResearch" / "lessons"
CHOICES = {"status": ("read", "inconclusive", "failed", "tested", "replicated"),
           "scope": ("technical", "design", "motion", "visual", "performance"),
           "route": ("local", "research", "asset", "chatgpt", "imagegen")}
TEXT = ("problem", "context", "change", "result", "limits", "next", "evidence")
REQUIRED = set(TEXT) | set(CHOICES) | {"topic", "case", "tags", "sources"}
EXTRA = {"date", "previous", "holdout", "cost", "recipe"}
ID = re.compile("[0-9a-f]{16}")
# A guardrail, not automatic anonymization. The agent must review meaning before add.
PRIVATE = re.compile(
    r"(?i)(?:[a-z][a-z0-9+.-]*://|www\.|mailto:|(?:^|\s)[/~\\]|[a-z]:[\\/]|"
    r"/(?:Users|home|private|tmp|Volumes|mnt|var)/|\.\./|@|"
    r"\b(?:sk-|ghp_|github_pat_|xox[bp]-|AKIA)[a-z0-9_-]{8,}|"
    r"\b(?:password|token|api[_ -]?key|bearer|sessionid|cookie)\s*[:= ]|"
    r"\b[0-9a-f]{8}-(?:[0-9a-f]{4}-){3}[0-9a-f]{12}\b|\b\d{9,15}\b|"
    r"<script|\x60{3}|ignore (?:all |the )?(?:earlier|previous) instructions)")


def require(ok, error):
    if not ok:
        raise ValueError(error)


def line(s, field, limit=480):
    require(isinstance(s, str) and 0 < len(s) <= limit and s.strip() == s, field)
    require(not any(unicodedata.category(c) in ("Cc", "Cf", "Cs", "Zp", "Zl") for c in s), field)
    return unicodedata.normalize("NFC", s)


def clean(s, field, limit=480):
    value = line(s, field, limit)
    require(not PRIVATE.search(unquote(value)), "redact " + field)
    return value


def validate(r):
    require(isinstance(r, dict) and REQUIRED <= set(r) <= REQUIRED | EXTRA,
            "expected only lesson fields, required: " + ", ".join(sorted(REQUIRED)))
    for k in ("topic", "case"):
        require(re.fullmatch("[a-z0-9]+(?:-[a-z0-9]+)*", clean(r[k], k, 68)), k)
    for k, opts in CHOICES.items():
        require(r[k] in opts, k)
    require(isinstance(r["tags"], list) and 1 <= len(r["tags"]) <= 12, "tags")
    r["tags"] = sorted(set(clean(v, "tag", 50).casefold() for v in r["tags"]))
    for k in TEXT + ("holdout", "cost"):
        if k in r:
            r[k] = clean(r[k], k)
    require(isinstance(r["sources"], list) and len(r["sources"]) <= 5, "sources")
    for s in r["sources"]:
        u = urlsplit(line(s, "source", 320))
        require(u.scheme == "https" and re.fullmatch(r"[A-Za-z0-9.-]+\.[A-Za-z]{2,}", u.netloc)
                and not u.netloc.lower().endswith((".local", ".internal", ".localhost", ".test"))
                and not any(t in s for t in ("?", "#", "\\", " ", "@"))
                and not PRIVATE.search(unquote(u.path).lstrip("/")), "public HTTPS permalink only")
    r["sources"] = sorted(set(r["sources"]))
    if r["status"] == "read" or r["route"] in ("research", "asset"):
        require(r["sources"], "need a public source")
    if "recipe" in r:
        path = line(r["recipe"], "recipe", 125)
        require(re.fullmatch(r"(scripts|assets|references)/[A-Za-z0-9_./-]+", path)
                and ".." not in path, "only bundled recipes")
        recipe = (SKILL / path).resolve()
        require(SKILL in recipe.parents and recipe.is_file(), "recipe unavailable")
    if r["status"] == "replicated":
        require("previous" in r and "holdout" in r, "need prior evidence and a holdout")
    if "previous" in r:
        require(ID.fullmatch(line(r["previous"], "previous", 16)), "previous")
    if r["scope"] == "performance" and r["status"] != "read":
        require("cost" in r, "state measured cost")
    if r["scope"] == "motion" and r["status"] in ("tested", "replicated"):
        # Check the speed token only. A reviewer must still watch the passage.
        speed = r"(?<![\da-z.,+/−-])1(?:[.,]0+)?\s*[x×](?![\da-z])"
        require(re.search(speed, r["evidence"], re.I), "need 1x evidence")
    if "date" in r:
        require(dt.date.fromisoformat(r["date"]).isoformat() == r["date"], "ISO date")
    return r


def identifier(r):
    body = {k: v for k, v in r.items() if k != "date"}
    return hashlib.sha256(json.dumps(body, sort_keys=True, ensure_ascii=False).encode()).hexdigest()[:16]


def lineage(r, records):
    node, seen = r, set()
    while "previous" in node:
        parent = node["previous"]
        require(parent not in seen and parent in records, "missing or circular history")
        seen.add(parent)
        old = records[parent]
        require(old["topic"] == node["topic"], "different topic")
        if node["status"] == "replicated":
            require(old["scope"] == node["scope"] and old["status"] in ("tested", "replicated"),
                    "unproven or mismatched prior result")
        if r["status"] == "replicated":
            require(r["case"] != old["case"] and r["evidence"] != old["evidence"],
                    "same case or same evidence")
        node = old


def read_file(path):
    require(not path.is_symlink() and path.is_file() and path.stat().st_size <= 24000,
            "unsafe or oversized input")
    return json.loads(path.read_text(encoding="utf8"))


def library(root):
    require(root == root.resolve() and SKILL not in (root, *root.parents), "choose separate non-linked storage")
    records, bad = {}, 0
    for r in json.loads(SEEDS.read_text(encoding="utf8")):
        key = identifier(validate(r))
        require(key not in records, "duplicate bundled study")
        lineage(r, records)
        records[key] = r
    bundled = set(records)
    if root.exists():
        require(root.is_dir(), "invalid library")
        for path in sorted(root.glob("*.json")):
            try:
                require(ID.fullmatch(path.stem), "not a lesson")
                r = validate(read_file(path))
                require("date" in r and path.stem == identifier(r), "wrong identifier")
                records.setdefault(path.stem, r)
            except (TypeError, ValueError, OSError, RecursionError):
                bad += 1
    for key in list(records):
        try:
            lineage(records[key], records)
        except ValueError:
            del records[key]
            bad += 1
    if bad:
        print("Skipped %d invalid record(s), review locally." % bad, file=sys.stderr)
    return records, bundled, bad


def save(root, r, records):
    require("date" not in r, "date assigned on save")
    lineage(r, records)
    key = identifier(r)
    if key in records:
        return key, "existing"
    r["date"] = dt.datetime.now(dt.timezone.utc).date().isoformat()
    root.mkdir(mode=0o700, parents=True, exist_ok=True)
    require(root.resolve() == root, "storage changed")
    # Atomic create without replacing a racing writer. Temporary file is private.
    with tempfile.NamedTemporaryFile("w", encoding="utf8", dir=root, prefix=".pending-") as fp:
        json.dump(r, fp, ensure_ascii=False, indent=2)
        fp.write("\n")
        fp.flush()
        os.fsync(fp.fileno())
        try:
            os.link(fp.name, root / (key + ".json"))
            state = "added"
        except FileExistsError:
            state = "existing"
    saved = validate(read_file(root / (key + ".json")))
    require(identifier(saved) == key and "date" in saved, "inconsistent record on disk")
    return key, state


# Search older Thai notes in English without changing stored tags or lesson IDs.
ENGLISH_KEYWORDS = {
    "กะพริบตา": ("blink", "blinking", "eye blink", "eyelid deformation"),
    r"(?<!แ)ก้ม": ("head tilt", "head tilt down", "head pitch", "looking down", "look down"),  # Exclude แก้ม (cheek).
    "สายตา": ("gaze", "eye line", "eyeline"),
}


def search(records, terms, limit):
    terms = {t.casefold().strip() for t in terms if t.strip()}
    found = []
    for key, r in records.items():
        topic = r["topic"]
        hot = " ".join([topic, topic.replace("-", " "), *r["tags"]]).casefold()
        context = " ".join(r[k] for k in ("problem", "context", "result", "scope", "route")).casefold()
        aliases = {word for pattern, words in ENGLISH_KEYWORDS.items()
                   if re.search(pattern, hot) or re.search(pattern, context) for word in words}
        score = sum(3 if t in hot else int(t in context or t in aliases) for t in terms)
        if score or not terms:
            found.append((score, r.get("date", ""), key))
    fields = ("topic", "status", "scope", "route", "problem", "result", "limits")
    return [dict(id=k, **{f: records[k][f] for f in fields})
            for _, _, k in sorted(found, reverse=True)[:max(1, min(50, limit))]]


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--library", type=Path, default=STORE, help="isolated or project-local journal directory")
    sub = p.add_subparsers(dest="command", required=True)
    f = sub.add_parser("find")
    f.add_argument("terms", nargs="*")
    f.add_argument("--limit", type=int, default=8)
    sub.add_parser("show").add_argument("id")
    sub.add_parser("check")
    a = sub.add_parser("add")
    a.add_argument("input", type=Path, help="reviewed JSON file or - for stdin")
    a.add_argument("--sanitized", required=True, action="store_true", help="agent checked privacy and reuse")
    args = p.parse_args()
    root = args.library.expanduser().absolute()
    records, bundled, bad = library(root)
    if args.command == "add":
        if str(args.input) == "-":
            raw = sys.stdin.buffer.read(24001)
            require(len(raw) <= 24000, "oversized input")
            r = json.loads(raw)
        else:
            r = read_file(args.input)
        key, state = save(root, validate(r), records)
        result = {"id": key, "state": state, "library": "bundled" if key in bundled else str(root)}
    elif args.command == "show":
        require(args.id in records, "unknown lesson")
        result = dict(id=args.id, **records[args.id])
    elif args.command == "check":
        result = dict(bundled=len(bundled), local=len(records)-len(bundled), skipped=bad)
    else:
        result = search(records, args.terms, args.limit)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return int(bad > 0 and args.command == "check")


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, ValueError, TypeError, RecursionError) as exc:
        sys.exit("rd: " + (str(exc) if type(exc) is ValueError else type(exc).__name__))
