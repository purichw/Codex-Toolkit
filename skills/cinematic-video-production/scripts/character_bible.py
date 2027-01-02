"""Locate the separate Character Bible reader, read selected cards or compare S24 to a cut.
Read-only. Never runs kit code, renders, opens referenced media, or signs off.
"""
import argparse
from fractions import Fraction
import hashlib
import json
from pathlib import Path
import re
import sys
from zipfile import BadZipFile, ZipFile

LIBRARY = "DeepXWorks-Character-Bible"
VERSION = "v1.0.0"
KIT = f"{LIBRARY}-{VERSION}"
DEFAULT_KIT = Path("Projects") / LIBRARY / VERSION
CATALOG = "05_Codex/catalog.json"
DIGEST = "cd2f89b541e9c44cccc418fd6dc6ae26bfc239e0655dd9471d11b34dd6bfcc67"
STATE = set("look_id hair accessories prop_id holder hand body_pose screen_direction "
            "eyeline emotion injury wetness dialogue_cue".split())
STATUS = {"NOT_RUN", "DRAFT", "REVIEW", "REWORK", "BLOCKED", "APPROVED", "WAIVED"}
MARKER = re.compile(r"(เฟรม|(?<![A-Za-z0-9_])(?:frame|F))\s*(\d+)", re.I)


def require(ok, why):
    if not ok:
        raise ValueError(why)


def text(v):
    return isinstance(v, str) and bool(v.strip()) and "{{" not in v


def unique(pairs):
    out = {}
    for k, v in pairs:
        require(k not in out, f"duplicate JSON key: {k}")
        out[k] = v
    return out


def read(path):
    return json.loads(path.read_text(encoding="utf-8-sig"), object_pairs_hook=unique)


def catalog(path):
    if path is None:
        path = Path.home() / DEFAULT_KIT
        require(path.is_dir(), f"missing Character Bible directory: {path}. Supply a compatible --kit.")
    if path.is_dir():
        raw = (path / CATALOG).read_bytes()
    else:
        with ZipFile(path) as z:
            entries = [e for e in z.infolist() if e.filename in (CATALOG, KIT + "/" + CATALOG)]
            require(len(entries) == 1, "expected a single v1.0.0 catalog")
            require(entries[0].file_size <= 1024 * 1024, "unexpected catalog size")
            raw = z.read(entries[0])
    require(hashlib.sha256(raw).hexdigest() == DIGEST,
            "unrecognized catalog - check the supplied version and use its own guide")
    return {c["id"]: c for c in json.loads(raw)["cards"]}


def meta(project):
    require(project.get("schema") == "dxw-character/1.0", "expected dxw-character/1.0")
    return project["meta"]


def select(cards, codes, project=None):
    groups = {}
    for code in codes:
        key = code.split("-")[0]
        require(key in cards, f"unknown sheet: {key}")
        group = groups.setdefault(key, [])
        require(code == key or code in {p["key"] for p in cards[key]["panels"]}, f"unknown panel: {code}")
        require(code not in group and key not in group and not (code == key and group),
                f"duplicate or overlapping selection: {code}")
        group.append(code)
    data = {"scope": "reference only, no generation or sign-off", "sheets": []}
    if project is not None:
        m = meta(project)
        data.update(character=m["character"], revision=m["revision"])
    for key, wanted in groups.items():
        card = cards[key]
        panels = {p["key"]: p for p in card["panels"]}
        row = {k: card[k] for k in ("id", "title", "goal", "refs", "fields", "proof")}
        row.update(default_checks=card["checks"], default_count=len(panels), views={},
                   suggested_aspect=card["ratio"], framing=card["art"], avoid=card["avoid"])
        if project is not None:
            s = project["sheets"][key]
            require(s["status"] in STATUS, f"{key}: unknown status")
            require(s["status"] != "WAIVED", f"{key}: waived, check signed scope")
            require(set(s["panels"]) == set(panels), f"{key}: panel IDs differ from catalog")
            panels = s["panels"]
            row.update(declared_status=s["status"], sheet_context=s["values"], threshold=s["threshold"])
        for pid, p in panels.items():
            if key not in wanted and pid not in wanted:
                continue
            if project is not None and p["skip"].strip():
                require(pid not in wanted, f"{pid}: omitted in project, no substitution")
                continue
            require(text(p["view"]), f"{pid}: missing view")
            row["views"][pid] = p["view"]
        require(row["views"], f"{key}: no active panels")
        if len(row["views"]) == 1:
            pid, view = next(iter(row["views"].items()))
            row["frame_line"] = f"FRAME {pid}  {view.rstrip()}   |   Suggested aspect {card['ratio']}"
        row["partial"] = len(row["views"]) != len(panels)
        if row["partial"]:
            row["scope_note"] = "Default checks cover the full sheet. Report the subset separately."
        data["sheets"].append(row)
    return data


def frames(values, name):
    require(isinstance(values, list) and all(type(x) is int for x in values),
            f"{name}: expected a list of integer frames")
    return values


def event_times(row, name, event, issues, review):
    """Only use isolated frame markers. Refer ranges and ambiguous notation to the editor."""
    require("event_frame" not in row, f"{name}: use event_frames, plural")
    markers = []
    for match in MARKER.finditer(event):
        tail = event[match.end():]
        if match[1] == "f" and re.match(r"\.\d", tail):
            continue  # f2.8 is a lens setting
        if re.match(r"[A-Za-z_]|[.,:]\d|\s*(?:[-–—]|to\b|ถึง)\s*(?:F|เฟรม)?\s*\d", tail, re.I):
            review.append(f"{name}: ambiguous timing in event text, confirm discrete event_frames")
            continue
        markers.append(int(match[2]))
    actual = frames(row.get("event_frames", markers), name)
    if not set(markers).issubset(actual):
        issues.append(f"{name}: event text and event_frames disagree")
    return actual


def layout(shots, cid, first):
    require(type(first) is int and first >= 0, "invalid first edit frame")
    require(isinstance(shots, list) and shots, "empty shot list")
    scoped = any("s24" in shot for shot in shots)
    pos, spans, expected = first, {}, {}
    for shot in shots:
        name, count = shot["name"], shot["frames"]
        require("S24" not in shot, f"{name}: use lowercase s24")
        require(text(name) and name not in spans and type(count) is int and count > 0,
                f"missing or duplicate edit name, or invalid length: {name}")
        spans[name] = [pos, pos + count - 1]
        pos += count
        members = shot["s24"] if scoped else {cid: {}}
        require(isinstance(members, dict), f"{name}: s24 must map character IDs to locks")
        if cid in members:
            lock = members[cid]
            require(isinstance(lock, dict) and set(lock) <= {"entry", "exit", "event_frames"},
                    f"{name}: invalid character lock")
            expected[name] = lock
    return spans, expected, pos - first, scoped


def compare(project, book, plan, cid, first):
    """Compare one character by shot occurrence, preserving separate story and edit orders."""
    m = meta(project)
    require(book["sheet"] == "S24" and text(cid), "expected S24 and a character ID")
    require(text(m["character"]), "missing project character")
    issues, review = [], []
    if cid != book["character_id"] or not text(m["revision"]) or book["revision"] != m["revision"]:
        issues.append("character ID or revision mismatch")
    if not re.search(r"(?<![A-Za-z0-9_-])" + re.escape(cid) + r"(?![A-Za-z0-9_-])", m["character"]):
        review.append("confirm ID against project character name")
    status = project["sheets"]["S24"]["status"]
    require(status in STATUS, "unknown S24 status")
    if status in ("WAIVED", "BLOCKED", "REWORK"):
        review.append("S24 declared " + status)
    versions = plan.get("character_revisions", {})
    require(isinstance(versions, dict), "character_revisions must map IDs to character revisions")
    if cid not in versions:
        review.append("no independent character revision in edit plan")
    elif versions[cid] != m["revision"]:
        issues.append("character revision differs from edit plan")
    fps = Fraction(str(plan["fps"]))
    require(fps > 0, "invalid edit fps")
    rates = re.findall(r"(?<![\d./])(\d+(?:[./]\d+)?)\s*fps\b", m["medium"], re.I)
    if not rates:
        review.append("confirm project fps against the cut")
    elif any(Fraction(r) != fps for r in rates):
        issues.append("project and cut fps differ")

    spans, expected, count, scoped = layout(plan["shots"], cid, first)
    if not scoped:
        review.append("assuming this character appears in every shot, no independent locks")
    rows = book["records"]
    require(isinstance(rows, list) and rows, "empty S24")
    seen, previous, order, compared = set(), None, None, 0
    for row in rows:
        name = row["shot"]
        require(text(name) and name not in seen, f"missing or duplicate story shot: {name}")
        require(row.get("exit_prev") != name, f"{name}: self-reference in exit_prev")
        if row.get("panel_or_shot_id") not in (None, name):
            review.append(f"{name}: confirm panel_or_shot_id against shot")
        if previous is None and row.get("exit_prev"):
            review.append(f"{name}: confirm predecessor outside this excerpt")
        seen.add(name)
        num = row["sequence_order"]
        require(type(num) is int and (order is None or num > order), f"{name}: invalid story order")
        order = num
        if previous is not None and row["exit_prev"] != previous["shot"]:
            issues.append(f"{name}: incorrect predecessor")
        if name not in expected:
            issues.append(f"{name}: unexpected shot for {cid}")
        lock = expected.get(name, {})
        span = frames(row["frames_in_out"], name)
        require(len(span) == 2 and span[0] <= span[1], f"{name}: invalid inclusive range")
        if span != spans.get(name):
            issues.append(f"{name}: range {span} differs from edit {spans.get(name)}")
        for side in ("entry", "exit"):
            state = row[side + "_state"]
            require(isinstance(state, dict) and all(text(state.get(k)) for k in STATE),
                    f"{name}: incomplete {side} state")
            pins = lock.get(side, {})
            require(isinstance(pins, dict) and set(pins) <= STATE and all(text(v) for v in pins.values()),
                    f"{name}: invalid {side} locks")
            for k, v in pins.items():
                compared += 1
                if state[k] != v:
                    issues.append(f"{name}: {side}.{k} differs from script lock")
        if previous:
            delta = sorted(k for k in STATE if previous["exit_state"][k] != row["entry_state"][k])
            if delta:
                dest = review if text(row.get("cut_reason")) else issues
                dest.append(f"{name}: story cut changes {', '.join(delta)}")
        event = row.get("event") or ""
        changed = any(row["entry_state"][k] != row["exit_state"][k] for k in STATE)
        if changed and not text(event):
            issues.append(f"{name}: unexplained change")
        actual = event_times(row, name, event, issues, review)
        if any(f < span[0] or f > span[1] for f in actual):
            issues.append(f"{name}: event outside shot")
        if "event_frames" in lock:
            pins = frames(lock["event_frames"], name)
            compared += len(pins)
            if pins != actual:
                issues.append(f"{name}: event timing differs from script lock")
        if event and (not actual or "event_frames" not in lock):
            review.append(f"{name}: event timing not independently confirmed")
        previous = row
    if set(expected) - seen:
        issues.append("missing shots: " + ", ".join(sorted(set(expected) - seen)))
    if not compared:
        review.append("no independent script values compared")
    return {"scope": "Data and supplied locks only. Verify meaning, evidence and performance separately.",
            "character_id": cid, "revision": book["revision"], "sheet_status": status,
            "fps": str(fps), "edit_frames": count, "character_shots": len(seen),
            "locked_values_compared": compared, "issues": issues, "review": review,
            "media_verified": False, "approved": False}


# Pin the approved standalone tools, never import or run code from a project or a brief.
HANDOFF = {
    "CharacterBible_ChatGPT.py": "d3e220d311040ad7e510ad632ed467a71cb733247be448bec106b73d92e88cf6",
    "START-CODEX-TH.md": "79d9d6c2e28e753a28c74b12fb9b926c4e0a8fd47e371de921fb5f9f486a50c2",
}


def locate_reader():
    root = Path.home() / "Projects" / LIBRARY / "Production"
    result = {"release": "3.0.0", "folder": str(root), "files": {},
              "scope": "Local handoff tools only. No project was read, imported or approved."}
    for name, expected in HANDOFF.items():
        f = root / name
        require(f.is_file() and not f.is_symlink() and f.stat().st_size <= 1024 * 1024,
                f"missing or changed local Character Bible tool: {f}")
        actual = hashlib.sha256(f.read_bytes()).hexdigest()
        require(actual == expected, f"unverified Character Bible version: {f}. Review it first.")
        result["files"][name] = {"path": str(f), "sha256": actual}
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="action", required=True)
    sub.add_parser("reader", help="verify local Character Bible paths for REQUEST and STATE")
    c = sub.add_parser("cards", help="read selected sheets or panels")
    c.add_argument("codes", nargs="+", help="e.g. S03-10 S16 T12-09")
    c.add_argument("--kit", type=Path, help=f"{VERSION} root folder or ZIP (default: ~/{DEFAULT_KIT})")
    c.add_argument("--project", type=Path, help="use this project's active views")
    q = sub.add_parser("check", help="compare one S24 in story order against a separate cut")
    q.add_argument("records", type=Path)
    q.add_argument("--project", required=True, type=Path)
    q.add_argument("--cut", required=True, type=Path, help="shots.py plan in edit order")
    q.add_argument("--id", required=True, help="expected character ID")
    q.add_argument("--first", required=True, type=int, help="edit frame number at the start of this plan")
    args = parser.parse_args()
    if args.action == "reader":
        result = locate_reader()
    elif args.action == "cards":
        result = select(catalog(args.kit), args.codes, read(args.project) if args.project else None)
    else:
        result = compare(read(args.project), read(args.records), read(args.cut), args.id, args.first)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 2 if result.get("issues") else 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (ValueError, TypeError, KeyError, OSError, ArithmeticError, BadZipFile, RuntimeError, AttributeError) as exc:
        sys.exit("character_bible: " + str(exc))
