#!/usr/bin/env python3
"""Produce a read-only, evidence-linked design decision brief; not a design generator."""
import argparse
import json
from pathlib import Path
import runpy
import sys

ROOT = Path(__file__).resolve().parents[1]
INDEX = runpy.run_path(str(ROOT / "scripts/knowledge-index.py"))
DIMENSIONS = ("composition", "art-direction", "typography", "color", "motion", "ux", "stack")
FACTS = ("product", "job", "audience", "proof", "next_action")
TAGS = {"USER-CONFIRMED", "SOURCE-VERIFIED", "CATEGORY-INFERRED", "CONCEPT/DEMO", "UNKNOWN"}
GROUNDED = {"USER-CONFIRMED", "SOURCE-VERIFIED"}
# These are labels for candidate decisions, not an independent rule library.
# Every label below is bound to a validated canonical section via record identity.
COMPOSITION = {
    "read": "Reading room", "argue": "Typographic thesis", "inspect-object": "Object stage",
    "browse": "Index and exploration", "interact": "Interaction instrument",
    "inspect-evidence": "Evidence-first technical", "sequence": "Sequential narrative",
    "compare": "Comparison field", "operate": "Operational workspace",
}
MOTION = {"none": "STATIC", "feedback": "QUIET", "narrative": "EXPRESSIVE", "spatial": "IMMERSIVE"}
STACK = {"content": "Semantic HTML + modern CSS + minimal JS",
         "stateful": "React + TypeScript candidate for greenfield",
         "dense-data": "Accessible components + data model + table state"}
SIGNALS = {"composition_job": COMPOSITION, "motion_need": MOTION, "stack_need": STACK}
LABELS = {
    "art-reference-study": "Evidence-led art-direction study",
    "art-topology": "Original topology studies",
    "art-signature": "Product-derived visual signature",
    "art-workspace": "Distinctive usable product language",
    "composition-territory": "Compare information-job territories",
    "composition-alternatives": "Compare visitor journey and proof alternatives",
    "composition-grid": "Content-derived responsive grid",
    "composition-sections": "Question-led section topology",
    "composition-app": "Operational composition alternatives",
    "type-roles": "Product-specific font roles",
    "type-selection": "Font and fallback evaluation",
    "type-system": "Responsive type system",
    "type-qa": "Rendered typography review",
    "color-marketing": "Product-owned color and component roles",
    "color-creative": "Product-led visual tone",
    "color-app": "Work surface and semantic color roles",
    "motion-direction": "Adaptive motion assessment",
    "motion-trigger": "State and trigger motion contract",
    "motion-defaults": "Reduced-motion and implementation budget",
    "ux-states": "Real operational states",
    "ux-grid": "Data grid edge-case contract",
    "ux-regression": "Runtime regression checks",
    "ux-review": "Evidence-led UI prioritization",
    "ux-quality": "Rendered acceptance checks",
    "stack-choice": "Smallest credible implementation",
    "stack-dependency": "Existing dependency and platform evaluation",
    "stack-css": "Progressive enhancement",
    "stack-react": "React ownership boundaries",
}

def text(value, label, max_length=512):
    if not isinstance(value, str) or not value.strip() or len(value) > max_length:
        raise ValueError("Invalid " + label)
    return value.strip()

def mapping(data, field, allowed):
    value = data.get(field, {})
    if not isinstance(value, dict) or not set(value) <= set(allowed):
        raise ValueError("Invalid " + field)
    return {key: text(item, field + "." + key) for key, item in value.items()}

def normalize(data):
    if not isinstance(data, dict) or not {"schema_version", "surface", "mode", "facts"} <= set(data) or set(data) - {"schema_version", "surface", "mode", "facts", "queries", "approved", "requested", "signals"}:
        raise ValueError("Invalid brief fields")
    if type(data["schema_version"]) is not int or data["schema_version"] != 1:
        raise ValueError("Unsupported brief schema")
    surface, mode = data["surface"], data["mode"]
    if not isinstance(surface, str) or surface not in ("marketing", "application") or not isinstance(mode, str) or mode not in INDEX["MODES"]:
        raise ValueError("Resolved visual surface and mode required")
    raw = data["facts"]
    if not isinstance(raw, dict) or not set(raw) <= set(FACTS):
        raise ValueError("Invalid facts")
    facts = {}
    for key in FACTS:
        item = raw.get(key, {"value": None, "tag": "UNKNOWN", "source": None})
        if not isinstance(item, dict) or set(item) != {"value", "tag", "source"} or not isinstance(item["tag"], str) or item["tag"] not in TAGS:
            raise ValueError("Invalid fact: " + key)
        if item["tag"] == "UNKNOWN":
            if item["value"] is not None or item["source"] is not None:
                raise ValueError("Unknown fact must not contain claims: " + key)
            facts[key] = dict(item)
        else:
            facts[key] = {"value": text(item["value"], key), "tag": item["tag"],
                          "source": text(item["source"], key + ".source")}
    queries = mapping(data, "queries", DIMENSIONS)
    approved = mapping(data, "approved", DIMENSIONS)
    requested = mapping(data, "requested", DIMENSIONS)
    signals = mapping(data, "signals", SIGNALS)
    for key, value in signals.items():
        if value not in SIGNALS[key]:
            raise ValueError("Invalid signal: " + key)
    return surface, mode, facts, queries, approved, requested, signals

def normalized_value(value):
    return " ".join(value.casefold().split())

def recommend(data, root=ROOT):
    surface, mode, facts, queries, approved, requested, signals = normalize(data)
    records = INDEX["validate"](INDEX["load"](root), root)
    by_id = {row["id"]: row for row in records}
    missing = [key for key in FACTS if facts[key]["tag"] == "UNKNOWN"]
    identity_known = all(facts[key]["tag"] != "UNKNOWN" for key in ("product", "job"))
    confidence = ("Grounded" if all(facts[key]["tag"] in GROUNDED for key in ("product", "job", "next_action"))
                  else "Provisional" if identity_known else "Unresolved")
    context = " ".join(facts[key]["value"] or "" for key in ("product", "job", "audience"))[:512].strip()
    def evidence(record_id):
        row = by_id.get(record_id)
        if row is None or row["surface"] not in (surface, "shared") or mode not in row["modes"]:
            return None
        return {"id": row["id"], "source": dict(row["source"])}
    def candidate(dimension):
        # Signals are supplied by the caller, never inferred from product industry.
        if dimension == "composition" and "composition_job" in signals:
            job = signals["composition_job"]
            if surface == "marketing" and job != "operate":
                return COMPOSITION[job], "composition-territory", "composition_job"
            if surface == "application" and job == "operate":
                return COMPOSITION[job], "composition-app", "composition_job"
        if dimension == "motion" and "motion_need" in signals:
            return MOTION[signals["motion_need"]], "motion-direction", "motion_need"
        if dimension == "stack" and "stack_need" in signals:
            return STACK[signals["stack_need"]], "stack-choice", "stack_need"
        return None
    decisions = {}
    for dimension in DIMENSIONS:
        query = queries.get(dimension, context)
        hits = INDEX["search"](query, surface=surface, mode=mode, category=dimension, limit=2, root=root)["results"] if query else []
        refs = [{"id": row["id"], "source": row["source"]} for row in hits]
        row = {"status": "UNRESOLVED", "value": None, "requested": requested.get(dimension),
               "basis": None, "evidence": refs}
        lock = approved.get(dimension)
        request = requested.get(dimension)
        if lock is not None:
            conflict = request is not None and normalized_value(request) != normalized_value(lock)
            row.update(status="CONFLICT" if conflict else "PRESERVE", value=lock, basis="caller-approved")
        elif mode == "REVIEW":
            row.update(status="REVIEW_ONLY", basis="review does not authorize changes")
        elif not identity_known:
            row.update(basis="product identity or job unresolved")
        elif request is not None:
            row.update(status="REQUESTED", value=request, basis="caller-requested; not yet approved or verified")
        elif mode == "REFINE":
            row.update(status="INSPECT_EXISTING", basis="preserve existing direction; no implicit redesign")
        else:
            option = candidate(dimension)
            if option is not None:
                value, record_id, signal = option
                ref = evidence(record_id)
                if ref is not None:
                    row.update(status="CANDIDATE", value=value, basis="caller signal: " + signal)
                    row["evidence"] = [ref] + [r for r in refs if r["id"] != record_id]
            elif dimension in ("composition", "motion", "stack") and {"composition": "composition_job", "motion": "motion_need", "stack": "stack_need"}[dimension] in signals:
                row.update(basis="signal incompatible with surface or unavailable guidance")
            elif dimension in queries and hits and hits[0]["id"] in LABELS:
                row.update(status="CANDIDATE", value=LABELS[hits[0]["id"]], basis="caller query; lexical relevance only")
            elif hits:
                row.update(status="EVIDENCE_ONLY", basis="context match; no design choice inferred")
        decisions[dimension] = row
    return {"schema_version": 1, "status": "CONFLICT" if any(r["status"] == "CONFLICT" for r in decisions.values()) else "UNRESOLVED" if not identity_known else "DRAFT",
            "scope": {"surface": surface, "mode": mode}, "brief_confidence": confidence,
            "facts": facts, "missing_facts": missing, "decisions": decisions,
            "limitations": ["Caller evidence tags and approved choices are supplied, not independently verified.",
                            "Candidates are advisory, not final design values or implementation authorization.",
                            "Read canonical references, compare alternatives, and apply mandatory routing and QA gates.",
                            "No new palette values, font families, dependencies, product claims or quality scores are generated."]}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--brief", required=True, help="JSON brief file, or - for stdin")
    args = parser.parse_args()
    try:
        if args.brief == "-":
            raw = sys.stdin.read(65537)
        else:
            with Path(args.brief).open(encoding="utf-8") as stream:
                raw = stream.read(65537)
        if len(raw) > 65536:
            raise ValueError("Brief exceeds input limit")
        data = json.loads(raw, object_pairs_hook=INDEX["unique_object"])
        print(json.dumps(recommend(data), ensure_ascii=False, indent=2))
    except (OSError, ValueError) as exc:
        print("FAIL:", exc, file=sys.stderr)
        return 1
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
