# Command Center — Metadata-Only Adapter Prototype

**Status:** offline prototype; synthetic payloads only; no enrollment or runtime integration.

## Purpose

This prototype consumes a caller-supplied metadata object and checks it against the immutable repository identity reference for contract **DRDK-FPI-002** in OS-AI. It emits a registry reference with either `MATCH` or `STALE`. It does not retrieve the contract, call GitHub, inspect repository contents, or dispatch work.

The contract reference is pinned to OS-AI blob `00cd67a5b2250b0d7fc5f5d49d565aac74c926f0`. The source repository identity is GitHub repository ID `1471727658`, canonical owner/name, `main`, public visibility, and inspected main SHA `3cb9e872e76e85011a806f4e371e562aef9f809f`.

## Run locally

```bash
python -m unittest discover -s tests -p "test_metadata_adapter.py" -v
python integrations/metadata_adapter.py path/to/synthetic-metadata.json
```

Input accepts exactly five metadata fields: repository ID, owner/name, default branch, visibility and main SHA. Extra fields—including source code, tokens, private data or arbitrary payloads—are rejected. A changed SHA returns `STALE`; it is not silently repinned.

## Permission boundary

- Allowed operation: `registry_reference` only.
- Enrollment: `not_enrolled`.
- Runtime: disabled.
- Network calls: none.
- GitHub API calls: none.
- Source/code/assets/memory transfer: none.
- Secrets or private data: not accepted.
- Writes, dispatch, publish, deploy, delete and force-push: not implemented.

The reference JSON stores contract location and Git blob SHA plus repository metadata only. It does not copy the OS-AI contract document. Any future API-backed metadata read, enrollment, execution or cross-repository write requires a separate Owner-approved contract and security review.

## Evidence limitations

Unit tests exercise synthetic objects and fail-closed validation. They do not prove a live GitHub connection, runtime adapter, cross-repository synchronization or production readiness.
