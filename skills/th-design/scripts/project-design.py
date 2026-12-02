#!/usr/bin/env python3
"""Persist approved project design bindings without creating a second token authority."""
import argparse
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import re
import runpy
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
DECISION = runpy.run_path(str(ROOT / "scripts/design-decision.py"))
NAME = "design-memory.json"
MAX_BYTES = 2_000_000
DIMENSIONS = set(DECISION["DIMENSIONS"]) | {"spacing"}
PAGE_DIMENSIONS = {"composition", "art-direction", "motion", "ux"}
SLUG = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*\Z")
ROUTE = re.compile(r"/(?:[A-Za-z0-9_:-]+(?:/[A-Za-z0-9_:-]+)*)?\Z")
SHA = re.compile(r"[a-f0-9]{64}\Z")

def digest(raw):
    return hashlib.sha256(raw).hexdigest()

def encoded(data):
    return (json.dumps(data, ensure_ascii=False, sort_keys=True, indent=2) + "\n").encode("utf-8")

def parse(raw):
    if len(raw) > MAX_BYTES:
        raise ValueError("Design memory input exceeds size limit")
    return json.loads(raw, object_pairs_hook=DECISION["INDEX"]["unique_object"])

def project_root(project):
    root = Path(project).resolve(strict=True)
    if not root.is_dir():
        raise ValueError("Project directory required")
    return root

def path_in(root, name):
    if not isinstance(name, str) or not name or len(name) > 512 or "\\" in name:
        raise ValueError("Invalid project-relative source path")
    rel = PurePosixPath(name)
    if rel.is_absolute() or rel.as_posix() != name or any(part in (".", "..", ".git") for part in rel.parts) or not rel.parts:
        raise ValueError("Unsafe project-relative source path")
    if rel.parts[0] in (NAME, NAME + ".lock"):
        raise ValueError("Memory cannot reference itself")
    path = root
    for part in rel.parts:
        path = path / part
        if path.is_symlink():
            raise ValueError("Linked project source: " + name)
    if not path.is_file():
        raise ValueError("Missing project source: " + name)
    return path

def read_bytes(path):
    if path.is_symlink() or not path.is_file():
        raise ValueError("Missing or linked regular file: " + str(path))
    with path.open("rb") as stream:
        raw = stream.read(MAX_BYTES + 1)
    if len(raw) > MAX_BYTES:
        raise ValueError("Source exceeds size limit")
    return raw

def source_binding(root, name, lines=None):
    raw = read_bytes(path_in(root, name))
    ref = {"path": name, "sha256": digest(raw)}
    if lines is not None:
        ref["lines"] = lines
        resolve_binding(root, ref, True)
    return ref

def check_binding(ref, decision):
    expected = {"path", "sha256", "lines"} if decision else {"path", "sha256"}
    if not isinstance(ref, dict) or set(ref) != expected:
        raise ValueError("Invalid source binding")
    if not isinstance(ref["path"], str) or not ref["path"] or not isinstance(ref["sha256"], str) or not SHA.fullmatch(ref["sha256"]):
        raise ValueError("Invalid binding path or hash")
    if decision:
        lines = ref["lines"]
        if not isinstance(lines, list) or len(lines) != 2 or any(type(n) is not int for n in lines) or not 1 <= lines[0] <= lines[1] <= 100000:
            raise ValueError("Invalid decision line range")

def resolve_binding(root, ref, decision):
    check_binding(ref, decision)
    raw = read_bytes(path_in(root, ref["path"]))
    if digest(raw) != ref["sha256"]:
        raise ValueError("Stale source: " + ref["path"])
    if not decision:
        return None
    lines = raw.decode("utf-8").splitlines()
    start, end = ref["lines"]
    if end > len(lines):
        raise ValueError("Decision line range outside source")
    return DECISION["text"]("\n".join(lines[start-1:end]), "source decision")

def route(value):
    if not isinstance(value, str) or len(value) > 256 or not ROUTE.fullmatch(value):
        raise ValueError("Invalid exact route; no query, wildcard or traversal")
    return value

def check_decisions(value, allowed):
    if not isinstance(value, dict) or not set(value) <= allowed:
        raise ValueError("Invalid decision scope")
    for ref in value.values():
        check_binding(ref, True)

def check_snapshot(snapshot):
    if not isinstance(snapshot, dict) or set(snapshot) != {"approval", "authorities", "global", "pages"}:
        raise ValueError("Invalid project snapshot")
    DECISION["text"](snapshot["approval"], "approval provenance")
    authorities = snapshot["authorities"]
    if not isinstance(authorities, list) or len(authorities) > 32:
        raise ValueError("Invalid token authority references")
    for ref in authorities:
        check_binding(ref, False)
    if len({ref["path"] for ref in authorities}) != len(authorities):
        raise ValueError("Duplicate authority path")
    check_decisions(snapshot["global"], DIMENSIONS)
    pages = snapshot["pages"]
    if not isinstance(pages, dict) or len(pages) > 64:
        raise ValueError("Invalid page bindings")
    for key, value in pages.items():
        route(key)
        if not isinstance(value, dict) or set(value) != {"approval", "decisions"}:
            raise ValueError("Invalid page override")
        DECISION["text"](value["approval"], "page override approval")
        check_decisions(value["decisions"], PAGE_DIMENSIONS)
        if not value["decisions"]:
            raise ValueError("Empty page override")
    if not (authorities or snapshot["global"] or pages):
        raise ValueError("Empty project snapshot")

def current_snapshot(root, snapshot):
    check_snapshot(snapshot)
    for ref in snapshot["authorities"]:
        resolve_binding(root, ref, False)
    for ref in snapshot["global"].values():
        resolve_binding(root, ref, True)
    for page in snapshot["pages"].values():
        for ref in page["decisions"].values():
            resolve_binding(root, ref, True)

def read_memory(root):
    target = root / NAME
    if not target.exists() and not target.is_symlink():
        raise ValueError("No project design memory; inspect existing sources first")
    raw = read_bytes(target)
    data = parse(raw)
    if not isinstance(data, dict) or set(data) != {"schema_version", "project_id", "revisions"} or type(data["schema_version"]) is not int or data["schema_version"] != 1:
        raise ValueError("Invalid project memory schema")
    if not isinstance(data["project_id"], str) or not SLUG.fullmatch(data["project_id"]):
        raise ValueError("Invalid project identity")
    revisions = data["revisions"]
    if not isinstance(revisions, list) or not 1 <= len(revisions) <= 256:
        raise ValueError("Invalid revision history")
    prev = None
    for i, item in enumerate(revisions, 1):
        if not isinstance(item, dict) or set(item) != {"revision", "previous_sha256", "snapshot", "sha256"} or type(item["revision"]) is not int or item["revision"] != i or item["previous_sha256"] != prev:
            raise ValueError("Broken revision chain")
        check_snapshot(item["snapshot"])
        payload = {k: v for k, v in item.items() if k != "sha256"}
        actual = digest(encoded(payload))
        if item["sha256"] != actual:
            raise ValueError("Revision digest mismatch")
        prev = actual
    return data, digest(raw)

def save(root, project_id, snapshot, expected):
    if not isinstance(project_id, str) or not SLUG.fullmatch(project_id):
        raise ValueError("Invalid project identity")
    if expected != "NEW" and (not isinstance(expected, str) or not SHA.fullmatch(expected)):
        raise ValueError("Expected memory hash or NEW required")
    current_snapshot(root, snapshot)
    target = root / NAME
    lock = root / (NAME + ".lock")
    fd = os.open(lock, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
    tmp = None
    try:
        if target.exists() or target.is_symlink():
            data, actual = read_memory(root)
            if expected != actual or project_id != data["project_id"]:
                raise ValueError("Memory changed or project identity mismatch")
            if data["revisions"][-1]["snapshot"] == snapshot:
                return actual
        else:
            if expected != "NEW":
                raise ValueError("Memory missing; expected existing revision")
            data = {"schema_version": 1, "project_id": project_id, "revisions": []}
        revisions = data["revisions"]
        if len(revisions) >= 256:
            raise ValueError("Revision limit reached; explicit migration required")
        item = {"revision": len(revisions)+1, "previous_sha256": revisions[-1]["sha256"] if revisions else None, "snapshot": snapshot}
        item["sha256"] = digest(encoded(item))
        revisions.append(item)
        raw = encoded(data)
        if len(raw) > MAX_BYTES:
            raise ValueError("Memory exceeds size limit")
        current_snapshot(root, snapshot)
        with tempfile.NamedTemporaryFile(dir=root, prefix=".design-memory-", delete=False) as stream:
            tmp = Path(stream.name)
            stream.write(raw)
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(tmp, target)
        tmp = None
        return digest(raw)
    finally:
        if tmp is not None:
            tmp.unlink(missing_ok=True)
        os.close(fd)
        lock.unlink()

def effective(root, project_id, page):
    route(page)
    data, sha = read_memory(root)
    if data["project_id"] != project_id:
        raise ValueError("Project identity mismatch")
    revision = data["revisions"][-1]
    snapshot = revision["snapshot"]
    current_snapshot(root, snapshot)
    bindings = {k: {"scope": "global", "approval": snapshot["approval"], "source": v} for k, v in snapshot["global"].items()}
    if page in snapshot["pages"]:
        override = snapshot["pages"][page]
        bindings.update({k: {"scope": page, "approval": override["approval"], "source": v} for k, v in override["decisions"].items()})
    decisions = {k: {**item, "value": resolve_binding(root, item["source"], True)} for k, item in bindings.items()}
    return {"schema_version": 1, "project_id": project_id, "page": page, "revision": revision["revision"], "memory_sha256": sha,
            "authorities": snapshot["authorities"], "decisions": decisions,
            "status": "SOURCE_LINKS_VALID", "token_runtime": "NOT_TESTED",
            "limitations": ["Caller approval provenance is not authenticated.", "Source hashes detect byte changes, not semantic compatibility or rendered consistency."]}

def recommend(root, project_id, page, brief):
    # The persisted approved source wins; a contradictory caller-approved map is a blocker.
    result = effective(root, project_id, page)
    _, _, _, _, approved, _, _ = DECISION["normalize"](brief)
    locks = {k: v["value"] for k, v in result["decisions"].items() if k in DECISION["DIMENSIONS"]}
    for key in locks.keys() & approved.keys():
        if DECISION["normalized_value"](locks[key]) != DECISION["normalized_value"](approved[key]):
            raise ValueError("Caller approval conflicts with project memory: " + key)
    enriched = dict(brief)
    enriched["approved"] = {**approved, **locks}
    decision = DECISION["recommend"](enriched)
    return {"project_memory": result, "decision": decision}

def read_input(path):
    if path == "-":
        return parse(sys.stdin.buffer.read(MAX_BYTES + 1))
    return parse(read_bytes(Path(path)))

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project", required=True, type=Path)
    sub = parser.add_subparsers(dest="action", required=True)
    bind = sub.add_parser("bind", help="Print a reference to an existing source; no writes")
    bind.add_argument("path")
    bind.add_argument("--lines", nargs=2, type=int)
    for name in ("save", "resolve", "recommend"):
        cmd = sub.add_parser(name)
        cmd.add_argument("--project-id", required=True)
        if name == "save":
            cmd.add_argument("--snapshot", required=True)
            cmd.add_argument("--expected", required=True)
        else:
            cmd.add_argument("--page", required=True)
            if name == "recommend":
                cmd.add_argument("--brief", required=True)
    args = parser.parse_args()
    try:
        root = project_root(args.project)
        if args.action == "bind":
            output = source_binding(root, args.path, args.lines)
        elif args.action == "save":
            output = {"memory_sha256": save(root, args.project_id, read_input(args.snapshot), args.expected)}
        elif args.action == "resolve":
            output = effective(root, args.project_id, args.page)
        else:
            output = recommend(root, args.project_id, args.page, read_input(args.brief))
        print(json.dumps(output, ensure_ascii=False, indent=2))
    except (OSError, ValueError) as exc:
        print("FAIL:", exc, file=sys.stderr)
        return 1
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
