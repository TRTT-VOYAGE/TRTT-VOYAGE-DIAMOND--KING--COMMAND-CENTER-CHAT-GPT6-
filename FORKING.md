# Forking and fleet automation

## What a fork gives you

A fork gives you a copy of this repository's Git history at the time you fork it. It does not grant access to TRTT Voyage accounts, private repositories, secrets, deployments, or other repositories.

## The DR-DK fleet vision

The target architecture is: **one governed control repository coordinating up to 1,000 registered repositories** through reusable workflows and a shared policy contract. This is a roadmap target, not a currently verified one-click capability.

Before any cross-repository action:
1. Register the target repository and its owner-approved purpose.
2. Verify upstream provenance, license compatibility and default branch.
3. Install or authorize a narrowly scoped GitHub App for that repository.
4. Run a read-only discovery and dry-run first.
5. Require a reviewed plan and explicit approval for writes.
6. Execute only the approved paths and operations.
7. Run repository-specific tests and record an auditable result.
8. Stop on permission errors, failed checks, unexpected files or scope drift.

## Safety rules

- No organization-wide or all-repository token by default.
- No automatic changes to unregistered repositories.
- No direct push to protected branches.
- No automatic publishing, deployment, DNS, billing or secret rotation.
- Keep upstream licenses, attribution and notices intact.
- Use rate limits, concurrency limits, retries and rollback plans.
- A successful trigger is not proof that the requested work completed.

## Current status

The 1,000-repository target is **PLANNED / NOT VERIFIED as an end-to-end live capability**. Forking this repository alone does not activate fleet automation.
