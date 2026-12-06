"""Offline metadata-only adapter; it never fetches or writes to GitHub."""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

REFERENCE_PATH = Path(__file__).with_name("metadata_adapter_reference.json")
PAYLOAD_KEYS = {"repository_id", "repository", "default_branch", "visibility", "main_sha"}
REFERENCE_KEYS = {
    "schema_version", "contract_id", "contract_repository", "contract_path",
    "contract_url", "contract_blob_sha", "source_repository",
    "source_repository_id", "source_default_branch", "source_visibility",
    "source_inspected_main_sha", "source_access", "enrollment_status",
    "runtime_enabled", "allowed_operations", "denied_operations",
}
EXPECTED_CONTRACT_BLOB_SHA = "00cd67a5b2250b0d7fc5f5d49d565aac74c926f0"
CONTRACT_COMMIT = "3711cc077ecd496effe55dbd19d43f63b82ac2fa"
EXPECTED_CONTRACT_URL = (
    "https://github.com/TRTT-VOYAGE/DR-DK-SOVEREIGN-AI-OS/blob/"
    + CONTRACT_COMMIT
    + "/contracts/first-party/drdk-fpi-002.json"
)
DENIED_OPERATIONS = {
    "code_copy", "source_sync", "secret_read", "private_data_transfer", "publish",
    "deploy", "delete", "force_push", "write_dispatch", "asset_copy", "memory_export",
}
EXPECTED_REPOSITORY = (
    "TRTT-VOYAGE/TRTT-VOYAGE-DIAMOND--KING--COMMAND-CENTER-CHAT-GPT6-"
)


def validate_reference(reference: dict[str, Any]) -> None:
    """Fail closed if the pinned OS-AI contract reference is broadened or malformed."""
    if not isinstance(reference, dict) or set(reference) != REFERENCE_KEYS:
        raise ValueError("contract reference has missing or unexpected fields")
    if reference["schema_version"] != "1.0" or reference["contract_id"] != "DRDK-FPI-002":
        raise ValueError("unexpected first-party contract identity")
    if reference["contract_repository"] != "TRTT-VOYAGE/DR-DK-SOVEREIGN-AI-OS":
        raise ValueError("contract must reference the canonical OS-AI repository")
    if reference["contract_path"] != "contracts/first-party/drdk-fpi-002.json":
        raise ValueError("unexpected contract path")
    if reference["contract_url"] != EXPECTED_CONTRACT_URL:
        raise ValueError("contract URL must remain pinned to the verified OS-AI merge commit")
    if reference["contract_blob_sha"] != EXPECTED_CONTRACT_BLOB_SHA:
        raise ValueError("contract blob SHA does not match the verified contract object")
    if reference["source_repository"] != EXPECTED_REPOSITORY:
        raise ValueError("source repository identity mismatch")
    if type(reference["source_repository_id"]) is not int or reference["source_repository_id"] != 1471727658:
        raise ValueError("source repository ID mismatch")
    if reference["source_default_branch"] != "main" or reference["source_visibility"] != "public":
        raise ValueError("source repository metadata mismatch")
    if not isinstance(reference["source_inspected_main_sha"], str) or not re.fullmatch(
        r"[0-9a-f]{40}", reference["source_inspected_main_sha"]
    ):
        raise ValueError("pinned source main SHA is invalid")
    if reference["source_access"] != "metadata_reference_only":
        raise ValueError("source access must remain metadata-reference-only")
    if reference["enrollment_status"] != "not_enrolled" or reference["runtime_enabled"] is not False:
        raise ValueError("adapter must remain not enrolled and runtime disabled")
    if reference["allowed_operations"] != ["registry_reference"]:
        raise ValueError("only registry_reference may be allowed")
    denied = reference["denied_operations"]
    if not isinstance(denied, list) or len(denied) != len(set(denied)) or not DENIED_OPERATIONS.issubset(denied):
        raise ValueError("all source-transfer and sensitive operations must remain denied")


def normalize_metadata(payload: dict[str, Any], reference: dict[str, Any]) -> dict[str, Any]:
    """Return a registry reference from a synthetic metadata-only payload.

    No network, repository contents, secrets, write operations, or dispatch are used.
    A changed main SHA is reported as STALE rather than silently accepted.
    """
    validate_reference(reference)
    if not isinstance(payload, dict) or set(payload) != PAYLOAD_KEYS:
        raise ValueError("metadata payload has missing or unexpected fields")
    if type(payload["repository_id"]) is not int or payload["repository_id"] != reference["source_repository_id"]:
        raise ValueError("repository ID does not match the pinned contract")
    if payload["repository"] != reference["source_repository"]:
        raise ValueError("repository name does not match the pinned contract")
    if payload["default_branch"] != reference["source_default_branch"]:
        raise ValueError("default branch does not match the pinned contract")
    if payload["visibility"] != reference["source_visibility"]:
        raise ValueError("repository visibility does not match the pinned contract")
    if not isinstance(payload["main_sha"], str) or not re.fullmatch(r"[0-9a-f]{40}", payload["main_sha"]):
        raise ValueError("main_sha must be a full lowercase Git SHA")

    matched = payload["main_sha"] == reference["source_inspected_main_sha"]
    return {
        "status": "MATCH" if matched else "STALE",
        "operation": "registry_reference",
        "contract_id": reference["contract_id"],
        "contract_blob_sha": reference["contract_blob_sha"],
        "repository": reference["source_repository"],
        "repository_id": reference["source_repository_id"],
        "default_branch": reference["source_default_branch"],
        "visibility": reference["source_visibility"],
        "inspected_main_sha": reference["source_inspected_main_sha"],
        "observed_main_sha": payload["main_sha"],
        "source_access": "metadata_reference_only",
        "enrollment_status": "not_enrolled",
        "runtime_enabled": False,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("payload", type=Path, help="JSON file containing metadata fields only")
    parser.add_argument("--reference", type=Path, default=REFERENCE_PATH)
    args = parser.parse_args()
    try:
        payload = json.loads(args.payload.read_text(encoding="utf-8"))
        reference = json.loads(args.reference.read_text(encoding="utf-8"))
        result = normalize_metadata(payload, reference)
    except (OSError, json.JSONDecodeError, ValueError) as exc:
        print(f"BLOCKED: {exc}", file=sys.stderr)
        return 2
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0 if result["status"] == "MATCH" else 1


if __name__ == "__main__":
    raise SystemExit(main())
