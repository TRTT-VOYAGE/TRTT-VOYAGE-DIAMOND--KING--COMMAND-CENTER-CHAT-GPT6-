import copy
import json
import unittest
from pathlib import Path

from integrations.metadata_adapter import (
    REFERENCE_PATH,
    normalize_metadata,
    validate_reference,
)


class MetadataAdapterTests(unittest.TestCase):
    def setUp(self):
        self.reference = json.loads(REFERENCE_PATH.read_text(encoding="utf-8"))
        self.payload = {
            "repository_id": 1471727658,
            "repository": "TRTT-VOYAGE/TRTT-VOYAGE-DIAMOND--KING--COMMAND-CENTER-CHAT-GPT6-",
            "default_branch": "main",
            "visibility": "public",
            "main_sha": "3cb9e872e76e85011a806f4e371e562aef9f809f",
        }

    def test_exact_pinned_metadata_matches(self):
        result = normalize_metadata(self.payload, self.reference)
        self.assertEqual(result["status"], "MATCH")
        self.assertEqual(result["operation"], "registry_reference")
        self.assertFalse(result["runtime_enabled"])
        self.assertEqual(result["enrollment_status"], "not_enrolled")

    def test_changed_main_sha_is_stale_not_silently_accepted(self):
        changed = dict(self.payload, main_sha="a" * 40)
        result = normalize_metadata(changed, self.reference)
        self.assertEqual(result["status"], "STALE")

    def test_wrong_repository_id_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "repository ID"):
            normalize_metadata(dict(self.payload, repository_id=1), self.reference)

    def test_wrong_repository_name_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "repository name"):
            normalize_metadata(dict(self.payload, repository="TRTT-VOYAGE/other"), self.reference)

    def test_wrong_default_branch_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "default branch"):
            normalize_metadata(dict(self.payload, default_branch="develop"), self.reference)

    def test_wrong_visibility_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "visibility"):
            normalize_metadata(dict(self.payload, visibility="private"), self.reference)

    def test_extra_payload_field_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "unexpected fields"):
            normalize_metadata(dict(self.payload, source_code="must-not-enter"), self.reference)

    def test_missing_payload_field_is_rejected(self):
        invalid = dict(self.payload)
        invalid.pop("main_sha")
        with self.assertRaisesRegex(ValueError, "missing or unexpected"):
            normalize_metadata(invalid, self.reference)

    def test_malformed_sha_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "full lowercase Git SHA"):
            normalize_metadata(dict(self.payload, main_sha="not-a-sha"), self.reference)

    def test_runtime_enablement_is_rejected(self):
        invalid = copy.deepcopy(self.reference)
        invalid["runtime_enabled"] = True
        with self.assertRaisesRegex(ValueError, "runtime disabled"):
            validate_reference(invalid)

    def test_operation_broadening_is_rejected(self):
        invalid = copy.deepcopy(self.reference)
        invalid["allowed_operations"] = ["registry_reference", "source_sync"]
        with self.assertRaisesRegex(ValueError, "only registry_reference"):
            validate_reference(invalid)

    def test_contract_reference_sha_is_pinned_and_validated(self):
        invalid = copy.deepcopy(self.reference)
        invalid["contract_blob_sha"] = "bad"
        with self.assertRaisesRegex(ValueError, "contract blob SHA"):
            validate_reference(invalid)

    def test_mutable_contract_url_is_rejected(self):
        invalid = copy.deepcopy(self.reference)
        invalid["contract_url"] = "https://github.com/TRTT-VOYAGE/DR-DK-SOVEREIGN-AI-OS/blob/main/contracts/first-party/drdk-fpi-002.json"
        with self.assertRaisesRegex(ValueError, "pinned to the verified OS-AI merge commit"):
            validate_reference(invalid)

    def test_changed_contract_blob_sha_is_rejected(self):
        invalid = copy.deepcopy(self.reference)
        invalid["contract_blob_sha"] = "1" * 40
        with self.assertRaisesRegex(ValueError, "does not match the verified contract object"):
            validate_reference(invalid)

    def test_source_access_cannot_be_broadened(self):
        invalid = copy.deepcopy(self.reference)
        invalid["source_access"] = "read_repository"
        with self.assertRaisesRegex(ValueError, "metadata-reference-only"):
            validate_reference(invalid)


if __name__ == "__main__":
    unittest.main()
