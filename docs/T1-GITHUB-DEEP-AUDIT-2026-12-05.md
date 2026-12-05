# T-1 — GitHub Deep Audit Snapshot
Date: 2026-12-05
Status: PARTIAL AUDIT — NOT A FULL GITHUB CERTIFICATION

## Scope and method
Read-only inspection of repository metadata, default-branch root trees, selected `.github/workflows` directories, selected workflow YAML, branch metadata, recent Actions runs, and failed-job logs. No secrets values, repository settings writes, visibility changes, deployments, publications, branch deletions, or merges were performed.

The six exact repository URLs most recently supplied by the Owner were checked:
- `TRTT-VOYAGE/TRTT-VOYAGE-ALL-LIVE`: FOUND; repository ID 1397728099; public; default branch `main`.
- `TRTT-VOYAGE/DDR-DK-SOVEREIGN-AI-OS`: NOT FOUND (GitHub API 404 through the connected account).
- `TRTT-VOYAGE/TRTT-VOYAGE-DIAMOND--KING--COMMAND-CENTER-CHAT-GPT6-`: FOUND; repository ID 1471727658; public; default branch `main`.
- `TRTT-VOYAGE/TRTT-VOYAGE-LERLING-JOURNEY-FROM-DIAMOND-KING-`: FOUND; repository ID 1474749756; public; default branch `main`.
- `TRTT-VOYAGE/DR-DK-SAAS-NEW`: FOUND; repository ID 1475402329; public; default branch `main`.
- `TRTT-VOYAGE/TRTT-VOYAGE-DIAMOND-KING--PRIVATE-VAULT`: FOUND; repository ID 1471738231; currently PUBLIC; default branch `main`.

Important identity distinction: the older `TRTT-VOYAGE/DR-DK-SOVEREIGN-AI-OS` exists as repository ID 1475803227, public, main. It is not silently treated as the newly supplied `DDR-DK-SOVEREIGN-AI-OS`; the latter remains NOT FOUND in this audit. Historical OS-AI work and PRs on the old DR-DK repository are not evidence about the DDR-DK URL.

Additional historical core repositories checked for context:
- `TRTT-VOYAGE/ABU-TAHER`: FOUND; ID 529331693; public; main.
- `TRTT-VOYAGE/DK-IDEAS-GODOWN`: FOUND; ID 1474891277; private; main.

## Repository structure and workflow observations
| Repository | Root/workflow observations |
|---|---|
| ALL-LIVE | Large mixed publishing/tool/code repository. More than 40 workflow files are present, including CI, CodeQL, Pages, Blogger draft, content sync, indexing, and bot automation. |
| Old DR-DK OS-AI (not DDR-DK) | Contains control-plane, agent-bridge, registry, tests and a substantial workflow suite. Execution-worker workflow validates trigger registry and runs selected health/readiness probes; this file alone does not prove broad multi-repository autonomous execution. |
| Command Center | Focused owner command/memory workspace; three workflows observed: CodeQL, repository documentation validation, central dispatcher. |
| Learning Journey | Documentation/product-journey repository with static site and two workflows: documentation validation and Pages. |
| DR-DK-SAAS-NEW | Multiple standalone browser tools, catalogue/portfolio docs and six validation workflows. This supports a tools-showroom prototype; it does not prove hosted SaaS accounts, billing, multi-tenant storage or production SaaS operations. |
| Private Vault | Currently PUBLIC despite its name; root contains README, memory and operations directories. No `.github/workflows` directory was found. |
| ABU-TAHER | Profile/CV repository. No `.github/workflows` directory was found. |
| DK-IDEAS-GODOWN | Private ideas warehouse. No `.github/workflows` directory was found. |

## Automation and safety findings
1. ALL-LIVE `blogger-direct-publish.yml` is explicitly disabled and its body states it was disabled to prevent unexpected publishing on pushes to main. Good safety direction; do not re-enable without a separate owner decision.
2. ALL-LIVE `trtt-blogger-telegram.yml` requires a manual workflow dispatch with an explicit boolean owner confirmation before Telegram forwarding.
3. ALL-LIVE `trtt-master-control.yml` can create Blogger DRAFTS from a manual dispatch or an issue carrying the `trtt-task` label. The inspected workflow calls Blogger with `isDraft=true`; this is draft creation, not live publishing.
4. ALL-LIVE `trtt-24-7-pipeline.yml` includes a nightly health-check schedule and a backup-preparation step. The inspected backup step creates a local tar archive and checks for a GitLab token; it does not demonstrate a completed remote backup/restore.
5. The old OS-AI execution-worker YAML is a bounded test/probe workflow. It should not be described as a proven full GitHub-wide GitOps worker until an opted-in cross-repository task is executed and read back.

## Branch protection snapshot
- Command Center `main`: API reports `protected=false`.
- Old DR-DK OS-AI `main`: API reports `protected=false`.
- Learning Journey `main`: API reports `protected=false`.
- DR-DK-SAAS-NEW `main`: API reports `protected=false`.
- ALL-LIVE `main`: branch object reports `protected=true`, while the same response reports protection `enabled=false` and required checks enforcement `off`. This is internally inconsistent and needs a fresh settings-level owner review; no settings were changed.
- Branch protection for Vault, ABU-TAHER and DK-IDEAS-GODOWN was not verified.

## Recent CI evidence — ALL-LIVE
Recent main-branch runs observed on 2026-12-05:
- CodeQL run 47490931972: FAILURE; JavaScript/TypeScript and Python CodeQL analysis jobs both failed at “Perform CodeQL analysis”; log reports a CodeQL configuration error. Root cause needs deeper CodeQL configuration review.
- Pages build run 47490931940: FAILURE; existing project tests failed with Node syntax error `Unexpected token 'function'`; deploy job was skipped.
- T4 Blog Source Validation run 47490931929: FAILURE; validation rejected a legacy/third-party brand residue in a Vercel hostname.
- Pages dynamic workflow run 47490928476: SUCCESS, but this does not cancel out the separate failing safe-build workflow above.
- Next.js app validation on PR run 47490907160: SUCCESS; the broader repository CI, T4 validation and CodeQL runs for that PR failed.

Recent evidence links:
- https://github.com/TRTT-VOYAGE/TRTT-VOYAGE-ALL-LIVE/actions/runs/47490931972
- https://github.com/TRTT-VOYAGE/TRTT-VOYAGE-ALL-LIVE/actions/runs/47490931940
- https://github.com/TRTT-VOYAGE/TRTT-VOYAGE-ALL-LIVE/actions/runs/47490931929
- https://github.com/TRTT-VOYAGE/TRTT-VOYAGE-ALL-LIVE/actions/runs/47490928476

Command Center recent CodeQL run 47496477047 completed SUCCESS on the T-33 trace branch. DR-DK-SAAS-NEW recent T-10 validation runs observed SUCCESS. These are workflow-specific results, not blanket repository health certification.

## Inventory reconciliation
The earlier T-31 OS-AI inventory records 237 owner repositories (226 forks and 11 first-party candidates by its historical search cross-check). In this T-1 session, the connected GitHub owner-list endpoint returned 100 repositories at offset 0 and an empty result at offset 100, so the 237 count could not be independently reproduced through that endpoint. Treat 237 as the previous recorded inventory, not as a newly revalidated count. Fork status, upstream parent, licensing/provenance and commercial reuse rights were not audited for the full fleet.

## Risks and next priorities
1. Resolve the exact DDR-DK repository identity with GitHub access or an Owner-confirmed corrected URL; do not substitute the old DR-DK repository.
2. Review ALL-LIVE CodeQL configuration and the failing Node test; fix the T4 residue only after confirming the intended canonical domain.
3. Reconcile ALL-LIVE main protection metadata and enable consistent required checks only after a separately scoped settings approval.
4. Review main-branch protection on the other core repositories.
5. Perform a full paginated inventory and fork-parent/licence/provenance audit; the present owner-list endpoint did not reproduce the prior 237 count.
6. Review Private Vault exposure with the Owner. It remains PUBLIC; no visibility change or secret scan was performed.
7. Prove GitOps using one opted-in non-production repository task, with branch → PR → checks → read-back. Until then, cross-repository autonomous execution remains NOT TESTED.

## Explicit non-claims
This is not a full security audit, secret scan, licence opinion, backup/restore test, production deployment check, or proof that all repositories are original SaaS products. No secret values were accessed. No repository was enrolled, modified, deployed, published, deleted, archived, made private, or merged as part of this read-only audit.

Marker: `t1-github-deep-audit-20261205`
