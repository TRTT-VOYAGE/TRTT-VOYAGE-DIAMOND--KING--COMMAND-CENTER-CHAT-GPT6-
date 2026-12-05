# TRTT Voyage Core-9 and Owned-Fork Ecosystem Inventory

Date: 2026-12-05  
Project: `DR-TRTT-OPS-001`  
Status: INVENTORY PARTIAL; TAGGING AUTOMATION IMPLEMENTED AS DRY-RUN-FIRST WORKFLOW, NOT EXECUTED.

## 1. Owner-repository discovery

GitHub owner search returned 237 repository records. The `fork:false` query returned 11 repositories; each of those 11 was then fetched individually from the GitHub repository API and confirmed with `fork=false`. The two backup repositories below are support/backup candidates, not part of the provisional Core-9 list.

### Provisional Core-9 registry

| Slot | Repository | Verified state |
|---|---|---|
| 1 | `TRTT-VOYAGE/TRTT-VOYAGE-ALL-LIVE` | FOUND; non-fork; public; main |
| 2 | `TRTT-VOYAGE/DDR-DK-SOVEREIGN-AI-OS` | NOT FOUND; exact supplied name unresolved |
| 3 | `TRTT-VOYAGE/TRTT-VOYAGE-DIAMOND--KING--COMMAND-CENTER-CHAT-GPT6-` | FOUND; non-fork; public; main |
| 4 | `TRTT-VOYAGE/TRTT-VOYAGE-LERLING-JOURNEY-FROM-DIAMOND-KING-` | FOUND; non-fork; public; main |
| 5 | `TRTT-VOYAGE/DR-DK-SAAS-NEW` | FOUND; non-fork; public; main |
| 6 | `TRTT-VOYAGE/ABU-TAHER` | FOUND; non-fork; public; main |
| 7 | `TRTT-VOYAGE/DK-IDEAS-GODOWN` | FOUND; non-fork; private; main |
| 8 | `TRTT-VOYAGE/TRTT-VOYAGE-DIAMOND-KING--PRIVATE-VAULT` | FOUND; non-fork; **public**; main |
| 9 | `TRTT-VOYAGE/Private-Algorithm-Free-Utility-Hub` | FOUND; non-fork; public; main |

Important identity boundary: `TRTT-VOYAGE/DR-DK-SOVEREIGN-AI-OS` (repo ID 1475803227) exists and is non-fork, but it is NOT the same exact repository name as the supplied `DDR-DK-SOVEREIGN-AI-OS`. It is not substituted into Core-9 slot 2.

### Additional non-fork support repositories

- `TRTT-VOYAGE/TRTT-VOYAGE-ALL-BACK-UP` — private, non-fork, main.
- `TRTT-VOYAGE/TRTT-VOYAGE-GIT-ALL-BACK-UP-FIVE` — private, non-fork, main.
- `TRTT-VOYAGE/DR-DK-SOVEREIGN-AI-OS` — separate existing non-fork repository; not substituted for DDR-DK.

The Core-9 list is provisional until the exact DDR-DK URL is resolved. No repositories were renamed, deleted, made private/public, or otherwise changed.

## 2. Fork inventory evidence

- Historical T-31 inventory recorded 237 owner repositories: 226 fork-only and 11 non-fork repositories.
- This session independently re-fetched all 11 non-fork candidates and confirmed `fork=false` for each.
- Three fork samples were fetched individually and confirmed:
  - `TRTT-VOYAGE/opencv` → upstream `opencv/opencv`
  - `TRTT-VOYAGE/free-programming-books` → upstream `EbookFoundation/free-programming-books`
  - `TRTT-VOYAGE/project-based-learning` → upstream `practical-tutorials/project-based-learning`
- The complete 226 fork list and every upstream parent were NOT re-fetched individually in this pass. Treat 226 as the historical inventory count, not a fresh 226/226 verification.
- Existing fork contents, licenses, security, and commercial reuse rights were not audited.

## 3. Topic tagging automation delivered in this branch

New files:
- `scripts/tag_owned_forks.py`
- `tests/test_tag_owned_forks.py`
- `.github/workflows/tag-owned-forks.yml`

Behavior:
- Manual `workflow_dispatch` only; no schedule and no push trigger.
- Default is dry-run (`apply=false`).
- Selects repositories owned by `TRTT-VOYAGE` where GitHub reports `fork=true`; excludes archived and disabled repositories.
- Processes at most 200 repositories by default, in deterministic alphabetical order.
- Adds shared topics while preserving every existing topic:
  `trtt-voyage`, `dr-dk-sovereign-ai-os`, `diamond-king`, `trtt-ecosystem`, `upstream-fork`.
- Never changes source files, branches, releases, visibility, secrets, or upstream repositories.
- Apply mode requires explicit manual dispatch with `apply=true` and the repository secret `DRDK_REPO_ADMIN_TOKEN`. That token must have repository Administration: write permission only for the intended owned fork repositories. The workflow does not print or expose the token.
- The script fails closed if the token is absent, the limit is invalid, or no owned forks are returned.
- Topic updates use GitHub's replace-topics API with a union of existing and requested topics; no existing topic is removed.

## 4. Verification

- Core-9 discovery: 11 non-fork candidates individually fetched; 8 exact Core-9 slots found and one exact slot unresolved.
- Fork metadata: three sample forks and their upstream parents individually confirmed.
- Full fork inventory: NOT TESTED in this pass.
- Unit tests: added, execution pending CI.
- Workflow: committed to feature branch only; not dispatched.
- Topic writes: NOT PERFORMED.
- Secret availability: NOT TESTED; no secret values accessed.
- No production deployment, publication, branch protection, visibility, account settings, or permissions changed.

Marker: `core9-fork-ecosystem-inventory-20261205`
