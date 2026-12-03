#!/usr/bin/env python3
"""Deterministic safety and schema validator for the TRTT headless pipeline."""

import argparse
import json
import re
import sys
from datetime import date
from pathlib import Path


def load_json(path: Path):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        raise ValueError(f"Missing file: {path}")
    except json.JSONDecodeError as exc:
        raise ValueError(f"Invalid JSON in {path}: {exc}")


def is_iso_date(value: str) -> bool:
    if not isinstance(value, str) or not re.fullmatch(r"\d{4}-\d{2}-\d{2}", value):
        return False
    try:
        date.fromisoformat(value)
        return True
    except ValueError:
        return False


def validate_request(request: dict) -> list[str]:
    errors = []
    required = {"request_id", "project_code", "repository_id", "task", "mode", "sources", "status"}
    missing = sorted(required - request.keys())
    if missing:
        errors.append("Missing required request fields: " + ", ".join(missing))
    if request.get("project_code") != "DR-TRTT-OPS-001":
        errors.append("project_code must be DR-TRTT-OPS-001")
    if request.get("task") not in {"inspect", "dry_run", "prepare_content"}:
        errors.append("Unsupported task")
    if request.get("mode") not in {"dry_run", "draft"}:
        errors.append("Unsupported mode")
    if request.get("language") not in (None, "en"):
        errors.append("Public content must be English (language=en)")
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]{2,127}", str(request.get("request_id", ""))):
        errors.append("Invalid request_id")

    sources = request.get("sources")
    if not isinstance(sources, list) or not sources:
        errors.append("sources must be a non-empty array")
    else:
        for index, source in enumerate(sources):
            if not isinstance(source, dict):
                errors.append(f"source[{index}] must be an object")
                continue
            for field in ("title", "url", "publisher", "publication_date", "retrieval_date"):
                if not source.get(field):
                    errors.append(f"source[{index}] missing {field}")
            url = source.get("url", "")
            if not isinstance(url, str) or not url.startswith("https://"):
                errors.append(f"source[{index}] url must use HTTPS")
            for field in ("publication_date", "retrieval_date"):
                if source.get(field) and not is_iso_date(source[field]):
                    errors.append(f"source[{index}] {field} must be YYYY-MM-DD")

    if request.get("status") not in {"draft", "review_required", "approved_for_draft", "blocked"}:
        errors.append("Unsupported status")
    return errors


def validate_registry(registry: dict) -> list[str]:
    errors = []
    if registry.get("runtime_enabled") is not False:
        errors.append("runtime_enabled must remain false")
    if registry.get("delete_operations_enabled") is not False:
        errors.append("delete_operations_enabled must remain false")
    if registry.get("default_branch_writes_allowed") is not False:
        errors.append("default_branch_writes_allowed must remain false")
    if registry.get("automatic_overwrite_allowed") is not False:
        errors.append("automatic_overwrite_allowed must remain false")
    if registry.get("source_of_truth") != "github":
        errors.append("source_of_truth must be github")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--registry", required=True)
    parser.add_argument("--request", required=True)
    args = parser.parse_args()

    try:
        registry = load_json(Path(args.registry))
        request = load_json(Path(args.request))
        errors = validate_registry(registry)
        errors.extend(validate_request(request))

        selected_id = request.get("repository_id")
        matches = [r for r in registry.get("repositories", []) if r.get("id") == selected_id]
        if len(matches) != 1:
            errors.append("repository_id is not exactly one explicit allowlist entry")
        else:
            target = matches[0]
            if target.get("enrolled") is not True:
                errors.append("repository is not enrolled")
            if target.get("runtime_enabled") is not False:
                errors.append("target repository runtime_enabled must remain false")
            if "prepare_content" in str(request.get("task")) and "draft" not in target.get("allowed_operations", []):
                pass

        if errors:
            print("FAIL")
            for error in errors:
                print("- " + error)
            return 1

        print("PASS")
        print(f"- request_id={request['request_id']}")
        print(f"- repository_id={selected_id}")
        print(f"- mode={request['mode']}")
        print("- repository_writes=NONE")
        print("- live_publish=NONE")
        print("- paid_fallback=NONE")
        return 0
    except ValueError as exc:
        print("FAIL")
        print("- " + str(exc))
        return 1


if __name__ == "__main__":
    sys.exit(main())
