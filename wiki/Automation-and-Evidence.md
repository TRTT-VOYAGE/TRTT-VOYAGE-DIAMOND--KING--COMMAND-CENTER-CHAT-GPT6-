# Automation and Evidence

## Safe delivery loop
1. Intake one scoped task with acceptance criteria.
2. Select only repositories that need the change.
3. Create a feature branch.
4. Implement a minimal, reviewable change.
5. Run relevant tests and workflow checks.
6. Read back the branch files and inspect the complete diff.
7. Open a PR with scope, evidence, limitations and rollback notes.
8. Merge only when required checks and repository protections allow it.
9. Verify the main-branch result and append the evidence record.

A workflow definition is not proof of an active integration. A successful CI job validates only the checks it actually runs.
