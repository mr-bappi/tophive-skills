#!/usr/bin/env python3
"""Aggregate existing design QA evidence; never certify visual merit or release."""
import argparse
import json
from pathlib import Path
import re
import runpy
import sys

ROOT = Path(__file__).resolve().parents[1]
MEMORY = runpy.run_path(str(ROOT / "scripts/project-design.py"))
DECISION = MEMORY["DECISION"]
CRITIC = runpy.run_path(str(ROOT / "scripts/visual-critic.py"))
CATALOG = runpy.run_path(str(ROOT / "scripts/catalog-discovery.py"))
WIDTHS = {360, 390, 768, 1024, 1440, 1920}
GATE_FILES = ("quality-gates.md", "ux-reliability-regressions.md", "motion-typography-quality-gates.md")
# Applicability only; the canonical documents own all actual requirements.
CONDITIONAL = {"G2a", "G5a", "G5b", "G7", "G8", "G8a", "G10", "U04", "U05", "U06", "U12", "U13", "U14",
               "MT1", "MT2", "MT3", "MT4", "MT5", "MT6"}

def gate_index():
    result = {}
    for name in GATE_FILES:
        ref = "references/" + name
        content = (ROOT / ref).read_text(encoding="utf-8")
        for line in content.splitlines():
            match = re.match(r"^\| (G\d+[a-z]?|U\d+|MT\d+) ([^|]+)\|", line)
            if not match:
                match = re.match(r"^\*\*(G5b) ([^:]+):\*\*", line)
            if match:
                key, label = match.groups()
                if key in result:
                    raise ValueError("Duplicate canonical gate: " + key)
                result[key] = {"label": label.strip(), "reference": ref}
    expected = {"G0","G1","G2","G2a","G3","G4","G5","G5a","G5b","G6","G7","G8","G8a","G9","G10"} | {"U%02d"%i for i in range(1,16)} | {"MT%d"%i for i in range(7)}
    if set(result) != expected:
        raise ValueError("Canonical gate inventory changed")
    return result

def binding(root, ref):
    MEMORY["resolve_binding"](root, ref, False)
    return MEMORY["path_in"](root, ref["path"])

def bound_json(root, ref):
    return MEMORY["parse"](MEMORY["read_bytes"](binding(root, ref)))

def evidence_map(root, refs):
    if not isinstance(refs, list) or len(refs) > 128:
        raise ValueError("Invalid evidence list")
    result = {}
    for ref in refs:
        path = binding(root, ref)
        if path in result:
            raise ValueError("Duplicate evidence path")
        result[path] = ref
    return result

def smoke(root, spec):
    if spec is None:
        return {"status": "NOT_TESTED", "note": "No visual-smoke report"}
    if not isinstance(spec, dict) or set(spec) != {"report", "captures"}:
        raise ValueError("Invalid smoke evidence")
    report_path = binding(root, spec["report"])
    data = bound_json(root, spec["report"])
    captures = evidence_map(root, spec["captures"])
    if not isinstance(data, dict) or data.get("status") not in ("PASS", "FAIL", "NOT TESTED") or not isinstance(data.get("viewports"), list):
        raise ValueError("Invalid visual-smoke result")
    if not isinstance(data.get("url"), str) or not data["url"]:
        raise ValueError("Missing smoke target")
    seen, failed, incomplete = set(), [], []
    for row in data["viewports"]:
        if not isinstance(row, dict) or type(row.get("width")) is not int or row["width"] not in WIDTHS or row["width"] in seen:
            raise ValueError("Unexpected or duplicate smoke viewport")
        width = row["width"]
        seen.add(width)
        if row.get("status") == "FAIL":
            failed.append(width)
            continue
        if row.get("status") != "PASS":
            incomplete.append(width)
            continue
        pixels = row.get("overflowPixels")
        if type(pixels) is not int or pixels < 0 or not isinstance(row.get("imageFailures"), list) or not isinstance(row.get("errors"), list):
            raise ValueError("Incomplete smoke metrics")
        if pixels > 1 or row["imageFailures"] or row["errors"]:
            failed.append(width)
        filename = "viewport-" + str(width) + ".png"
        if row.get("screenshot") != filename:
            raise ValueError("Unexpected smoke capture name")
        path = report_path.parent / filename
        if path not in captures or CRITIC["image_dimensions"](str(path)) != (width, 900):
            incomplete.append(width)
    status = "FAIL" if failed or data["status"] == "FAIL" else "NOT_TESTED" if seen != WIDTHS or incomplete or data["status"] != "PASS" else "EVIDENCE_COMPLETE"
    return {"status": status, "target": data["url"], "widths": sorted(seen),
            "failed_widths": failed, "missing_widths": sorted(WIDTHS-seen), "incomplete_captures": incomplete,
            "note": "Smoke report geometry and bound capture headers checked; not replayed, not a full responsive/accessibility audit."}

def critic(root, spec, artifact, candidate):
    if spec is None:
        return {"status": "NOT_TESTED", "note": "No visual-critic record"}
    if not isinstance(spec, dict) or set(spec) != {"record", "evidence"}:
        raise ValueError("Invalid critic evidence")
    data = bound_json(root, spec["record"])
    evidence = evidence_map(root, spec["evidence"])
    if not isinstance(data, dict) or data.get("candidate") != candidate:
        raise ValueError("Critic candidate mismatch")
    def linked(value, allowed):
        if not isinstance(value, str):
            raise ValueError("Invalid critic evidence path")
        path = Path(value)
        if not path.is_absolute():
            path = root / path
        if path not in allowed:
            raise ValueError("Unbound critic evidence: " + value)
        return str(path)
    data["artifact"] = linked(data.get("artifact"), {artifact})
    imgs = data.get("screenshots")
    if not isinstance(imgs, dict):
        raise ValueError("Invalid critic screenshots")
    for key in ("desktop", "mobile"):
        if imgs.get(key):
            imgs[key] = linked(imgs[key], evidence)
    if data.get("interaction_proof"):
        data["interaction_proof"] = linked(data["interaction_proof"], evidence)
    repair = data.get("repair")
    if isinstance(repair, dict):
        for key in ("before", "after"):
            if repair.get(key):
                repair[key] = linked(repair[key], evidence)
    # The existing validator remains the owner of the visual review contract.
    errors = CRITIC["validate"](data)
    status = "FAIL" if data.get("blockers") or data.get("final_decision") == "FAIL" else "NOT_TESTED" if errors else "RECORD_COMPLETE"
    return {"status": status, "findings": errors,
            "note": "Record completeness only; reviewer identity and independent aesthetic judgment are not authenticated."}

def evaluate(root, spec, *, design_lab=None, uiwisp=None):
    required = {"schema_version", "candidate", "artifact", "brief", "checks", "reuse"}
    if not isinstance(spec, dict) or not required <= set(spec) or set(spec)-required-{"memory","smoke","critic"} or type(spec["schema_version"]) is not int or spec["schema_version"] != 1:
        raise ValueError("Invalid acceptance manifest")
    candidate = DECISION["text"](spec["candidate"], "candidate")
    artifact = binding(root, spec["artifact"])
    brief = bound_json(root, spec["brief"])
    surface, mode, *_ = DECISION["normalize"](brief)
    if mode not in ("BUILD","REFINE"):
        raise ValueError("Acceptance is for BUILD or REFINE")
    gates = gate_index()
    if spec.get("memory") is not None:
        mem = spec["memory"]
        if not isinstance(mem, dict) or set(mem) != {"project_id","page"}:
            raise ValueError("Invalid project memory selection")
        combined = MEMORY["recommend"](root, mem["project_id"], mem["page"], brief)
        decision = combined["decision"]
        memory = {"status":"SOURCE_LINKS_VALID", "revision":combined["project_memory"]["revision"],
                  "memory_sha256":combined["project_memory"]["memory_sha256"], "token_runtime":"NOT_TESTED"}
    else:
        if (root / MEMORY["NAME"]).exists() or (root / MEMORY["NAME"]).is_symlink():
            raise ValueError("Existing project memory must be resolved explicitly")
        decision = DECISION["recommend"](brief)
        memory = {"status":"NOT_CONFIGURED"}
    review = critic(root, spec.get("critic"), artifact, candidate)
    browser = smoke(root, spec.get("smoke"))
    reuse = spec["reuse"]
    if reuse == {"mode":"none"}:
        catalog = {"status":"CALLER_DECLARED_NONE"}
    else:
        if not isinstance(reuse, dict) or set(reuse) != {"mode","query","kind","platform","selected"} or reuse["mode"] != "proposed":
            raise ValueError("Invalid reuse declaration")
        selected = reuse["selected"]
        if not isinstance(selected,list) or not selected or len(selected)>20 or any(not isinstance(x,str) for x in selected) or len(set(selected)) != len(selected):
            raise ValueError("Invalid selected catalog identities")
        discovery = CATALOG["discover"](reuse["query"], design_lab=design_lab, uiwisp=uiwisp, kind=reuse["kind"], platform=reuse["platform"], limit=20)
        matches = {r["kind"]+":"+r["id"]:r for r in discovery["results"]}
        if not set(selected) <= set(matches):
            raise ValueError("Selected catalog candidate not in current results")
        catalog = {"status":"REVIEW_REQUIRED", "selected":[matches[k] for k in selected]}
    checks = spec["checks"]
    if not isinstance(checks, dict) or not set(checks)<=set(gates):
        raise ValueError("Unknown acceptance gate")
    matrix = {}
    for key, gate in gates.items():
        record = checks.get(key)
        status, note = "NOT_TESTED", "No supplied evidence"
        if record is not None:
            if not isinstance(record,dict) or set(record)!={"status","note","evidence"} or record["status"] not in ("PASS","FAIL","NOT_TESTED","NOT_APPLICABLE"):
                raise ValueError("Invalid gate record: "+key)
            note = DECISION["text"](record["note"], key+" note")
            refs = evidence_map(root, record["evidence"])
            status = record["status"]
            if status=="PASS":
                if not refs:
                    raise ValueError("PASS requires linked evidence: "+key)
                status="REPORTED_PASS"
            if status=="NOT_APPLICABLE":
                if key not in CONDITIONAL or (key in ("G8","G8a") and surface=="application"):
                    raise ValueError("Mandatory gate cannot be skipped: "+key)
                if key=="G2a" and surface=="marketing" and mode=="BUILD":
                    raise ValueError("New website creative gate cannot be skipped")
                if not refs:
                    raise ValueError("Applicability rationale requires evidence: "+key)
        matrix[key] = {**gate,"status":status,"note":note}
    failed = decision["status"]=="CONFLICT" or browser["status"]=="FAIL" or review["status"]=="FAIL" or any(x["status"]=="FAIL" for x in matrix.values())
    incomplete = (decision["status"]=="UNRESOLVED" or browser["status"]!="EVIDENCE_COMPLETE" or review["status"]!="RECORD_COMPLETE"
                  or catalog["status"]=="REVIEW_REQUIRED" or any(x["status"]=="NOT_TESTED" for x in matrix.values()))
    status = "FAIL" if failed else "EVIDENCE_INCOMPLETE" if incomplete else "REVIEW_READY"
    return {"schema_version":1,"candidate":candidate,"artifact":spec["artifact"],"scope":{"surface":surface,"mode":mode},
            "status":status,"decision_status":decision["status"],"decision_conflicts":[k for k,v in decision["decisions"].items() if v["status"]=="CONFLICT"],
            "project_memory":memory,"browser_smoke":browser,"visual_review":review,"catalog_reuse":catalog,
            "gates":matrix,"release_status":"NOT_AUTHORIZED",
            "limitations":["Artifact binding covers the supplied file only; no build identity or browser replay is established.",
                           "REPORTED_PASS and NOT_APPLICABLE are caller claims with linked bytes, not independent gate judgments.",
                           "REVIEW_READY is not visual acceptance, benchmark PASS, release approval or permission to reuse assets.",
                           "Use canonical gates and independent real-agent benchmarks before quality or release claims."]}

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project",required=True,type=Path)
    parser.add_argument("--manifest",required=True)
    parser.add_argument("--design-lab",type=Path)
    parser.add_argument("--uiwisp",type=Path)
    args=parser.parse_args()
    try:
        root=MEMORY["project_root"](args.project)
        result=evaluate(root,MEMORY["read_input"](args.manifest),design_lab=args.design_lab,uiwisp=args.uiwisp)
        print(json.dumps(result,ensure_ascii=False,indent=2))
    except (OSError, ValueError, TypeError, KeyError) as exc:
        print("FAIL:",exc,file=sys.stderr)
        return 1
    return {"REVIEW_READY":0,"FAIL":1,"EVIDENCE_INCOMPLETE":2}[result["status"]]

if __name__=="__main__":
    raise SystemExit(main())
