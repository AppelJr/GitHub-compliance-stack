#!/usr/bin/env python3
"""
validate_controls.py — Structural + schema presence validator for sovereignty compliance lanes.
Local-first. Network off by default. No provider calls without explicit owner approval. Fail-closed on missing required structure.

Usage:
  python scripts/validate_controls.py --schema-only
  python scripts/validate_controls.py --lane github-copilot
  python scripts/validate_controls.py --all
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]

REQUIRED_TOP_LEVEL = [
    "LICENSES",
    "lanes",
    "policy",
    "provenance",
    "scar",
    "scripts",
    "tests",
    "docs",
]

REQUIRED_SCAR = [
    "scar/audit/append_only",
    "scar/companies",
    "scar/recovery/recovery_receipts",
    "scar/registry/companies",
    "scar/registry/conversations",
    "scar/registry/owners",
]

REQUIRED_LICENSE_FILES = [
    "LICENSES/SOVEREIGNTY-LICENSE-2.2.3.md",
    "LICENSES/COMMERCIAL-ROYALTY-SCHEDULE.md",
    "LICENSES/THIRD-PARTY-NOTICES.md",
    "LICENSES/VERSION-HISTORY.md",
]


def load_manifest() -> dict[str, Any]:
    manifest_path = ROOT / "provenance" / "ownership-manifest.json"
    if not manifest_path.is_file():
        print(f"FAIL: missing ownership-manifest.json at {manifest_path}")
        sys.exit(1)
    with manifest_path.open(encoding="utf-8") as f:
        return json.load(f)


def check_path(rel: str) -> bool:
    return (ROOT / rel).exists()


def validate_structure() -> list[str]:
    errors: list[str] = []
    for d in REQUIRED_TOP_LEVEL:
        if not check_path(d):
            errors.append(f"missing top-level directory: {d}")
    for d in REQUIRED_SCAR:
        if not check_path(d):
            errors.append(f"missing scar path: {d}")
    for f in REQUIRED_LICENSE_FILES:
        if not check_path(f):
            errors.append(f"missing license file: {f}")
    if not check_path("provenance/ownership-manifest.json"):
        errors.append("missing provenance/ownership-manifest.json")
    if not check_path("scripts/validate_controls.py"):
        errors.append("missing scripts/validate_controls.py")
    if not check_path("docs/architecture-and-control-boundaries.md"):
        errors.append("missing docs/architecture-and-control-boundaries.md")
    return errors


def validate_lane(lane_id: str, manifest: dict[str, Any]) -> list[str]:
    errors: list[str] = []
    lanes = {l["id"]: l for l in manifest.get("lanes", [])}
    if lane_id not in lanes:
        errors.append(f"lane '{lane_id}' not declared in ownership-manifest.json")
        return errors
    lane = lanes[lane_id]
    policy_path = lane.get("policy_path")
    if policy_path and not check_path(policy_path):
        errors.append(f"lane '{lane_id}': missing policy file {policy_path}")
    lane_yaml = f"lanes/{lane_id}.yaml"
    if not check_path(lane_yaml):
        errors.append(f"lane '{lane_id}': missing {lane_yaml}")
    return errors


def main() -> None:
    parser = argparse.ArgumentParser(description="Sovereignty lane structural validator")
    parser.add_argument("--schema-only", action="store_true", help="Only check required structure")
    parser.add_argument("--lane", type=str, help="Validate a specific lane id")
    parser.add_argument("--all", action="store_true", help="Validate every declared lane")
    args = parser.parse_args()

    errors = validate_structure()
    manifest = None
    try:
        manifest = load_manifest()
    except Exception as e:
        errors.append(f"manifest load failed: {e}")

    if args.lane and manifest:
        errors.extend(validate_lane(args.lane, manifest))
    elif args.all and manifest:
        for lane in manifest.get("lanes", []):
            errors.extend(validate_lane(lane["id"], manifest))

    if errors:
        print("FAIL — structural / schema violations:")
        for e in errors:
            print(f"  - {e}")
        sys.exit(1)

    print("PASS — structure and schema presence OK (local-first, network off by default)")
    if args.schema_only:
        print("  (schema-only mode; policy content not evaluated)")
    sys.exit(0)


if __name__ == "__main__":
    main()
