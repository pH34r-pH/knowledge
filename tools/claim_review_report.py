"""Inspect accepted external claims at one exact local Knowledge commit."""
from __future__ import annotations

import argparse
import hashlib
import hmac
import json
import os
import re
import subprocess
import sys
from collections import defaultdict
from datetime import date
from pathlib import Path

from source_admission import _source_state, review_date
from validate_external_claim_adapter import (
    REGISTRY_FILES, SHA256_RE, SOURCE_REVIEWS, _accepted_evidence, _registry_rows, _validate_snapshot,
    registry_fingerprint,
)


def _git(root, *args):
    result = subprocess.run(
        ["git", "--no-replace-objects", "-C", str(root), *args],
        capture_output=True, timeout=30, env={**os.environ, "GIT_NO_LAZY_FETCH": "1"},
    )
    if result.returncode:
        raise ValueError("the pinned Knowledge object is unavailable locally")
    return result.stdout


def _snapshot(root: Path, commit: str) -> tuple[tuple[bytes, ...], str]:
    if not re.fullmatch("[0-9a-f]{40}", commit) or _git(root, "cat-file", "-t", commit).strip() != b"commit":
        raise ValueError("expected the full Knowledge commit")
    files = {}
    listing = _git(root, "ls-tree", "--full-tree", "-z", commit, "--", *REGISTRY_FILES)
    for item in listing.split(b"\0"):
        if not item:
            continue
        header, _, name = item.decode().partition("\t")
        mode, kind, oid = header.split()
        if mode not in {"100644", "100755"} or kind != "blob" or name not in REGISTRY_FILES or name in files:
            raise ValueError(f"invalid or ambiguous registry input at {name}")
        files[name] = _git(root, "cat-file", "blob", oid)
    state = "present" if SOURCE_REVIEWS in files else "absent"
    if state == "absent":
        parent = _git(root, "ls-tree", "--full-tree", "-z", commit, "--", "governance")
        if parent and not parent.startswith(b"040000 tree "):
            raise ValueError("indirect review registry directory")
    files.setdefault(SOURCE_REVIEWS, b"")
    missing = sorted(set(REGISTRY_FILES) - set(files))
    if missing:
        raise ValueError(f"missing required registry files at {commit}: {', '.join(missing)}")
    return tuple(files[name] for name in REGISTRY_FILES), state


def _identity(row):
    raw = json.dumps(row, ensure_ascii=False, sort_keys=True, separators=(",", ":"), allow_nan=False).encode()
    return {"object_id": row["id"], "content_sha256": hashlib.sha256(raw).hexdigest()}


def _successors(rows, status):
    by_predecessor = defaultdict(list)
    for row in rows:
        if row.get("status") == status and row.get("supersedes"):
            by_predecessor[row["supersedes"]].append(row["id"])
    return {key: sorted(ids) for key, ids in by_predecessor.items()}


def _work_reports(root, works, reviews, as_of, selected):
    successors = _successors(works, "ACTIVE")
    retired = set(successors)
    result = {}
    for work in works:
        identifier = work["id"]
        if identifier not in selected:
            continue
        review = reviews.get(identifier)
        state = _source_state(root, work, review, as_of, retired)
        metadata = review or {}
        source = {key: metadata.get(key) for key in ("revision", "sha256", "reviewed_on", "expires_on", "source_url")}
        source["state"] = state
        source["permitted_uses"] = metadata["permitted_uses"] if state == "verified" else {}
        result[identifier] = {
            **_identity(work), "source_review": source, "superseded_by": successors.get(identifier, []),
        }
    return result


def _evidence_reports(evidence):
    successors = _successors(evidence, "ACCEPTED")
    by_claim = defaultdict(list)
    for item in sorted(evidence, key=lambda row: row["id"]):
        replacements = successors.get(item["id"], [])
        audited = _accepted_evidence(item)
        level = item["offline_validation"]
        by_claim[item["claim_id"]].append({
            **_identity(item), "status": item.get("status"), "accepted_audit": audited,
            "superseded_by": replacements, "offline_validation": level,
            "support_text_sha256": item.get("support_text_sha256"),
            "current_offline_support": audited and not replacements and level in (
                "OFFLINE_FULL", "OFFLINE_CLAIM_EVIDENCE",
            ),
        })
    return by_claim


def _claim(row, work, evidence, successors):
    reasons = []
    note = row.get("notes")
    if not isinstance(note, str) or not note.strip():
        reasons.append("missing-scope-note")
        note = None
    if not isinstance(row.get("proposition"), str) or not row["proposition"].strip():
        reasons.append("missing-proposition")
    if successors:
        reasons.append("claim-superseded")
    if not any(item["current_offline_support"] for item in evidence):
        reasons.append("no-current-offline-support")
    state = work["source_review"]["state"]
    if state != "verified":
        reasons.append("source-" + state)
    return {
        **_identity(row), "proposition": row.get("proposition"), "scope_note": note,
        "supersedes": row.get("supersedes"), "superseded_by": successors,
        "work": work, "evidence": evidence, "review_reasons": sorted(reasons),
        "empirical_applicability": "not-assessed",
    }


def _selected_claims(claims, requested_id, expected_digest):
    selected = [row for row in claims if row.get("status") == "ACCEPTED"
                and (requested_id is None or row["id"] == requested_id)]
    if requested_id is not None and not selected:
        raise ValueError(f"no accepted claim named {requested_id} at this commit")
    if expected_digest is not None:
        if requested_id is None or not SHA256_RE.fullmatch(expected_digest):
            raise ValueError("an expected claim digest requires one claim and a lowercase SHA-256")
        if not hmac.compare_digest(_identity(selected[0])["content_sha256"], expected_digest):
            raise ValueError(f"content hash differs for {requested_id}")
    return sorted(selected, key=lambda item: item["id"])


def claim_review(root: Path, commit: str, as_of: date, *, claim=None, expected_digest=None) -> dict:
    snapshot, review_registry = _snapshot(root, commit)
    rows = _registry_rows(root, snapshot)
    errors, reviews = _validate_snapshot(root, rows)
    if errors:
        raise ValueError("invalid Knowledge snapshot: " + " | ".join(errors))
    works, claims, evidence, _ = rows
    selected = _selected_claims(claims, claim, expected_digest)
    sources = _work_reports(root, works, reviews, as_of, {item["work_id"] for item in selected})
    support = _evidence_reports(evidence)
    replacements = _successors(claims, "ACCEPTED")
    results = [
        _claim(row, sources[row["work_id"]], support[row["id"]], replacements.get(row["id"], []))
        for row in selected
    ]
    return {
        "schema": "knowledge-claim-review/v1", "repository": "pH34r-pH/knowledge", "commit": commit,
        "registry_sha256": registry_fingerprint(snapshot), "review_registry": review_registry,
        "as_of": as_of.isoformat(), "live_readback": "not-performed", "claims": results,
        "summary": {
            "accepted": len(results),
            "superseded": sum(bool(row["superseded_by"]) for row in results),
            "needs_review": sum(bool(row["review_reasons"]) for row in results),
            "current_needing_review": sum(bool(row["review_reasons"]) and not row["superseded_by"]
                                          for row in results),
        },
    }


def _support_row(claim, item):
    work = claim["work"]
    source = work["source_review"]
    reasons = list(claim["review_reasons"])
    if item["superseded_by"]:
        reasons.append("cited-evidence-superseded")
    elif not item["current_offline_support"]:
        reasons.append("cited-evidence-unavailable")
    # The adapter verifies the support digest for retained offline spans only.
    support_digest = item["support_text_sha256"] if item["offline_validation"] in (
        "OFFLINE_FULL", "OFFLINE_CLAIM_EVIDENCE",
    ) else None
    return {
        "evidence_id": item["object_id"], "evidence_sha256": item["content_sha256"],
        "support_text_sha256": support_digest, "superseded_by": item["superseded_by"],
        "claim_id": claim["object_id"], "claim_sha256": claim["content_sha256"],
        "work_id": work["object_id"], "work_sha256": work["content_sha256"],
        "source_sha256": source["sha256"], "source_state": source["state"],
        "review_reasons": sorted(reasons),
    }


def support_review(report, pins):
    """Check only the declared evidence dependencies of one quotation or synthesis."""
    if not pins:
        raise ValueError("at least one evidence reference is required")
    available = {item["object_id"]: (claim, item)
                 for claim in report["claims"] for item in claim["evidence"]}
    selected = {}
    for identifier, expected in pins:
        if identifier not in available or identifier in selected:
            raise ValueError("unknown or repeated evidence reference for accepted claims")
        claim, item = available[identifier]
        if not SHA256_RE.fullmatch(expected) or not hmac.compare_digest(item["content_sha256"], expected):
            raise ValueError("expected the exact evidence record SHA-256")
        selected[identifier] = _support_row(claim, item)
    rows = [selected[key] for key in sorted(selected)]
    return {
        "schema": "knowledge-support-review/v1",
        **{k: report[k] for k in ("repository", "commit", "registry_sha256", "as_of", "live_readback")},
        "dependencies": rows,
        "summary": {"cited": len(rows), "needs_review": sum(bool(row["review_reasons"]) for row in rows)},
    }


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."))
    parser.add_argument("--commit", required=True)
    parser.add_argument("--as-of", required=True, help="ISO date for the local source review window")
    parser.add_argument("--claim", help="accepted KCLM identifier")
    parser.add_argument("--expected-content-sha256", help="independent Lab digest of the requested claim")
    parser.add_argument("--require-current", action="store_true", help="exit one on gaps for one named claim")
    parser.add_argument("--require-support", action="append", nargs=2, metavar=("EVIDENCE_ID", "SHA256"),
                        help="check one exact evidence record per citation, repeat for a synthesis")
    args = parser.parse_args(argv)
    try:
        if args.require_support and (args.claim is not None or args.expected_content_sha256 is not None
                                     or args.require_current):
            raise ValueError("--require-support cannot be combined with single-claim options")
        if args.require_current and args.claim is None:
            raise ValueError("--require-current requires --claim")
        report = claim_review(args.root.resolve(), args.commit, review_date(args.as_of),
                              claim=args.claim, expected_digest=args.expected_content_sha256)
        if args.require_support:
            report = support_review(report, args.require_support)
        print(json.dumps(report, sort_keys=True, allow_nan=False))
    except (ValueError, OSError, subprocess.SubprocessError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2
    return int((args.require_current or args.require_support is not None) and report["summary"]["needs_review"] > 0)


if __name__ == "__main__":
    raise SystemExit(main())
