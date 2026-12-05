# Architecture and repository boundaries

## Purpose

The human-facing command desk for navigating the DR-DK ecosystem, reviewing triggers, project references and execution evidence. It is not the parent governance registry and does not itself prove every trigger has a live backend.

## Position in the DR-DK ecosystem

Founder intent is recorded in the authorized work request. The OS-AI control plane validates repository identity and governance, then routes a scoped task to this repository. Work is proposed on a feature branch, reviewed through a pull request, checked with relevant tests and read back from GitHub before integration.

## This repository owns

- Operator command desk, trigger interface, navigation and evidence views.
- Its own source files, documentation, tests, issues, pull requests and release evidence.
- Repository-specific operating instructions and verified status records.

## This repository does not own

- The central registry and cross-repository governance policy (OS-AI).
- The operator-facing command interface (Command Center).
- Another repository's source of truth, credentials, history or release decision.

## Change flow

~~~text
Owner request → identity check → scoped feature branch → implementation
→ tests and diff review → pull request → authorized integration → evidence log
~~~

Cross-repository changes require an explicit manifest naming every repository and its individual files, branch, checks and PR. No implicit fan-out is allowed.
