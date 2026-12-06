#!/usr/bin/env python3
"""Validate evidence registers against 01_sources/schema.md.

Usage: python3 tools/validate_registers.py [extra.csv ...]
Exit code 1 if any error is found. Standard library only.
"""
import csv
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BASE_COLS = ["claim_id", "claim", "classification", "domain", "hypotheses", "entity", "metric",
             "value", "unit", "event_date", "source_url", "publisher", "pub_date", "source_tier",
             "deployment_level", "evidence_excerpt", "confidence", "contradicting_claims", "notes",
             "last_verified"]
POLICY_COLS = BASE_COLS + ["jurisdiction", "policy_stage", "chinese_title"]
CLASSES = {"VERIFIED_FACT", "COMPANY_CLAIM", "ESTIMATE", "HYPOTHESIS", "UNKNOWN"}
DOMAINS = {"shipments", "capacity", "pricing", "components", "technology", "economics", "policy",
           "funding", "procurement", "company", "trade", "labor", "market", "other"}
LEVELS = {"", "order", "loi", "capacity", "production", "shipment", "paid_deployment",
          "active_utilization"}
CONF = {"high", "medium", "low"}
STAGES = {"", "S1", "S2", "S3", "S4", "S5", "S6", "S7", "S8"}
REQUIRED = ["claim_id", "claim", "classification", "domain", "event_date", "source_url",
            "publisher", "pub_date", "source_tier", "evidence_excerpt", "confidence", "last_verified"]


def validate(path: Path, policy: bool, seen: set) -> list:
    errs = []
    with path.open(newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        expected = POLICY_COLS if policy else BASE_COLS
        if reader.fieldnames != expected:
            return [f"{path}: header mismatch.\n  got {reader.fieldnames}\n  want {expected}"]
        id_re = re.compile(r"^P-\d{4}-\d{4}$" if policy else r"^C-\d{4}-\d{4}$")
        for i, row in enumerate(reader, start=2):
            loc = f"{path.name}:{i} {row.get('claim_id', '')}"
            for col in REQUIRED:
                if not (row.get(col) or "").strip():
                    if not (col == "source_url" and row.get("classification") == "UNKNOWN"):
                        errs.append(f"{loc}: missing {col}")
            cid = row["claim_id"].strip()
            if not id_re.match(cid):
                errs.append(f"{loc}: bad claim_id format")
            if cid in seen:
                errs.append(f"{loc}: duplicate claim_id")
            seen.add(cid)
            if row["classification"] not in CLASSES:
                errs.append(f"{loc}: bad classification {row['classification']!r}")
            if row["domain"] not in DOMAINS:
                errs.append(f"{loc}: bad domain {row['domain']!r}")
            if row["deployment_level"] not in LEVELS:
                errs.append(f"{loc}: bad deployment_level {row['deployment_level']!r}")
            if row["confidence"] not in CONF:
                errs.append(f"{loc}: bad confidence {row['confidence']!r}")
            if row["source_tier"] not in {"1", "2", "3", "4"}:
                errs.append(f"{loc}: bad source_tier {row['source_tier']!r}")
            if row["source_tier"] == "4" and row["classification"] == "VERIFIED_FACT":
                errs.append(f"{loc}: Tier 4 cannot support VERIFIED_FACT")
            if "snippet-only" in (row["notes"] or "") and row["confidence"] == "high":
                errs.append(f"{loc}: snippet-only claim cannot be high confidence")
            if row["value"].strip():
                try:
                    float(row["value"])
                except ValueError:
                    errs.append(f"{loc}: value not numeric {row['value']!r}")
            if policy and row["policy_stage"] not in STAGES:
                errs.append(f"{loc}: bad policy_stage {row['policy_stage']!r}")
    return errs


def main() -> int:
    seen: set = set()
    targets = [(ROOT / "01_sources/claims_register.csv", False),
               (ROOT / "12_china_policy_intelligence/Policy_Evidence_Register.csv", True)]
    for extra in sys.argv[1:]:
        p = Path(extra)
        with p.open(encoding="utf-8") as f:
            is_policy = "policy_stage" in f.readline()
        targets.append((p, is_policy))
    errors = []
    counts = {}
    for path, policy in targets:
        errors += validate(path, policy, seen)
        with path.open(encoding="utf-8") as f:
            counts[path.name] = sum(1 for _ in csv.DictReader(f))
    for name, n in counts.items():
        print(f"{name}: {n} rows")
    if errors:
        print(f"\n{len(errors)} error(s):")
        print("\n".join(errors[:200]))
        return 1
    print("OK — no schema errors")
    return 0


if __name__ == "__main__":
    sys.exit(main())
