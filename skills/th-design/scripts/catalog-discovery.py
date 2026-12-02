#!/usr/bin/env python3
"""Read-only discovery of existing Design Lab and UIWisp catalogs."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import runpy
import sys

ROOT = Path(__file__).resolve().parents[1]
MEMORY = runpy.run_path(str(ROOT / "scripts/project-design.py"))
INDEX = MEMORY["DECISION"]["INDEX"]
CATALOG = "apps/skills-site/examples/catalog.json"
COMPONENTS = "packages/catalog/components.json"
VERSION = re.compile(r"(?:0|[1-9][0-9]*)\.(?:0|[1-9][0-9]*)\.(?:0|[1-9][0-9]*)\Z")
PLATFORMS = ("any", "react", "gutenberg")
KINDS = ("all", "template", "component")

def read(root, path):
    raw = MEMORY["read_bytes"](MEMORY["path_in"](root, path))
    return MEMORY["parse"](raw), hashlib.sha256(raw).hexdigest()

def string(value):
    if not isinstance(value, str) or not value.strip() or len(value) > 2048:
        raise ValueError("Invalid catalog text")
    return value

def slug(value):
    if not isinstance(value, str) or not MEMORY["SLUG"].fullmatch(value):
        raise ValueError("Invalid catalog identity")
    return value

def records(data, key, identity):
    rows = data.get(key) if isinstance(data, dict) else None
    if not isinstance(rows, list) or len(rows) > 512:
        raise ValueError("Invalid catalog inventory")
    found = {}
    for row in rows:
        if not isinstance(row, dict):
            raise ValueError("Invalid catalog row")
        name = slug(row.get(identity))
        if name in found:
            raise ValueError("Duplicate catalog identity: " + name)
        found[name] = row
    return found

def metadata(row, key, default=None):
    value = row.get(key, default)
    return string(value) if value is not None else None

def template_rows(root):
    data, sha = read(root, CATALOG)
    if type(data.get("version")) is not int or data["version"] != 1:
        raise ValueError("Unsupported Design Lab catalog")
    for name, row in records(data, "examples", "slug").items():
        expected = "previews/" + name + "/"
        if row.get("preview") != expected:
            raise ValueError("Unexpected template preview path: " + name)
        # Only check the public preview entry; no protected source or downloads.
        MEMORY["path_in"](root, "apps/skills-site/examples/" + expected + "index.html")
        terms = row.get("keywords")
        if not isinstance(terms, list) or len(terms) > 64:
            raise ValueError("Invalid template keywords")
        yield {"kind": "template", "id": name, "title": string(row.get("name")),
               "description": string(row.get("description")), "category": string(row.get("category")),
               "type": string(row.get("typeLabel")), "tier": string(row.get("edition")),
               "catalog_status": string(row.get("statusLabel")), "platforms": [],
               "platform_evidence": "NOT_DECLARED", "source_status": "PUBLIC_PREVIEW_PRESENT",
               "catalog": {"path": CATALOG, "sha256": sha},
               "preview": expected, "license_status": "UNVERIFIED", "reuse": "REVIEW_REQUIRED",
               "_terms": [string(x) for x in terms]}

def component_rows(root):
    data, sha = read(root, COMPONENTS)
    if type(data.get("schemaVersion")) is not int or data["schemaVersion"] != 1 or data.get("brand") != "UIWisp":
        raise ValueError("Unsupported UIWisp catalog")
    wp_path = "integrations/wordpress/uiwisp-gutenberg-poc/catalog.json"
    wp, wp_sha = read(root, wp_path)
    if wp != data:
        raise ValueError("UIWisp Gutenberg catalog projection drift")
    registry, registry_sha = read(root, "packages/registry/registry.json")
    versions, versions_sha = read(root, "packages/registry/versions.json")
    items = records(data, "components", "id")
    registered = records(registry, "items", "name")
    pins = versions.get("items") if isinstance(versions, dict) else None
    if type(versions.get("schemaVersion")) is not int or versions["schemaVersion"] != 1 or not isinstance(pins, dict):
        raise ValueError("Invalid version manifest")
    react_ids = {name for name, row in items.items() if row.get("react") is not None}
    if react_ids != set(registered) or react_ids != set(pins):
        raise ValueError("React registry inventory drift")
    wp_names = set()
    for name, row in items.items():
        platforms, refs = [], {}
        react = row.get("react")
        if react is not None:
            if not isinstance(react, dict) or react.get("slug") != name:
                raise ValueError("Invalid React adapter: " + name)
            version = react.get("version")
            if not isinstance(version, str) or not VERSION.fullmatch(version) or pins[name] != {"version": version}:
                raise ValueError("React version drift: " + name)
            expected = "/registry/v" + version + "/" + name + ".json"
            if react.get("registryPath") != expected:
                raise ValueError("Invalid pinned registry path: " + name)
            snapshot, snapshot_sha = read(root, "prototype" + expected)
            if snapshot.get("name") != name or snapshot.get("title") != row.get("title") or snapshot.get("description") != row.get("description") or snapshot.get("author") != "TOPHIVE":
                raise ValueError("Registry identity drift: " + name)
            files = snapshot.get("files")
            declarations = registered[name].get("files")
            if not isinstance(files, list) or not files or not isinstance(declarations, list) or len(files) != len(declarations):
                raise ValueError("Invalid registry files: " + name)
            by_target = {}
            for f in declarations:
                if not isinstance(f, dict) or not isinstance(f.get("target"), str) or f["target"] in by_target:
                    raise ValueError("Invalid registry declaration")
                by_target[f["target"]] = f
            seen = set()
            for f in files:
                if not isinstance(f, dict) or not isinstance(f.get("target"), str) or f["target"] in seen or f["target"] not in by_target:
                    raise ValueError("Registry file mismatch")
                seen.add(f["target"])
                decl = by_target[f["target"]]
                path = decl.get("path")
                if not isinstance(path, str) or not re.fullmatch(r"\.\./react/src/[a-z0-9-]+\.(?:tsx|ts|css)", path):
                    raise ValueError("Unexpected canonical React source path")
                raw = MEMORY["read_bytes"](MEMORY["path_in"](root, "packages/" + path[3:]))
                if f.get("type") != decl.get("type") or not isinstance(f.get("content"), str) or raw != f["content"].encode("utf-8"):
                    raise ValueError("Pinned React source drift: " + name)
            platforms.append("react")
            refs["react"] = {"version": version, "path": "prototype" + expected,
                             "sha256": snapshot_sha, "source_status": "PINNED_SOURCE_MATCH",
                             "registry_sha256": registry_sha, "versions_sha256": versions_sha}
        wordpress = row.get("wordpress")
        if wordpress is not None:
            if not isinstance(wordpress, dict):
                raise ValueError("Invalid Gutenberg adapter: " + name)
            wp_slug = slug(wordpress.get("slug"))
            if wordpress.get("registryName") != "uiwisp-poc/" + wp_slug or wp_slug in wp_names:
                raise ValueError("Invalid or duplicate Gutenberg adapter: " + name)
            wp_names.add(wp_slug)
            platforms.append("gutenberg")
            refs["gutenberg"] = {"path": wp_path, "sha256": wp_sha,
                                "registry_name": wordpress["registryName"],
                                "source_status": "CATALOG_METADATA_MATCH_RUNTIME_NOT_TESTED"}
        yield {"kind": "component", "id": name, "title": string(row.get("title")),
               "description": string(row.get("description")), "category": string(row.get("category")),
               "type": "UIWisp component", "tier": string(row.get("tier")),
               "catalog_status": string(row.get("status")), "platforms": platforms,
               "platform_evidence": "CATALOG_DECLARED", "source_status": "ADAPTER_EVIDENCE_ATTACHED",
               "catalog": {"path": COMPONENTS, "sha256": sha}, "adapters": refs,
               "license_status": "UNVERIFIED", "reuse": "REVIEW_REQUIRED", "_terms": []}

def discover(query, *, design_lab=None, uiwisp=None, kind="all", platform="any", tier=None, limit=5):
    if not isinstance(query, str) or not query.strip() or len(query) > 512:
        raise ValueError("Query must contain 1–512 characters")
    if kind not in KINDS or platform not in PLATFORMS or tier not in (None, "free", "pro") or type(limit) is not int or not 1 <= limit <= 20:
        raise ValueError("Invalid discovery scope")
    if not design_lab and not uiwisp:
        raise ValueError("Provide an authorized catalog root")
    rows = []
    inventory = {"templates": None, "components": None}
    if design_lab and kind != "component":
        found = list(template_rows(MEMORY["project_root"](design_lab)))
        rows.extend(found)
        inventory["templates"] = len(found)
    if uiwisp and kind != "template":
        found = list(component_rows(MEMORY["project_root"](uiwisp)))
        rows.extend(found)
        inventory["components"] = len(found)
    if all(v is None for v in inventory.values()):
        raise ValueError("Requested catalog root unavailable")
    words = set(INDEX["tokens"](query))
    ranked = []
    for row in rows:
        if platform != "any" and platform not in row["platforms"]:
            continue
        if tier is not None and tier != row["tier"]:
            continue
        title = set(INDEX["tokens"](row["title"] + " " + row["id"]))
        labels = set(INDEX["tokens"](" ".join([row["category"], row["type"]] + row["_terms"])))
        description = set(INDEX["tokens"](row["description"]))
        matched = sorted(words & (title | labels | description))
        if not matched:
            continue
        score = 3 * len(words & title) + 2 * len(words & labels) + len(words & description)
        result = {k: v for k, v in row.items() if k != "_terms"}
        result.update(score=score, matched_terms=matched)
        ranked.append(result)
    ranked.sort(key=lambda r: (-r["score"], r["kind"], r["id"]))
    return {"schema_version": 1, "status": "MATCH" if ranked else "NO_MATCH",
            "inventory": inventory, "scope": {"kind": kind, "platform": platform, "tier": tier},
            "results": ranked[:limit],
            "limitations": ["Metadata relevance is not design quality or runtime compatibility.",
                            "Free/pro is an edition or tier, not a reuse license or entitlement.",
                            "No source content, private archives, download URLs, installation or access bypass."]}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("query")
    parser.add_argument("--design-lab", type=Path)
    parser.add_argument("--uiwisp", type=Path)
    parser.add_argument("--kind", choices=KINDS, default="all")
    parser.add_argument("--platform", choices=PLATFORMS, default="any")
    parser.add_argument("--tier", choices=("free", "pro"))
    parser.add_argument("--limit", type=int, default=5)
    args = parser.parse_args()
    try:
        result = discover(args.query, design_lab=args.design_lab, uiwisp=args.uiwisp,
                          kind=args.kind, platform=args.platform, tier=args.tier, limit=args.limit)
        print(json.dumps(result, ensure_ascii=False, indent=2))
    except (OSError, ValueError) as exc:
        print("FAIL:", exc, file=sys.stderr)
        return 1
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
