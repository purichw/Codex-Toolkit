"""Read a named ELSEWEGO handoff locally. Never execute a project or fetch a remote."""
import argparse
import csv
import gzip
import hashlib
import io
import json
import re
import stat
import sys
import zlib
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


def report_section(body, letter, anchor, refs):
    """P3.6 puts anchors below headings. Other reports put them above."""
    tag = f'<a id="{anchor}"></a>'
    heading = r"^## " + letter + r"\b[^\n]*"
    adjacent = re.escape(tag) + r"\s*" + heading + "|" + heading + r"\s*" + re.escape(tag)
    if body.count(f'id="{anchor}"') != 1 or not re.search(adjacent, body, re.M):
        return False
    section = re.search(heading + r".*?(?=^## [ABC]\b|\Z)", body, re.M | re.S)
    # Runs can span sections (P31-GRAZE). At least one must identify this section.
    runs = [re.compile(r"(?<![\w-])" + re.escape(ref) + r"(?![\w-])") for ref in refs]
    return all(run.search(body) for run in runs) and any(run.search(section.group()) for run in runs)


def report_phase(root, rows, phase, offset, total, previous, following):
    """P3 and P4 cite report sections. They have no per-step run table."""
    info = {"comparison": "INCOMPLETE", "ledger": f"planning/{phase}-handoffs.csv",
            "observation_file": f"planning/{phase}-observations.csv"}
    try:
        steps = sorted(rows(info["ledger"]), key=lambda s: int(s["sequence"]))
        if not steps or len(steps) > total or (phase == "P3" and len(steps) != total):
            raise ValueError(f"Check {phase} step count")
        for n, step in enumerate(steps, 1):
            label = f"{phase}.{n}"
            expected = {"sequence": str(offset+n), "phase": phase, "workId": "work."+label,
                        "displayId": label, "card": f"{phase}/{n:02d}.en.md",
                        "previous": previous if n == 1 else f"work.{phase}.{n-1}",
                        "next": following if n == total else f"work.{phase}.{n+1}"}
            if any(step[k] != v for k, v in expected.items()):
                raise ValueError(f"Out of sequence or inconsistent handoff for {label}")
            # Preserve the recorded stops. A link to the next card grants no scope.
            gate = "TECHNICAL_EXIT" if n == total else "HANDOFF"
            if step["atGate"] != gate or step["nextWithinScope"] != "STOP":
                raise ValueError(f"Check recorded scope for {label}")
            if (not re.fullmatch(r"cells-[0-9a-f]{12}", step["workRevision"])
                    or not step["atGate"] or step["atGate"] != step["handoff"]
                    or not step["nextWithinScope"] or not step["scopeRecord"]):
                raise ValueError(f"Check revision, plan and gate for {label}")
        last = steps[-1]
        info.update(latest=last["workId"], sequence=int(last["sequence"]), steps=len(steps),
                    revision=last["workRevision"], report=last["evidenceIndex"],
                    prior_revision=last["priorRevision"], prior_report=last["priorEvidence"],
                    plans=last["scopeRecord"].split(), gate=last["atGate"],
                    nextWithinScope=last["nextWithinScope"], next_card=last["next"],
                    open_issues=last["openIssues"], parent_tests=last["testRefs"].split())
        items = rows(info["observation_file"])
        local = {o["localRow"]: o for o in items}
        keys = {s["displayId"]+"/"+letter for s in steps for letter in "ABC"}
        if len(items) != len(local) or set(local) != keys:
            raise ValueError(f"Missing or duplicate {phase} observation")
        counts = Counter(o["result"] for o in items)
        if set(counts) - {"PASS", "PARTIAL", "FAIL", "BLOCKED", "UNTESTED"}:
            raise ValueError(f"Unknown {phase} observation state")
        info.update(observations=dict(counts), open_rows=[o["localRow"] for o in items
                                                         if o["result"] != "PASS"])
        missing = set()
        for step in steps:
            for path in [step["priorEvidence"], *step["scopeRecord"].split()]:
                try:
                    regular(root, path)
                except FileNotFoundError:
                    missing.add(path)
            report = step["evidenceIndex"]
            try:
                body = regular(root, report).read_text(encoding="utf-8")
            except FileNotFoundError:
                missing.add(report)
                body = None
            if body is not None and step["workRevision"][6:] not in body:
                raise ValueError(f"Revision not found in {report}")
            for letter in "ABC":
                item = local[step["displayId"]+"/"+letter]
                path, _, anchor = item["evidencePath"].partition("#")
                refs = item["existingRunRef"].split()
                if (item["workId"] != step["workId"] or item["revision"] != step["workRevision"]
                        or item["stepTestContext"] != step["testRefs"]
                        or item["ongoingChecks"] != step["ongoingChecks"]
                        or not refs or len(set(refs)) != len(refs) or path != report or not anchor):
                    raise ValueError(f"Conflicting observation {item['localRow']}")
                if body is not None and not report_section(body, letter, anchor, refs):
                    raise ValueError(f"Check section and run references for {item['localRow']}")
        if missing:
            info["missing"] = sorted(missing)
        else:
            info["comparison"] = "MATCH"
    except OSError as fault:
        info["issue"] = str(fault)
    except (ValueError, KeyError, TypeError, AttributeError, csv.Error) as fault:
        info.update(comparison="DIVERGED", issue=str(fault))
    return info


def phase_index(root, p4, path):
    """Compare the captured P4 summary with the two independent ledgers by row ID."""
    def rows(rel):
        with regular(root, rel).open(encoding="utf-8-sig", newline="") as f:
            return list(csv.DictReader(f, strict=True))

    steps = {s["workId"]: s for s in rows(p4["ledger"])}
    expected = {}
    for o in rows(p4["observation_file"]):
        step = steps[o["workId"]]
        expected[o["localRow"]] = dict(row=o["localRow"], step=step["sequence"],
            revision=o["revision"], status=o["result"], run=o["existingRunRef"],
            evidence=o["evidencePath"], issue=o["defectRef"], parent=o["regressionContext"],
            gate=step["atGate"], nextWithinScope=step["nextWithinScope"])
    captured = rows(path)
    if (len(captured) != len(expected) or len(expected) != 3 * len(steps)
            or {r["row"]: r for r in captured} != expected):
        raise ValueError("Captured P4 rows differ from the handoff or observation ledger")
    return len(captured)


def review_builds(root, world, p3, p4):
    """Check the local build and its comparisons without rebuilding or contacting production."""
    info = {k: p4[k] for k in ("latest", "sequence", "gate", "nextWithinScope", "next_card",
                              "ledger", "report", "revision", "open_issues") if k in p4}
    info.update(comparison="INCOMPLETE", index="planning/review-builds.json")
    if "latest" not in p4 or "latest" not in p3:
        info.update(issue="Inspect the P3 and P4 ledgers. No older phase was substituted.")
        return info

    def record(rel):
        return json.loads(regular(root, rel).read_text(encoding="utf-8"))

    def check_site(build, refs, archived=False):
        site, cells = record(refs["site"]), record(refs["cells"])
        if (site["out"] != "dist/site/index.html" or site["sha256"] != build["siteSHA256"]
                or cells["id"] != build["manifestSHA256"] or cells["html"] != build["htmlSHA256"]):
            raise ValueError(f"Site or cell metadata mismatch in {refs['site']}")
        path = Path(refs["site"]).parent / site["out"] if archived else site["out"]
        file = regular(root, path)
        if file.stat().st_size != site["bytes"] or digest(file) != site["sha256"]:
            raise ValueError(f"Site bytes differ from the pinned review in {path}")

    try:
        index = record(info["index"])
        if index["world"] != {k: world[k] for k in ("worldId", "schemaVersion", "revision", "seed")}:
            raise ValueError("Review index refers to another world")
        builds = {key: index[key] for key in ("baseline", "first", "current")}
        current = builds["current"]
        if p4["latest"] == "work.P4.1":
            prior = "site-" + builds["baseline"]["siteSHA256"][:12] + " / " + p3["revision"]
            if p4["prior_report"] != p3["report"] or p4["prior_revision"] != prior:
                raise ValueError("P4.1 does not refer to the audited P3.10 baseline")
        for role, build in builds.items():
            source = p3 if role == "baseline" else p4
            if (build["workId"] != source["latest"]
                    or any(not re.fullmatch("[0-9a-f]{64}", build[k])
                           for k in ("siteSHA256", "manifestSHA256", "htmlSHA256"))
                    or (role != "first" and (build["report"] != source["report"] or
                        "cells-"+build["manifestSHA256"][:12] != source["revision"]))):
                raise ValueError(f"Check {role} against the phase ledger")
            body = regular(root, build["report"]).read_text(encoding="utf-8")
            if not all(build[k][:12] in body for k in ("siteSHA256", "manifestSHA256")):
                raise ValueError(f"Build identity missing in {build['report']}")
        refs = index["evidence"]
        info.update(builds=builds, evidence=refs)
        if p4["latest"] == "work.P4.8":
            previous = index["previous"]
            handoff = record(previous["index"])
            prior = "site-" + previous["siteSHA256"][:12] + " / cells-" + previous["manifestSHA256"][:12]
            hashes = ("siteSHA256", "manifestSHA256", "htmlSHA256")
            if (previous["workId"] != p4["latest"] or previous["report"] != p4["prior_report"]
                    or prior != p4["prior_revision"] or handoff["world"] != index["world"]
                    or any(handoff[k] != builds[k] for k in ("baseline", "first"))
                    or any(previous[k] != handoff["current"][k] for k in ("workId", "report", *hashes))
                    or any(previous[k] != handoff["evidence"][k] for k in ("site", "cells"))
                    or any(builds["first"][k] != handoff["previous"][k] for k in hashes)):
                raise ValueError("P4.8 control or previous build differs from the original handoff")
            builds["previous"] = previous
            info["phase_rows"] = phase_index(root, p4, refs["phase"])
            check_site(previous, previous, archived=True)
            check_site(current, refs, archived=True)
        if len({b["manifestSHA256"] for b in builds.values()}) != len(builds):
            raise ValueError("Distinct review manifests expected")
        for build in builds.values():
            cell_archive(root, world, build["manifestSHA256"], build["htmlSHA256"])
        check_site(current, refs)
        if p4["latest"] == "work.P4.1":
            check_section_evidence(record, refs, builds, world)
        info["comparison"] = "MATCH"
    except OSError as fault:
        info["issue"] = str(fault)
    except (ValueError, KeyError, TypeError, AttributeError, csv.Error) as fault:
        info.update(comparison="DIVERGED", issue=str(fault))
    return info


def check_section_evidence(record, refs, builds, world):
    """Match the two P4.1 comparison indexes, without claiming a visual replay."""
    expected = {(tier, view) for tier in ("d", "m")
                for view in ("bend", "beyond", "vault", "underside", "cape", "return")}
    pairs = []
    for key, before in (("frames", "first"), ("fromBaseline", "baseline")):
        frames = record(refs[key])
        hashes = {(f["tier"], f["name"]): f["sha256"] for f in frames}
        if (len(frames) != len(expected) or set(hashes) != expected
                or any(f["prior"] != builds[before]["manifestSHA256"]
                       or f["current"] != builds["current"]["manifestSHA256"]
                       or not re.fullmatch("[0-9a-f]{64}", f["sha256"]) for f in frames)):
            raise ValueError(f"Check capture pairs in {refs[key]}")
        pairs.append(hashes)
    if pairs[0] != pairs[1]:
        raise ValueError("Two comparison indexes refer to different current frames")
    survey = record(refs["survey"])
    turn = survey["turnBack"]
    if ((survey["world"], survey["revision"], survey["seed"]) !=
            (world["worldId"], world["revision"], world["seed"])
            or [len(survey["path"]), len(turn["path"]), len(turn["outward"]), len(turn["home"])]
            != [41, 41, 36, 36]):
        raise ValueError("Check P4.1 survey revision and trace counts")


# The coast and the island share a repository name. Never pick a sibling
# from its remote URL or use an archive as a fallback for a missing checkout.
ARCHIVES = {
    "reborn": ("ThirdShore-Reborn", "README.md", "sky-island/review/HERON-RESULTS.md",
               "sky-island/review/target-front.png", "sky-island/review/target-west.png"),
    "refinement-web": ("ThirdShore-Refinement-Web", "AGENTS.md", "README.md",
                       "planning/release-r4.th.md", "planning/recovery.th.md"),
    "blender-poc": ("ThirdShore-Blender-POC", "README.th.md", "REALISM.th.md"),
}


def archive_info(projects, scope):
    folder, *paths = ARCHIVES[scope]
    root = projects / folder
    return {"root": str(root), "guides": [str(regular(root, p)) for p in paths],
            "scope": "Historical R&D paths only. Linked media may have been retired."}


def verified_bytes(path, expected, packed):
    """Read bounded chunks, never expand gzip files onto the owner's disk."""
    length, checksum = expected["bytes"], expected["sha256"]
    if type(length) is not int or length <= 0 or not re.fullmatch("[a-f0-9]{64}", str(checksum)):
        raise ValueError(f"Invalid manifest entry for {path.name}")
    h = hashlib.sha256()
    try:
        with (gzip.open(path, "rb") if packed else path.open("rb")) as stream:
            remaining = length
            while remaining:
                block = stream.read(min(remaining, 256 * 1024))
                if not block:
                    return False
                remaining -= len(block)
                h.update(block)
            return not stream.read(1) and h.hexdigest() == checksum
    except (gzip.BadGzipFile, EOFError, zlib.error):
        return False


def meridian_info(projects):
    """Check only the active island, even when old projects are still present."""
    root = projects / "ThirdShore-Meridian"
    result = {"role": "active-island", "name": "The Meridian", "root": str(root),
              "project": str(root), "comparison": "INCOMPLETE",
              "scope": "Local guides, package identity, delivery settings and input checksums only. "
                       "Verify Git, build, visual review and production separately.",
              "archive_scope": "p-series reads the retired coast and its historical ledgers."}
    guides = ("AGENTS.md", "HANDOFF.md", "README.md", "planning/launch.th.md",
              "source/ART.md", "source/SKY.md")
    packed = {"shore.glb", "drift.rg.bin"}
    names = packed | {"rill.json", "rock_face_disp_1k.jpg", "cliff_side_disp_1k.jpg",
                      "cliff_side_diff_1k.jpg", "vesper.png", "aerial.png",
                      "firmament.png", "afterglow.png"}
    missing, different, expanded = [], [], []

    def read_json(name):
        data = json.loads(regular(root, name).read_text(encoding="utf-8"))
        if not isinstance(data, dict):
            raise ValueError(f"Expected a JSON object at {name}")
        return data

    def locate(name, optional=False):
        try:
            return regular(root, name)
        except FileNotFoundError:
            if not optional:
                missing.append(name)
            return None

    try:
        if any(parent.is_symlink() for parent in (projects, *projects.parents)):
            raise ValueError(f"Linked projects path requires review: {projects}")
        package = read_json("package.json")
        if package.get("name") != "third-shore-sky-island" or package.get("private") is not True:
            return dict(result, comparison="DIVERGED", different=["package.json identity"])
        result["guides"] = [str(p) for name in guides if (p := locate(name))]
        for name in ("web/main.js", "web/index.html", "tools/assets.mjs", "tools/build.mjs",
                     "tools/serve.mjs", "tools/live.mjs", "checks/site.mjs", "package-lock.json"):
            locate(name)
        config = read_json("vercel.json")
        for field, expected in (("buildCommand", "npm run verify"), ("outputDirectory", "dist/site")):
            if config.get(field) != expected:
                different.append(f"vercel.json {field}")
        manifest = read_json("source/heron.json")
        assets = manifest.get("assets")
        if not isinstance(assets, dict) or set(assets) != names:
            return dict(result, comparison="DIVERGED", different=["source/heron.json asset names"])
        matched = 0
        for name in sorted(names):
            path = "web/assets/" + name
            source = locate(path + ".gz" if name in packed else path)
            if source:
                if verified_bytes(source, assets[name], name in packed):
                    matched += 1
                else:
                    different.append(str(source.relative_to(root)))
            if name in packed and (raw := locate(path, optional=True)):
                expanded.append(name)
                if not verified_bytes(raw, assets[name], False):
                    different.append(path)
        still = locate("web/fallback.png")
        if still and digest(still) != manifest["fallback"]:
            different.append("web/fallback.png")
        master = locate("source/shore.blend", optional=True)
        result.update(assets_matching=matched, expanded_present=expanded,
                      master_sha256=digest(master) if master else None)
    except (OSError, ValueError, TypeError, KeyError) as exc:
        missing.append(str(exc))
    return dict(result, different=different, missing_or_unreadable=missing,
                comparison="DIVERGED" if different else "INCOMPLETE" if missing else "MATCH")


def p_series_info(projects):
    """Inspect historical coast records only when selected explicitly."""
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
    p3 = report_phase(root, rows, "P3", 14, 10, "work.P2.8", "work.P4.1")
    p4 = report_phase(root, rows, "P4", 24, 8, "work.P3.10", "work.P5.1")
    current = review_builds(root, world, p3, p4)
    if p4["comparison"] != "MATCH":
        current["ledger_issue"] = p4.get("issue") or p4.get("missing")
    if "DIVERGED" in (p4["comparison"], current["comparison"]):
        current["comparison"] = "DIVERGED"
    elif p4["comparison"] != "MATCH":
        current["comparison"] = "INCOMPLETE"
    output = {"project": str(root), "world": world["revision"],
              "current": current, "p4": p4, "p3": p3,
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


def refinement_info(projects):
    """Read only the nominated local checkpoint. Never infer a winner by sort order."""
    root = projects / "ThirdShore-Refinement"
    missing, changed, checked = [], [], []

    def check(rel, expected):
        try:
            file = regular(root, rel)
            value = digest(file)
        except (OSError, ValueError) as fault:
            missing.append(f"{rel} ({fault})")
            return False
        if not expected or value != expected:
            changed.append(rel)
            return False
        checked.append(rel)
        return True

    def register(rel, expected):
        if not check(rel, expected):
            return {}
        lines = regular(root, rel).read_text(encoding="utf-8").splitlines()
        return {name: sha for sha, name in (line.split("  ", 1) for line in lines)}

    docs = register("planning/handoff/current.sha256",
                    "d31491c158c7ce4de338a95431c5f20cc02f58d60c6c8a2651d2865347406169")
    for name, sha in docs.items():
        check(name, sha)
    history = register("planning/handoff/history.sha256",
                       "81e7095c64e0e2be814b72d3f47aac7d2ff502ca3f9412f5a33818ef1eac0b09")
    groups = {
        "candidate": ("R2-fix", "R2-fix/build-03", "planning/R2-repair-results.th.md"),
        "control": ("R2.7", "R2.7/build-04", "planning/R2.7-results.th.md"),
        "earlier": ("R1.8/fix-summary-07", "R1.8/fix-build-07", "planning/R1.8-fix-results.th.md"),
    }
    builds = {}
    for role, (group, folder, report) in groups.items():
        ledger = f"evidence/{group}/files.sha256"
        entries = register(ledger, history[ledger]) if history else {}
        if not entries:
            continue
        page = f"evidence/{folder}/index.html"
        paths = [page, report]
        if role == "candidate":
            paths += ["evidence/R2-fix/lock-03.sha256", "evidence/R2-fix/results/checks.json",
                      "planning/R2-repair.th.md"]
            paths += [f"evidence/{folder}/{part}" for part in ("build.json", "recipe.json", "placements.json")]
        verified = [check(name, entries.get(name)) for name in paths]
        builds[role] = {"folder": folder, "page": str(root / page), "report": str(root / report),
                        "expected_sha256": entries.get(page), "verified": all(verified)}

    # New plans are a cue to read the handoff again, never permission to advance.
    plans = root / "planning"
    known = {f"R{r}.{i}" for r, count in [(1, 8), (2, 7)] for i in range(1, count + 1)}
    known.update(("R1.8-fix", "R1.8-fix-replay", "R1.8-review", "R2-review", "R2-repair", "R2-handoff"))
    extra = []
    if not root.is_symlink() and not plans.is_symlink() and plans.is_dir():
        for file in plans.glob("R*.th.md"):
            stem = re.sub(r"-(?:results|scope|plan|findings)$", "", file.name[:-6])
            if stem not in known:
                extra.append(file.name)
    return {"root": str(root), "handoff": str(root / "HANDOFF.md"),
            "checkpoint": "R2 Repair (west-recess)", "builds": builds,
            "unregistered_plans": sorted(extra), "files_checked": len(checked),
            "missing_or_unreadable": missing, "different": changed,
            "comparison": "DIVERGED" if changed else "INCOMPLETE" if missing or extra else "MATCH",
            "scope": "Local handoff and selected evidence only. No release, device or owner verdict."}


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
    parser.add_argument("scope", choices=("thirdshore", "meridian", "p-series", "refinement",
                                          *ARCHIVES, "plan", "collection", *ROUTES),
                        help="thirdshore and meridian select the active island. p-series selects the old coast.")
    parser.add_argument("--plans", type=Path, default=PLANS, help="Known Third-Shore-Planning root")
    parser.add_argument("--projects", type=Path, default=HOME / "Projects", help="Known parent of the projects")
    opts = parser.parse_args()
    if opts.scope == "plan" and opts.plans is None:
        parser.error("plan requires --plans PATH to the Third-Shore-Planning folder")
    try:
        if opts.scope in ("thirdshore", "meridian"):
            output = meridian_info(opts.projects)
        elif opts.scope == "p-series":
            output = p_series_info(opts.projects)
            output["root"] = output["project"]
            output["scope"] = "Historical P-series only. Missing retired QA is not a Meridian failure."
        elif opts.scope in ARCHIVES:
            output = archive_info(opts.projects, opts.scope)
        elif opts.scope == "refinement":
            output = refinement_info(opts.projects)
            output["scope"] = "Historical R2 checkpoint only. Read R4 records separately for later findings."
        elif opts.scope == "plan":
            output = planning_info(opts.plans)
        elif opts.scope == "collection":
            output = collection_info(opts.projects)
        else:
            output = route_info(opts.projects, opts.scope)
        if opts.scope in ("p-series", "refinement", *ARCHIVES):
            output = {"role": "historical-research", "archive": opts.scope, **output}
        print(json.dumps(output, ensure_ascii=False, indent=2))
        checks = {output.get("comparison")}
        if opts.scope == "p-series":
            checks.update(output[k]["comparison"] for k in ("current", "p4", "p3", "p2", "p1"))
        return 1 if "DIVERGED" in checks else 2 if "INCOMPLETE" in checks else 0
    except (OSError, ValueError, KeyError, TypeError, csv.Error) as fault:
        print(f"Cannot establish local context: {fault}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
