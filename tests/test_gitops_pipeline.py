import json
import tempfile
import unittest
from pathlib import Path

import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import validate_gitops_pipeline as validator


class PipelineValidatorTests(unittest.TestCase):
    def test_registry_and_sample_request_pass(self):
        root = Path(__file__).resolve().parents[1]
        registry = json.loads((root / "automation/repository-registry.json").read_text())
        request = json.loads((root / "automation/sample-content-request.json").read_text())
        self.assertEqual(validator.validate_registry(registry), [])
        self.assertEqual(validator.validate_request(request), [])

    def test_delete_and_default_write_guards_rejected(self):
        registry = {
            "runtime_enabled": False,
            "delete_operations_enabled": True,
            "default_branch_writes_allowed": True,
            "automatic_overwrite_allowed": False,
            "source_of_truth": "github",
        }
        errors = validator.validate_registry(registry)
        self.assertTrue(any("delete_operations_enabled" in e for e in errors))
        self.assertTrue(any("default_branch_writes_allowed" in e for e in errors))

    def test_http_source_rejected(self):
        request = {
            "request_id": "test-request-001",
            "project_code": "DR-TRTT-OPS-001",
            "repository_id": "command-center",
            "task": "prepare_content",
            "mode": "draft",
            "language": "en",
            "sources": [{
                "title": "Example", "url": "http://example.com", "publisher": "Example",
                "publication_date": "2026-12-03", "retrieval_date": "2026-12-03"
            }],
            "status": "draft",
        }
        errors = validator.validate_request(request)
        self.assertTrue(any("HTTPS" in e for e in errors))


if __name__ == "__main__":
    unittest.main()
