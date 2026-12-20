"""Read a named ELSEWEGO handoff locally. Never execute a project or fetch a remote."""
import argparse
import csv
import hashlib
import io
import json
import re
import stat
import sys
from collections import Counter
from pathlib import Path

HOME = Path.home()
SKILL_HOME = Path(__file__).resolve().parent.parent
PLANS = None
if SKILL_HOME.parent.name == "Skill-backup":
    PLANS = SKILL_HOME.parent.parent
ROUTES = {
    "sailom": ("sailom", "SailomIsland/Sailom.html", "SailomIsland/build.mjs"),
    "bridge": ("lucerne", "LucerneArtToy/Luzern/Reuss/bridge.html",
               "LucerneArtToy/Luzern/Reuss/make.mjs"),
    "city": ("lucerne/city", "LucerneArtToy/Luzern/index.html",
             "LucerneArtToy/Luzern/build.mjs"),
}


def regular(root, rel):
    """Stay within the chosen root, declining symlinked components."""
    if Path(rel).is_absolute() or ".." in Path(rel).parts:
        raise ValueError(f"Expected a path within the project: {rel}")
    current = root
    if current.is_symlink():
        raise ValueError(f"Linked root requires review: {root}")
    for part in Path(rel).parts:
        current = current / part
        if current.is_symlink():
            raise ValueError(f"Linked path requires review: {current}")
    if not stat.S_ISREG(current.stat().st_mode):
        raise ValueError(f"Expected a regular file: {current}")
    return current


def digest(file):
    h = hashlib.sha256()
    with file.open("rb") as stream:
        for buf in iter(lambda: stream.read(256 * 1024), b""):
            h.update(buf)
    return h.hexdigest()


def route_info(root, key):
    route, exported, builder = ROUTES[key]
    site = regular(root, f"ELSEWEGO/public/{route}/index.html")
    source = regular(root, exported)
    a, b = digest(site), digest(source)
    return {"route": f"/{route}/", "site": str(site), "export": str(source),
            "producer_to_inspect": str(regular(root, builder)), "site_sha256": a,
            "export_sha256": b, "comparison": "MATCH" if a == b else "DIVERGED"}


def collection_info(root):
    index = regular(root, "ELSEWEGO/public/index.html")
    config = regular(root, "ELSEWEGO/vercel.json")
    return {"index": str(index), "output": json.loads(config.read_text(encoding="utf-8")).get("outputDirectory"),
            "scope": "Only the local collection entry and configuration were inspected"}


def cell_archive(root, world, prefix, html):
    """Check the local bytes for the ledger's latest manifest without running a build."""
    folder = root / "dist/revisions"
    if (root / "dist").is_symlink() or folder.is_symlink():
        raise ValueError("Linked revision archive requires review")
    matches = [p.name for p in folder.iterdir()
               if p.name.startswith(prefix) and re.fullmatch("[a-f0-9]{64}", p.name)]
    if not matches:
        raise FileNotFoundError(f"No local archive for manifest {prefix}")
    if len(matches) != 1:
        raise ValueError(f"Ambiguous manifest prefix {prefix}")
    revision = matches[0]
    base = f"dist/revisions/{revision}/"
    data = regular(root, base + "manifest.json").read_bytes()
    if hashlib.sha256(data).hexdigest() != revision:
        raise ValueError(f"Manifest digest differs from {revision}")
    manifest = json.loads(data)
    index, entry = manifest["index"], manifest["entry"]
    if (index["revision"], index["seed"]) != (world["revision"], world["seed"]):
        raise ValueError("Archive and current world differ")
    if not entry["digest"].startswith(html):
        raise ValueError("Archive and handoff HTML digests differ")
    for key in ("index", "full", "compact", "proxy"):
        part = entry if key == "index" else index["files"][key]
        name = "index.html" if key == "index" else f"{key}-{part['digest']}.bin"
        if key != "index" and part["path"] != name:
            raise ValueError(f"Unexpected archive path for {key}")
        file = regular(root, base + name)
        if file.stat().st_size != part["bytes"] or digest(file) != part["digest"]:
            raise ValueError(f"Size or digest mismatch for {name}")
    return {"manifest_sha256": revision, "html_sha256": entry["digest"], "seed": index["seed"]}


def p1_runs(root, rows, i, step, local):
    """Resolve A/B/C through explicit references. A flight can support several rows."""
    label, work = f"P1.{i}", f"work.P1.{i}"
    if (step["sequence"], step["phase"], step["displayId"], step["workId"]) != (
            str(i), "P1", label, work):
        raise ValueError(f"Unexpected P1 handoff at sequence {i}")
    paths = set(step["scopeRecord"].split())
    if not paths or not step["atGate"] or not step["nextWithinScope"]:
        raise ValueError(f"Missing scope or gate for {work}")
    report = regular(root, step["evidenceIndex"]).read_text(encoding="utf-8")
    pair = (r"lab ([0-9a-f]{12,64}) site ([0-9a-f]{12,64})" if i <= 2 else
            r"manifest ([0-9a-f]{12,64}) HTML ([0-9a-f]{12,64})")
    match = re.search(r"\b" + pair + r"\b", step["workRevision"])
    if not match or any(code[:12] not in report for code in match.groups()):
        raise ValueError(f"Check revision against report for {work}")
    revision = "lab-" + match[1][:12] if i <= 2 else "cells-" + match[2][:12]
    linked = set()
    records = rows(f"planning/{label}-runs.csv")
    runs = {r["id"]: r for r in records}
    if len(runs) != len(records):
        raise ValueError(f"Duplicate run ID for {work}")
    for letter in "ABC":
        obs = local[f"{label}/{letter}"]
        refs = obs["existingRunRef"].split()
        if obs["workId"] != work or obs["revision"] != revision or not refs:
            raise ValueError(f"Check work, revision and runs for {obs['localRow']}")
        paths.add(obs["evidencePath"])
        for ref in refs:
            run = runs.get(ref)
            if (not run or run["workId"] != work or run["revision"] != revision
                    or (obs["result"] == "PASS" and run["status"] != "PASS")):
                raise ValueError(f"Conflicting run {ref} for {obs['localRow']}")
            linked.add((work, ref))
            paths.add(run["evidence"])
    return linked, paths, match.groups()


def p1_info(root, world, rows):
    """Keep ledger summaries available even when private files are missing."""
    info = {"comparison": "INCOMPLETE", "ledger": "planning/P1-handoffs.csv"}
    try:
        steps = sorted(rows(info["ledger"]), key=lambda s: int(s["sequence"]))
        if len(steps) != 6:
            raise ValueError("Expected the six P1 handoffs")
        latest = steps[-1]
        info.update(latest=latest["workId"], steps=len(steps), gate=latest["atGate"],
                    nextWithinScope=latest["nextWithinScope"], revision=latest["workRevision"],
                    report=latest["evidenceIndex"], plans=latest["scopeRecord"].split(),
                    open_issues=latest["openIssues"])
        observations = rows("planning/P1-observations.csv")
        evidence = rows("planning/P1-evidence.csv")
        tests = {e["test"] for e in evidence}
        expected = [p["tests"].split() for p in rows("planning/phases.csv") if p["phase"] == "P1"]
        if len(expected) != 1 or not tests or tests != set(expected[0]):
            raise ValueError("P1 evidence and phase test IDs differ")
        counts = Counter(e["state"] for e in evidence)
        results = Counter(o["result"] for o in observations)
        if (set(counts) | set(results)) - {"PASS", "FAIL", "BLOCKED", "UNTESTED"}:
            raise ValueError("Unknown P1 evidence or observation state")
        info.update(observations=dict(results), test_ids=len(tests), evidence_subrows=dict(counts),
                    exceptions=[{k: e[k] for k in ("test", "state", "limit")}
                                for e in evidence if e["state"] != "PASS"])
        local = {o["localRow"]: o for o in observations}
        expected_rows = {f"P1.{i}/{letter}" for i in range(1, len(steps) + 1) for letter in "ABC"}
        if len(local) != len(observations) or set(local) != expected_rows:
            raise ValueError("Missing or duplicate P1 observation")
        linked = set()
        paths = set()
        for e in evidence:
            keys = e["localRows"].split()
            if not keys or not set(keys) <= local.keys():
                raise ValueError(f"Unknown observation for {e['test']}")
            paths.add(e["evidence"])
        for i, step in enumerate(steps, 1):
            refs, files, digests = p1_runs(root, rows, i, step, local)
            linked.update(refs)
            paths.update(files)
        info["linked_runs"] = len(linked)
        info["archive"] = cell_archive(root, world, *digests)
        for rel in sorted(paths):
            regular(root, rel)
        info["comparison"] = "MATCH"
    except OSError as fault:
        info["issue"] = str(fault)
    except (ValueError, KeyError, TypeError, AttributeError, csv.Error) as fault:
        info.update(comparison="DIVERGED", issue=str(fault))
    return info


def p2_links(rows, steps, info):
    """P2 revisions use the manifest prefix. A run can support more than one observation."""
    local = rows("planning/P2-observations.csv")
    obs = {o["localRow"]: o for o in local}
    expected = {f"P2.{n}/{letter}" for n in range(1, 9) for letter in "ABC"}
    if len(obs) != len(local) or set(obs) != expected:
        raise ValueError("Missing or duplicate P2 observation")
    results = Counter(o["result"] for o in local)
    if set(results) - {"PASS", "PARTIAL", "FAIL", "BLOCKED", "UNTESTED"}:
        raise ValueError("Unknown P2 observation result")
    info.update(observations=dict(results), open_rows=[o["localRow"] for o in local if o["result"] != "PASS"])
    paths, linked = set(), set()
    count = refs = 0
    for n, step in enumerate(steps, 1):
        label, work = f"P2.{n}", f"work.P2.{n}"
        if (step["sequence"], step["phase"], step["displayId"], step["workId"]) != (
                str(n + 6), "P2", label, work):
            raise ValueError(f"Unexpected P2 handoff at {label}")
        if not re.fullmatch(r"cells-[0-9a-f]{12}", step["workRevision"]):
            raise ValueError(f"Invalid revision for {work}")
        paths.update([step["scopeRecord"], step["evidenceIndex"], step["priorEvidence"]])
        records = rows(f"planning/{label}-runs.csv")
        runs = {r["id"]: r for r in records}
        if len(records) != len(runs) or any(not r["id"] or r["workId"] != work for r in records):
            raise ValueError(f"Duplicate or misplaced run in {work}")
        count += len(records)
        paths.update(r["evidence"] for r in records)
        for letter in "ABC":
            o = obs[f"{label}/{letter}"]
            keys = o["existingRunRef"].split()
            if (o["workId"] != work or o["revision"] != step["workRevision"]
                    or not keys or len(keys) != len(set(keys))):
                raise ValueError(f"Check observation {o['localRow']}")
            paths.add(o["evidencePath"])
            for key in keys:
                r = runs.get(key)
                if not r or r["revision"] != o["revision"] or r["status"] != "PASS":
                    raise ValueError(f"Conflicting {key} for {o['localRow']}")
                linked.add((work, key))
                refs += 1
    info.update(run_rows=count, references=refs, linked_runs=len(linked))
    return paths, runs


def p2_info(root, world, rows):
    """Separate written status, private proof and the isolated fan study."""
    info = {"comparison": "INCOMPLETE", "ledger": "planning/P2-handoffs.csv"}
    try:
        steps = sorted(rows(info["ledger"]), key=lambda s: int(s["sequence"]))
        if len(steps) != 8:
            raise ValueError("Expected eight P2 handoffs")
        last = steps[-1]
        info.update(latest=last["workId"], steps=len(steps), gate=last["atGate"],
                    nextWithinScope=last["nextWithinScope"], revision=last["workRevision"],
                    report=last["evidenceIndex"], plans=last["scopeRecord"].split(),
                    open_issues=last["openIssues"], owner_file="planning/P2.8-owner.csv",
                    parent_file="planning/P2.8-parent.csv", revision_file="planning/P2.8-revisions.csv")
        if last["handoff"] != last["atGate"] or not last["nextWithinScope"]:
            raise ValueError("Check the P2 gate against the handoff")
        owners = rows(info["owner_file"])
        axes = {r["axis"]: r["status"] for r in owners if r["phase"] == "P2"}
        if (len(owners) != 4 or set(axes) != {"beauty", "freedom", "reliability", "value"}
                or not all(axes.values())):
            raise ValueError("Incomplete or duplicated P2 owner records")
        info["owner_axes"] = axes
        parent = rows(info["parent_file"])
        tests = {p["test"]: p["status"] for p in parent}
        expected = [p["tests"].split() for p in rows("planning/phases.csv") if p["phase"] == "P2"]
        if (len(expected) != 1 or len(tests) != len(parent) or set(tests) != set(expected[0])
                or set(tests) != set((last["testRefs"] + " " + last["ongoingChecks"]).split())
                or not all(tests.values())):
            raise ValueError("P2 parent checks disagree with the phase or handoff")
        info["parent_checks"] = tests
        paths, runs = p2_links(rows, steps, info)
        for p in parent:
            paths.update(p["evidence"].split("|"))
        for repair in rows("planning/P2.8-audit-findings.csv"):
            if runs[repair["retest"]]["status"] != "PASS":
                raise ValueError("Missing successful audit retest")
            paths.add(repair["before"])
        # Bind a role to a specific run as both the circuit and trial use clear light.
        roles = {"entry": ("gold", "P28-AUDIT-BOARD-DESKTOP"),
                 "circuit": ("clear", "P28-AUDIT-BOARD-CLEAR"),
                 "fan_trial": ("clear", "P28-AUDIT-SEAT-FINAL")}
        records = rows(info["revision_file"])
        if len(records) != len(roles) or {r["role"] for r in records} != roles.keys():
            raise ValueError("Expected separate P2 entry, circuit and fan trial records")
        archives = info["archives"] = {}
        for row in records:
            role, mid, html = row["role"], row["manifestSHA256"], row["htmlSHA256"]
            run = runs[row["runId"]]
            if (not all(re.fullmatch("[0-9a-f]{64}", x) for x in (mid, html))
                    or (row["light"], run["id"]) != roles[role] or run["light"] != row["light"]
                    or run["revision"] != "cells-" + mid[:12] or run["status"] != "PASS"
                    or (role == "circuit" and run["revision"] != info["revision"])):
                raise ValueError(f"Check P2 study identity for {role}")
            archives[role] = {"comparison": "INCOMPLETE", "manifest_sha256": mid,
                              "html_sha256": html, "light": run["light"], "run": run["id"]}
            try:
                archives[role].update(cell_archive(root, world, mid, html), comparison="MATCH")
            except OSError as fault:
                archives[role]["issue"] = str(fault)
            except (ValueError, KeyError, TypeError, AttributeError) as fault:
                archives[role].update(comparison="DIVERGED", issue=str(fault))
                info["comparison"] = "DIVERGED"
                info.setdefault("issue", f"Check P2 archive for {role}: {fault}")
        missing = []
        for rel in sorted(paths):
            if not rel:
                raise ValueError("Empty P2 evidence path")
            try:
                regular(root, rel)
            except FileNotFoundError:
                missing.append(rel)
        info.update(files_expected=len(paths), missing_count=len(missing), missing_examples=missing[:4])
        if not missing and all(a["comparison"] == "MATCH" for a in archives.values()):
            info["comparison"] = "MATCH"
    except OSError as fault:
        info["issue"] = str(fault)
    except (ValueError, KeyError, TypeError, AttributeError, csv.Error) as fault:
        info.update(comparison="DIVERGED", issue=str(fault))
    return info


def thirdshore_info(projects):
    """Keep the P2 review, P1 flight and P0.6 reader independently inspectable."""
    root = projects / "ThirdShore"

    def read(rel):
        return regular(root, rel).read_text(encoding="utf-8-sig")

    def rows(rel):
        return list(csv.DictReader(io.StringIO(read(rel)), strict=True))

    world = json.loads(read("content/world/world.json"))
    experience = json.loads(read("content/world/experience.json"))
    if world["revision"] != experience["worldRevision"]:
        raise ValueError("Mixed world and experience revisions")
    phases = rows("planning/P0-steps.csv")
    states = {p["step"]: p["phaseState"] for p in phases}
    if len(states) != len(phases) or not states.get("P0.6"):
        raise ValueError("Check ThirdShore phase records before resuming")
    decisions = rows("planning/P0.6-owner.csv")
    axes = {r["axis"]: r["status"] for r in decisions if r["phase"] == "P0"}
    if (len(decisions) != 4 or set(axes) != {"beauty", "freedom", "reliability", "value"}
            or not all(axes.values())):
        raise ValueError("Incomplete or duplicated P0 owner records")
    evidence = rows("planning/P0.6-evidence.csv")
    codes = {r["id"] for r in evidence}
    expected = next((p["tests"].split() for p in rows("planning/phases.csv")
                     if p["phase"] == "P0"), [])
    if not expected or codes != set(expected):
        raise ValueError("P0 evidence does not cover the recorded test IDs")
    if any(r["state"] not in {"PASS", "FAIL", "BLOCKED", "UNTESTED"} for r in evidence):
        raise ValueError("Unsupported P0 evidence state")
    guides = ["AGENTS.md", "HANDOFF.md", "README.md", "planning/P0-steps.csv",
              "planning/P0.6-audit-results.th.md", "planning/P0.6-owner.csv",
              "planning/P0.6-evidence.csv", "qa/Creative.md"]
    output = {"project": str(root), "world": world["revision"],
              "p2": p2_info(root, world, rows),
              "p1": p1_info(root, world, rows),
              "guides": [str(regular(root, p)) for p in guides],
              "p0_steps": states, "p0_owner_axes": axes, "p0_test_ids": len(codes),
              "evidence_subrows": dict(Counter(r["state"] for r in evidence)),
              "failed_or_blocked": [{k: r[k] for k in ("id", "state", "scope", "limit")}
                                    for r in evidence if r["state"] in {"FAIL", "BLOCKED"}],
              "scope": "Local records only. Owner authority, Git and deployment need separate evidence."}

    base = "qa/evidence/p0.6/"
    reader = base + "audit/index.html"
    viewer = base + "rollback/site.html"
    media = rows("authoring/P0.6-media.csv")
    files = {r["file"]: r["sha256"] for r in media}
    if viewer not in files or len(files) != len(media):
        raise ValueError("Missing pinned site or duplicated review file")
    for rel in files:
        if not rel.startswith("qa/evidence/") or ".." in Path(rel).parts:
            raise ValueError("Review media must stay in project evidence")
    try:
        report = json.loads(read(base + "audit/review.json"))
        checked = json.loads(read(base + "auditScope/data-check.json"))
        for export in ["runs.csv", "device-runs.csv"]:
            regular(root, base + "audit/" + export)
        for rel in files:
            regular(root, rel)
        actual_site = digest(regular(root, viewer))
        actual_reader = digest(regular(root, reader))
    except FileNotFoundError as fault:
        output.update(comparison="INCOMPLETE", missing=str(fault.filename))
        return output
    if (actual_site != files[viewer] or actual_site != report["site"]
            or actual_reader != checked["reader"] or len(media) != checked["media"]):
        output.update(comparison="DIVERGED")
        return output
    output.update(comparison="MATCH", reader=str(root / reader), pinned_site=str(root / viewer),
                  reader_sha256=actual_reader, pinned_site_sha256=actual_site,
                  media_files_present=len(media))
    return output


def planning_info(root):
    edition = root / "Blueprint-v2"
    pack = "Blueprint-v2/Third-Shore-V2/"
    keys = ["05-data/world.json", "05-data/experience.json", "07-qa/Acceptance.csv",
            "06-production/P0-steps.csv", "08-decisions/A-Owner.th.md"]
    manifest = regular(root, pack + "SHA256SUMS.txt")
    entries = dict(reversed(line.split("  ", 1)) for line in manifest.read_text(encoding="utf-8").splitlines() if line)
    data = {}
    for key in keys:
        raw = regular(root, pack + key).read_bytes()
        if hashlib.sha256(raw).hexdigest() != entries.get(key):
            raise ValueError(f"Source differs from its local manifest: {key}")
        data[key] = raw.decode("utf-8-sig")
    world, experience = (json.loads(data[k]) for k in keys[:2])
    if world["revision"] != experience["worldRevision"]:
        raise ValueError("Mixed world and experience revisions")
    qa, steps = (list(csv.DictReader(io.StringIO(data[k]))) for k in keys[2:4])
    guide = ["AGENTS.md", "Blueprint-v2/00-READ-ME.th.md", "Blueprint-v2/Third-Shore-V2-Addendum.th.md",
             "Blueprint-v2/Engineering-Review/README.th.md", "Blueprint-v2/Engineering-Review/P0-Fieldbook.th.md",
             "Blueprint-v2/Engineering-Review/Coverage.csv"]
    reader = edition / "Engineering-Review/Third-Shore-Engineering.th.html"
    return {"edition": str(edition), "guides": [str(regular(root, p)) for p in guide],
            "offline_reader": str(reader) if reader.is_file() and not reader.is_symlink() else None,
            "baseline": world["revision"], "home": experience["home"],
            "files_checked_against_local_manifest": keys,
            "archived_steps": {s["step"]: s["phaseState"] for s in steps},
            "archived_acceptance": dict(Counter(item["status"] for item in qa)),
            "scope": "Planning snapshot only. Check the current user mandate and any later project evidence."}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("scope", choices=("thirdshore", "plan", "collection", *ROUTES))
    parser.add_argument("--plans", type=Path, default=PLANS, help="Known Third-Shore-Planning root")
    parser.add_argument("--projects", type=Path, default=HOME / "Projects", help="Known parent of the projects")
    opts = parser.parse_args()
    if opts.scope == "plan" and opts.plans is None:
        parser.error("plan requires --plans PATH to the Third-Shore-Planning folder")
    try:
        if opts.scope == "thirdshore":
            output = thirdshore_info(opts.projects)
        elif opts.scope == "plan":
            output = planning_info(opts.plans)
        elif opts.scope == "collection":
            output = collection_info(opts.projects)
        else:
            output = route_info(opts.projects, opts.scope)
        print(json.dumps(output, ensure_ascii=False, indent=2))
        checks = {output.get("comparison"), output.get("p1", {}).get("comparison"),
                  output.get("p2", {}).get("comparison")}
        return 1 if "DIVERGED" in checks else 2 if "INCOMPLETE" in checks else 0
    except (OSError, ValueError, KeyError, TypeError, csv.Error) as fault:
        print(f"Cannot establish local context: {fault}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
