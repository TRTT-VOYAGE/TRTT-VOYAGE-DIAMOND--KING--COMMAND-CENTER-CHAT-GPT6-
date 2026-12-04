# Four-Repository Consolidation Decision & Safe Migration Plan

**Decision date:** 2026-12-04  
**Owner decision:** Adopt a target portfolio of three active repositories plus one archive repository.  
**Status:** Approved architecture; migration not yet executed.

## Target portfolio

| Slot | Canonical repository | Intended responsibility | State |
|---|---|---|---|
| 1 — OS-AI | `TRTT-VOYAGE/TRTT-VOYAGE-DIAMOND--KING--COMMAND-CENTER-CHAT-GPT6-` | Canonical owner-control plane: governance, append-only memory, trigger policy, repository registry, agent coordination, audit and approval gates | Existing repository; transition plan only |
| 2 — Ideas Warehouse | `TRTT-VOYAGE/DK-IDEAS-GODOWN` | Private ideas, research, provenance, reference snapshots and recovery material | Existing private repository; preserve |
| 3 — SaaS & Products | `TRTT-VOYAGE/DR-DK-SAAS-NEW` | Active user-facing SaaS, Free Tools and product modules, integrated selectively under a documented product structure | Existing repository; consolidation target |
| 4 — Archive | New repository; exact name to be confirmed from inventory | Retained legacy source snapshots, documentation, migration manifests and recovery references | Not created; inventory first |

## Verified starting facts

- Command Center repository ID: `1471727658`; public; default branch `main`; repository size reported as 3,722 KB.
- Previous OS-AI repository ID: `1475803227`; public; default branch `main`; repository size reported as 4,655 KB.
- Ideas Godown repository ID: `1474891277`; private; default branch `main`; repository size reported as 6,354 KB.
- SaaS repository ID: `1475402329`; public; default branch `main`; repository size reported as 139 KB.
- These metadata values are a point-in-time GitHub read-back, not a complete content, history, security or runtime audit.

## Migration principles

1. Preserve the Command Center as the canonical OS-AI and owner-control authority.
2. Keep the Ideas Godown private. Do not copy its private contents into public repositories.
3. Keep the SaaS repository as the active product source until each module has been reviewed and its destination approved.
4. Treat the previous `DR-DK-SOVEREIGN-AI-OS` as a migration source until a complete inventory, dependency map, history-preservation plan and owner-reviewed migration PR exist.
5. The archive is a preservation destination, not a dumping ground. Classify each candidate repository before copying anything.
6. Preserve attribution, license files, source provenance, Git history where feasible, releases, issues and workflow evidence. If only a content snapshot can be copied, label it clearly as a snapshot and record the source commit.
7. No repository is deleted, archived, renamed, made private/public, overwritten or merged as part of this planning PR.
8. No secrets, environment variables, credentials, private records or sensitive operational data are copied into public repositories.
9. All code/documentation changes use feature branches and PRs. No direct default-branch pushes and no merge without the Owner's explicit approval.
10. No production deployment, domain/DNS change, Blogger publication, billing action or third-party integration activation is included.

## Required phases

### Phase 1 — Inventory (read-only)
- Enumerate all repositories visible under the TRTT-VOYAGE owner account, including forks, private repositories, archived repositories and non-default branches where accessible.
- Record canonical URL, repository ID, visibility, fork/source relationship, default branch, size, last activity, open PRs/issues/releases, Actions workflows, license and key top-level paths.
- Identify duplicate, empty, abandoned, active, protected and externally dependent repositories.
- Do not infer that a repository is safe to archive from low size or inactivity alone.

### Phase 2 — Classification and mapping
Assign each repository one primary disposition: keep as one of the three active repositories; preserve in the archive; retain as an explicitly approved independent product; or unresolved/owner decision required. Map every source path to a destination and identify conflicts, secrets, licenses and external dependencies.

### Phase 3 — Archive preparation
Create the archive repository only after its exact name, visibility and inclusion list are confirmed from the inventory. Prepare a manifest and preservation PR. Verify copied files and source commit references before considering the archive complete.

### Phase 4 — Product and OS-AI consolidation
Prepare separate, scoped PRs for SaaS module integration and OS-AI governance/agent integration. Avoid mixing large migrations into one PR. Preserve the existing source repositories until the owner reviews the destination read-back and approves retirement.

### Phase 5 — Retirement proposals
For each source repository, produce an evidence-backed recommendation: keep, archive, or leave unchanged. Actual archival or deletion requires a separate explicit Owner approval naming the exact repository.

## Acceptance criteria

- Exactly three active canonical repositories and one archive are documented.
- Every in-scope source repository has a recorded disposition and provenance.
- No source repository has been changed or retired without explicit authorization.
- All migration PRs are reviewable, scoped, and verified by destination read-back.
- The Owner retains final control over merges and irreversible repository settings.

## Current status

**PASS:** Owner approved the four-repository target architecture.  
**PASS:** Metadata read-back completed for the four named existing repositories.  
**NOT TESTED:** Full repository inventory, history completeness, security scan, workflow/dependency audit and runtime validation.  
**NOT STARTED:** Archive repository creation, code migration, SaaS integration and old OS-AI retirement.  
**WAITING FOR OWNER:** Any merge, archive, delete, visibility change, rename or other irreversible action.
