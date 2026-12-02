#!/usr/bin/env python3
"""Validate and retrieve portable, source-linked design guidance offline."""
import argparse
from collections import Counter
import math
import sys
import unicodedata
import hashlib
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
INDEX = "references/design-knowledge.json"
CATEGORIES = frozenset(("product-type", "art-direction", "composition", "typography", "color", "motion", "ux", "stack"))
SURFACES = frozenset(("marketing", "application", "shared"))
MODES = frozenset(("BUILD", "EXPLORE", "REFINE", "REVIEW"))
SLUG = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*\Z")
REFERENCE = re.compile(r"references/[a-z0-9]+(?:-[a-z0-9]+)*\.md\Z")
HEADING = re.compile(r"^(#{1,6}) +(.+?) *$", re.M)

def unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("Duplicate JSON key: " + key)
        result[key] = value
    return result

def section(root, reference, heading):
    if not isinstance(reference, str) or not REFERENCE.fullmatch(reference):
        raise ValueError("Invalid reference path")
    path = root / reference
    if path.is_symlink() or path.parent.is_symlink() or not path.is_file():
        raise ValueError("Missing or linked reference: " + reference)
    text = path.read_text(encoding="utf-8")
    headings = list(HEADING.finditer(text))
    matches = [i for i, match in enumerate(headings) if match.group(2) == heading]
    if len(matches) != 1:
        raise ValueError("Missing or ambiguous heading: " + reference + "#" + str(heading))
    i = matches[0]
    start = headings[i]
    end = next((m.start() for m in headings[i+1:] if len(m.group(1)) <= len(start.group(1))), len(text))
    return text[start.start():end]

def section_digest(root, reference, heading):
    return hashlib.sha256(section(root, reference, heading).encode("utf-8")).hexdigest()

def load(root=ROOT):
    path = root / INDEX
    if path.is_symlink() or path.parent.is_symlink() or not path.is_file():
        raise ValueError("Missing or linked knowledge index")
    return json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique_object)

def validate(data, root=ROOT):
    if not isinstance(data, dict) or set(data) != {"schema_version", "records"} or type(data["schema_version"]) is not int or data["schema_version"] != 1:
        raise ValueError("Unsupported knowledge schema")
    records = data["records"]
    if not isinstance(records, list) or not 1 <= len(records) <= 256:
        raise ValueError("Invalid record count")
    ids = set()
    categories = set()
    locations = set()
    for item in records:
        if not isinstance(item, dict) or set(item) != {"id", "category", "surface", "modes", "terms", "source"}:
            raise ValueError("Invalid knowledge record")
        key = item["id"]
        if not isinstance(key, str) or not SLUG.fullmatch(key) or key in ids:
            raise ValueError("Invalid or duplicate record identity")
        ids.add(key)
        cat, surface = item["category"], item["surface"]
        if not isinstance(cat, str) or cat not in CATEGORIES or not isinstance(surface, str) or surface not in SURFACES:
            raise ValueError("Invalid category or surface")
        categories.add(cat)
        modes, terms = item["modes"], item["terms"]
        if not isinstance(modes, list) or not modes or any(not isinstance(x, str) or x not in MODES for x in modes) or len(modes) != len(set(modes)):
            raise ValueError("Invalid modes: " + key)
        if not isinstance(terms, list) or not 2 <= len(terms) <= 12 or any(not isinstance(x, str) or not 1 <= len(x) <= 80 or x != x.strip() for x in terms) or len({x.casefold() for x in terms}) != len(terms):
            raise ValueError("Invalid terms: " + key)
        source = item["source"]
        if not isinstance(source, dict) or set(source) != {"reference", "heading", "sha256"}:
            raise ValueError("Invalid source: " + key)
        ref, heading, digest = source["reference"], source["heading"], source["sha256"]
        if not isinstance(heading, str) or not heading or not isinstance(digest, str) or not re.fullmatch(r"[a-f0-9]{64}", digest):
            raise ValueError("Invalid source metadata: " + key)
        actual = section_digest(root, ref, heading)
        if digest != actual:
            raise ValueError("Stale source section: " + key)
        location = (cat, surface, ref, heading)
        if location in locations:
            raise ValueError("Duplicate source scope: " + key)
        locations.add(location)
    if categories != CATEGORIES:
        raise ValueError("Missing knowledge categories")
    return records

# Keep lexical retrieval bounded and reproducible. Scores are rankings, not confidence.
STOP_WORDS = frozenset(("a", "an", "and", "are", "as", "at", "be", "build", "by", "can", "create", "design", "for", "from", "how", "i", "in", "is", "it", "make", "me", "my", "of", "on", "or", "please", "should", "the", "to", "use", "want", "what", "with", "would", "you", "your"))
TOKEN = re.compile(r"[^\W_]+", re.UNICODE)

def tokens(value):
    return [word for word in TOKEN.findall(unicodedata.normalize("NFKC", value).casefold())
            if word not in STOP_WORDS]

def search(query, *, surface, mode, category=None, limit=5, include_section=False, root=ROOT):
    """Return ranked, validated source references, with explicit scope and no fallback guesses."""
    if not isinstance(query, str) or not query.strip() or len(query) > 512:
        raise ValueError("Query must contain 1–512 characters")
    if surface not in SURFACES or mode not in MODES or (category is not None and category not in CATEGORIES):
        raise ValueError("Invalid retrieval scope")
    if type(limit) is not int or not 1 <= limit <= 10:
        raise ValueError("Limit must be 1–10")
    records = validate(load(root), root)
    words = set(tokens(query))
    # Rank against the full corpus so scores do not change with scope filters.
    docs = [Counter(tokens(" ".join(row["terms"]))) for row in records]
    avg = sum(sum(doc.values()) for doc in docs) / len(docs)
    df = Counter(word for doc in docs for word in doc)
    ranked = []
    for row, doc in zip(records, docs):
        if row["surface"] not in (surface, "shared") or mode not in row["modes"]:
            continue
        if category is not None and row["category"] != category:
            continue
        matched = sorted(words.intersection(doc))
        if not matched:
            continue
        length = sum(doc.values())
        score = 0.0
        for word in matched:
            idf = math.log1p((len(docs) - df[word] + 0.5) / (df[word] + 0.5))
            frequency = doc[word]
            score += idf * frequency * 2.2 / (frequency + 1.2 * (0.25 + 0.75 * length / avg))
        # Exact curated multi-token phrase is additional evidence, not a new rule.
        query_tokens = " ".join(tokens(query))
        phrases = sorted({term for term in row["terms"] if len(tokens(term)) > 1
                          and (" " + " ".join(tokens(term)) + " ") in (" " + query_tokens + " ")})
        score += sum(0.75 * len(set(tokens(term))) for term in phrases)
        ranked.append((score, row, matched, phrases))
    ranked.sort(key=lambda item: (-item[0], item[1]["id"]))
    results = []
    seen = set()
    for score, row, matched, phrases in ranked:
        source = row["source"]
        location = (source["reference"], source["heading"])
        if location in seen:
            continue
        seen.add(location)
        result = {"id": row["id"], "category": row["category"], "surface": row["surface"],
                  "score": round(score, 6), "matched_terms": matched, "matched_phrases": phrases,
                  "source": dict(source)}
        if include_section:
            content = section(root, *location)
            if hashlib.sha256(content.encode("utf-8")).hexdigest() != source["sha256"]:
                raise ValueError("Source changed during retrieval: " + row["id"])
            result["section"] = content
        results.append(result)
        if len(results) == limit:
            break
    return {"schema_version": 1, "status": "MATCH" if results else "NO_MATCH",
            "scope": {"surface": surface, "mode": mode, "category": category}, "results": results}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="action", required=True)
    commands.add_parser("validate")
    retrieve = commands.add_parser("search", help="Rank relevant curated guidance; no design recommendations")
    retrieve.add_argument("query")
    retrieve.add_argument("--surface", choices=sorted(SURFACES), required=True)
    retrieve.add_argument("--mode", choices=sorted(MODES), required=True)
    retrieve.add_argument("--category", choices=sorted(CATEGORIES))
    retrieve.add_argument("--limit", type=int, default=5)
    retrieve.add_argument("--include-section", action="store_true")
    args = parser.parse_args()
    try:
        if args.action == "search":
            output = search(args.query, surface=args.surface, mode=args.mode, category=args.category,
                            limit=args.limit, include_section=args.include_section)
            print(json.dumps(output, ensure_ascii=False, indent=2))
            return 0
        records = validate(load())
    except (OSError, ValueError) as exc:
        print("FAIL:", exc, file=sys.stderr)
        return 1
    print(f"PASS: {len(records)} source-linked records across {len(CATEGORIES)} categories")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
