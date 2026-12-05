# T-29 — Nine Designated Repository Rules & Memory Audit

**Date:** 2026-12-05  
**Project:** DR-TRTT-OPS-001 / DR-DK SOVEREIGN AI OS 👑💎  
**Audit mode:** Read-only inspection of nine Owner-designated repositories; one central append-only audit record is proposed in this Command Center PR.  
**No product repository was modified. No visibility, settings, secret, branch, deployment, or publication change was made.**

## 1. Owner-designated repository mapping

The Owner's original names/URLs were resolved against current GitHub metadata. These are current names and IDs, not assumptions based on old aliases.

| # | Owner's original name / alias | Current GitHub repository | ID | Visibility | Local rule / memory findings |
|---:|---|---|---:|---|---|
| 1 | `TRTT-VOYAGE` | [TRTT-VOYAGE-ALL-LIVE](https://github.com/TRTT-VOYAGE/TRTT-VOYAGE-ALL-LIVE) | 1397728099 | Public | `AGENTS.md` and `.github/copilot-instructions.md` found. No `Diamond King/memory/trtt_memory_log.md` at that path. |
| 2 | `DR-DK-SOVEREIGN-AI-OS` | [DR-DK-SOVEREIGN-AI-OS](https://github.com/TRTT-VOYAGE/DR-DK-SOVEREIGN-AI-OS) | 1475803227 | Public | No root `AGENTS.md`; governing docs include Owner-Directed Worker Rules, Anti-Fabrication Policy, Owner-Only Trigger Mode and Governance Core Contracts. Append-only `Diamond King/memory/trtt_memory_log.md` found. |
| 3 | `TRTT-VOYAGE-DIAMOND--KING--COMMAND-CENTER-CHAT-GPT6-` | [Command Center](https://github.com/TRTT-VOYAGE/TRTT-VOYAGE-DIAMOND--KING--COMMAND-CENTER-CHAT-GPT6-) | 1471727658 | Public | `AGENTS.md`, Central Operating Policy, owner-merge policy, canonical append-only memory and `Diamond King/trttmagic.html` found. |
| 4 | `TRTT-VOYAGE-LERLING-JOURNEY-FROM-DIAMOND-KING-` | [Learning Journey](https://github.com/TRTT-VOYAGE/TRTT-VOYAGE-LERLING-JOURNEY-FROM-DIAMOND-KING-) | 1474749756 | Public | `PROJECT-RULES.md` and `JOURNAL-RULES.md` found. No central Diamond King memory-log path found. |
| 5 | `TRTT-VOYAGE-FREE-TOOLS` | [DR-DK-SAAS-NEW](https://github.com/TRTT-VOYAGE/DR-DK-SAAS-NEW) | 1475402329 | Public | The old name resolves to the current renamed repository. README and `TOOLS-CATALOG.md` found; no `AGENTS.md` or central memory-log path found. |
| 6 | `ABU-TAHER` | [ABU-TAHER](https://github.com/TRTT-VOYAGE/ABU-TAHER) | 529331693 | Public | README, CV, Project Directory and Repository Portfolio found. No `AGENTS.md` or central memory-log path found. The lowercase alias `abu-taher` resolves to the same repository ID; no transfer or rename was made. |
| 7 | `TRTT-VOYAGE-ASHES-FALL-KING` | [DK-IDEAS-GODOWN](https://github.com/TRTT-VOYAGE/DK-IDEAS-GODOWN) | 1474891277 | Private | The old name resolves to the current renamed private ideas warehouse. README contains privacy, provenance, licence and promotion boundaries. No `AGENTS.md` or central memory-log path found. |
| 8 | `TRTT-VOYAGE-DIAMOND-KING--PRIVATE-VAULT` | [Diamond King Private Vault](https://github.com/TRTT-VOYAGE/TRTT-VOYAGE-DIAMOND-KING--PRIVATE-VAULT) | 1471738231 | **Public** | README says private workspace; local `operations/PROTECTION-RULES.md`, `operations/DECISION-LOG.md`, `memory/PROJECT-STATE.md` and mobile PR rule found. Visibility mismatch is a high-priority Owner decision. |
| 9 | `Trttvoyage/TRTT-VOYAGE-DOAMOND-KING--CHAT-GPT6` | [TRTT-VOYAGE-ALL-BACK-UP](https://github.com/TRTT-VOYAGE/TRTT-VOYAGE-ALL-BACK-UP) | 1471725091 | Private | The old DOAMOND alias resolves to this current private repository. README is present; no `AGENTS.md` or central memory-log path found. Backup restore/parity is NOT TESTED. |

All nine current repositories returned the TRTT-VOYAGE owner and admin permission in the connected GitHub metadata. This confirms current account control, not that every file is original work or that every repository has passed provenance/security review.

## 2. Rules checked and operating precedence

### Canonical shared governance
- Command Center is the single hub for shared DR-DK/TRTT memory, decisions, cross-repository maps and PR evidence.
- Shared governance must not be copied as routine fan-out PRs into all nine repositories.
- Product-specific technical rules remain local to the relevant repository.
- Changes, if later requested, use a feature branch, exact-scope diff, tests/read-back and one appropriate PR.
- Never write directly to `main`; preserve history; never expose or store secret values.
- No production deploy, Blogger live publication, Telegram delivery, DNS/security/account/permission change, destructive action or visibility change without separate explicit approval.
- Do not claim a GitHub button wakes ChatGPT or that background autonomous execution exists unless the bridge is configured and end-to-end tested.

### Merge conflict — resolved for current work
Older records conflict: Command Center `AGENTS.md` and Central Operating Policy describe a conditional assistant merge after Owner review; the central owner-merge policy says only the Owner merges; OS-AI and Private Vault documents also contain older delegated-merge wording. The Owner's latest explicit standing instruction is stricter: **DIAMOND KING must never merge any PR or attempt an automatic merge.** This current instruction governs this audit and future work until the Owner explicitly changes it.

### Repository-specific boundaries
- **ALL-LIVE:** protect the server-side Answer Engine keys; keep root/public browser copies synchronized; do not broaden the exact CORS allowlist; no live AI provider calls in tests; no Vercel deploy or Blogger publish without explicit authorization.
- **Learning Journey:** publish curated English learning material, not raw private chat; distinguish verified results from proposals; preserve privacy, consent, attribution and licences.
- **DR-DK-SAAS-NEW:** tool catalogue descriptions are not certification of accuracy, security or production readiness; verify calculations and review source before confidential input.
- **ABU-TAHER:** profile/CV and portfolio claims must remain evidence-based; repository links do not prove product deployment or completion.
- **DK-IDEAS-GODOWN:** keep private; preserve source provenance, licence, copyright and attribution; a snapshot is not original TRTT authorship; promotion to a product requires deliberate Owner selection.
- **Private Vault:** protect immutable assets and historical records; no public copying of Vault contents; no visibility change without separate Owner approval.
- **ALL-BACK-UP:** repository existence or copied files do not prove a restorable backup; restore/read-back evidence is required.

## 3. Material discrepancies and stale records

1. **Private Vault visibility mismatch — HIGH PRIORITY / WAITING FOR OWNER.** Current GitHub metadata says repository ID `1471738231` is PUBLIC, while its README describes a private workspace and OS-AI provenance records describe the vault as private. No content/secret scan was performed; this finding does not prove that secrets are exposed. No visibility change was attempted.
2. **Old repository aliases.** The nine original names resolve to the current names in Section 1. In particular, FREE-TOOLS resolves to DR-DK-SAAS-NEW; ASHES-FALL-KING resolves to DK-IDEAS-GODOWN; DOAMOND-KING--CHAT-GPT6 resolves to ALL-BACK-UP; TRTT-VOYAGE resolves to ALL-LIVE. The `ABU-TAHER` and `abu-taher` aliases resolve to the same repository ID 529331693.
3. **Trigger counter discrepancy.** Canonical Command Center documents still describe a 220-trigger ledger. The Owner's T-25 instruction stated a revised target of 265. This audit records 265 as the latest Owner-stated target, but does not claim the canonical counter has been updated. Current prompt sequence T-1…T-29 and the historical ledger are separate numbering systems.
4. **T-26 PR #336 stale memory.** Current GitHub PR metadata reports PR #336 CLOSED / MERGED at `2026-12-05T06:50:36Z`, head `a1b07d032159c8a5de10bf5707b1ed4baec0b450`. The current main memory and HTML still say OPEN / UNMERGED. The actor is not attributed here. This PR adds an append-only correction.
5. **T-28 interrupted branch.** `feature/t28-os-ai-dashboard-task-feed-20261205` exists in OS-AI but compares IDENTICAL to main: 0 commits ahead, 0 behind, 0 changed files. No T-28 code change or PR was delivered. The branch was not deleted.
6. **HTML trace structure.** Current Command Center HTML has one `</body>` and one `</html>`, but the existing T-24 section appears after those closing tags. This audit does not rewrite or move historical content; the new T-29 trace is inserted before the existing `</body>` tag.
7. **Inventory scope.** This is a targeted audit of the nine Owner-designated repositories, not a complete audit of every repository, branch, workflow, issue, secret, deployment or GitHub asset in the account.

## 4. Read-back and audit limits

- Repository metadata and selected root governance/readme/memory files were fetched from current default branches.
- Expected `AGENTS.md`, `Diamond King/memory/trtt_memory_log.md`, and product-specific rule paths were checked where listed above.
- No secrets were read; no private Vault contents were copied into this public report.
- Full recursive content/history scan, all branches/tags, issue/PR history for all nine, licence/security scan, configured secret metadata, GitHub rulesets, deployment state, and backup restore tests are NOT TESTED / NOT VERIFIED.
- No product repository was changed; no repository was renamed, transferred, deleted, archived, or had its visibility/settings changed.

**Marker:** `t29-nine-repository-rules-memory-audit-20261205`
