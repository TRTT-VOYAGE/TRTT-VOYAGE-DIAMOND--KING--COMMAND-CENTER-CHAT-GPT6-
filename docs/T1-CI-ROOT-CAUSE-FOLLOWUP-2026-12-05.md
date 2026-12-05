# T-1 — CI Root-Cause Follow-up
Date: 2026-12-05
Status: READ-ONLY DIAGNOSTIC ADDENDUM

## Scope
Follow-up inspection of failed GitHub Actions jobs in `TRTT-VOYAGE/TRTT-VOYAGE-ALL-LIVE`. Source files and workflows were read at commit `2871af7c199c2f67e462e84e35980935d3a9c8b3`, the commit checked out by the failed runs. No source or workflow files were changed.

## Confirmed failure causes

### 1. CodeQL upload configuration conflict
- Run: https://github.com/TRTT-VOYAGE/TRTT-VOYAGE-ALL-LIVE/actions/runs/47490931972
- Workflow: `.github/workflows/codeql-analysis.yml`
- The workflow explicitly initializes CodeQL through the advanced workflow action. The job log reports that SARIF from advanced configurations cannot be processed while CodeQL default setup is enabled.
- Both JavaScript/TypeScript and Python analysis jobs fail at result upload with the same configuration conflict.
- The JavaScript analysis also reports parse errors in three source files. The scan reports coverage of 127/127 HTML, 84/84 JavaScript, 44/44 GitHub Actions, and 8/8 TypeScript files before upload failure.
- Diagnosis: default setup and advanced setup are simultaneously active; the parse errors are additional code-quality issues, not the stated SARIF upload blocker.

### 2. Pages safe-build JavaScript syntax failure
- Run: https://github.com/TRTT-VOYAGE/TRTT-VOYAGE-ALL-LIVE/actions/runs/47490931940
- Failed job: `build`, step `Run existing project tests`.
- `npm test` runs `node --check trtt-blog-menu.js` as part of `test:legacy`.
- The source contains an early close of `createMenuItem`, subsequent statements outside the intended function, and incomplete/nested function boundaries around `renderMenu` and `installMenu`. Node reports a syntax error at the next function declaration.
- Because the test step fails, production-build validation and Pages artifact/deploy steps are skipped.
- Diagnosis: source syntax/brace structure must be repaired and tested before any Pages deployment can be considered.

### 3. Blogger theme source validation failure
- Run: https://github.com/TRTT-VOYAGE/TRTT-VOYAGE-ALL-LIVE/actions/runs/47490931929
- Failed job: `source-validation`, step `Validate Blogger theme XML and preserved widgets`.
- `scripts/validate_blogger_theme.py` explicitly rejects a legacy Vercel hostname if it appears in the Blogger theme XML. The current theme XML still contains that prohibited residue in the configured menu destination.
- The validator stops before subsequent menu-script and wiki validation steps.
- Diagnosis: owner must confirm the intended canonical destination, then the theme and validator's expected menu configuration can be reconciled. No replacement URL is assumed in this audit.

## Boundaries and next actions
- This is diagnosis only. No repair, workflow toggle, default-setup change, theme edit, publishing, or deployment was performed.
- Fixing the CodeQL setup requires an owner-approved choice between GitHub default setup and the advanced workflow configuration; do not disable either automatically.
- Fixing the menu script requires a scoped source change and regression tests.
- Fixing the theme requires the Owner-confirmed canonical destination before editing.
- These three failures are separate from the independent successful dynamic Pages run; one successful workflow does not establish full repository health.

## T-1 completion status
T-1 remains PARTIAL. The exact DDR-DK repository URL remains unresolved; the historical 237-repository inventory was not independently reproduced; full fork-parent, licensing/provenance, secret scanning, backup/restore, and cross-repository execution remain NOT TESTED / NOT VERIFIED.

Marker: `t1-ci-root-cause-followup-20261205`
