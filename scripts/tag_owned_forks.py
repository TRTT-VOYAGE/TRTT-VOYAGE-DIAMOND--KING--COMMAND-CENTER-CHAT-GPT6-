#!/usr/bin/env python3
"""Safely add shared DR-DK topics to repositories owned by TRTT-VOYAGE that are forks.

Dry-run is the default. Writes require APPLY_TOPICS=true and a dedicated token
with repository Administration: write permission for the selected repositories.
"""
from __future__ import annotations

import json
import os
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any

API = "https://api.github.com"
DEFAULT_TOPICS = (
    "trtt-voyage",
    "dr-dk-sovereign-ai-os",
    "diamond-king",
    "trtt-ecosystem",
    "upstream-fork",
)


class GitHubAPIError(RuntimeError):
    def __init__(self, status: int, path: str):
        super().__init__(f"GitHub API request failed with HTTP {status}: {path}")
        self.status = status
        self.path = path


def api_json(token: str, path: str, method: str = "GET",
             payload: dict[str, Any] | None = None) -> Any:
    url = path if path.startswith("https://") else API + path
    data = json.dumps(payload).encode("utf-8") if payload is not None else None
    request = urllib.request.Request(
        url,
        data=data,
        method=method,
        headers={
            "Accept": "application/vnd.github+json",
            "Authorization": f"Bearer {token}",
            "X-GitHub-Api-Version": "2022-11-28",
            "User-Agent": "DR-DK-Fork-Topic-Tagger",
            "Content-Type": "application/json",
        },
    )
    for attempt in range(3):
        try:
            with urllib.request.urlopen(request, timeout=30) as response:
                raw = response.read().decode("utf-8")
                return json.loads(raw) if raw else {}
        except urllib.error.HTTPError as exc:
            if exc.code in (429, 500, 502, 503, 504) and attempt < 2:
                retry_after = exc.headers.get("Retry-After")
                time.sleep(int(retry_after) if retry_after and retry_after.isdigit()
                           else 2 ** attempt)
                continue
            raise GitHubAPIError(exc.code, path) from None
        except urllib.error.URLError as exc:
            if attempt < 2:
                time.sleep(2 ** attempt)
                continue
            raise RuntimeError("GitHub API network request failed") from None
    raise RuntimeError("GitHub API retry limit reached")


def owner_repository_endpoint(token: str, owner: str) -> str:
    try:
        profile = api_json(token, f"/users/{owner}")
        owner_type = profile.get("type", "User")
    except GitHubAPIError as exc:
        if exc.status != 404:
            raise
        owner_type = "Organization"
    if owner_type == "Organization":
        return f"/orgs/{owner}/repos?type=all&per_page=100&page="
    return f"/users/{owner}/repos?type=owner&per_page=100&page="


def list_owned_repositories(token: str, owner: str) -> list[dict[str, Any]]:
    endpoint = owner_repository_endpoint(token, owner)
    repositories: list[dict[str, Any]] = []
    page = 1
    while True:
        batch = api_json(token, endpoint + str(page))
        if not isinstance(batch, list) or not batch:
            break
        repositories.extend(batch)
        if len(batch) < 100:
            break
        page += 1
    return repositories


def select_owned_forks(repositories: list[dict[str, Any]], owner: str,
                       limit: int) -> list[dict[str, Any]]:
    selected = [
        repo for repo in repositories
        if repo.get("fork") is True
        and (repo.get("owner") or {}).get("login", "").casefold() == owner.casefold()
        and repo.get("archived") is not True
        and repo.get("disabled") is not True
        and isinstance(repo.get("name"), str)
    ]
    selected.sort(key=lambda repo: repo["name"].casefold())
    return selected[:limit]


def merge_topics(existing: list[str], additions: tuple[str, ...] = DEFAULT_TOPICS) -> list[str]:
    return sorted({topic.casefold() for topic in existing}.union(additions))


def validate_topics(topics: tuple[str, ...]) -> None:
    for topic in topics:
        if not topic or len(topic) > 35 or not all(
            char.islower() or char.isdigit() or char == "-" for char in topic
        ):
            raise ValueError(f"Invalid GitHub topic format: {topic!r}")


def run() -> int:
    owner = os.environ.get("REPOSITORY_OWNER", "TRTT-VOYAGE")
    limit_raw = os.environ.get("MAX_REPOSITORIES", "200")
    apply = os.environ.get("APPLY_TOPICS", "false").strip().lower() == "true"
    token = os.environ.get("DRDK_REPO_ADMIN_TOKEN", "")
    try:
        limit = int(limit_raw)
    except ValueError:
        print("BLOCKED: MAX_REPOSITORIES must be an integer.")
        return 2
    if not 1 <= limit <= 500:
        print("BLOCKED: MAX_REPOSITORIES must be between 1 and 500.")
        return 2
    validate_topics(DEFAULT_TOPICS)
    if not token:
        print("BLOCKED: configure DRDK_REPO_ADMIN_TOKEN; no repository changes were made.")
        return 2

    repositories = list_owned_repositories(token, owner)
    selected = select_owned_forks(repositories, owner, limit)
    if not selected:
        print("BLOCKED: no owned fork repositories were returned to this token.")
        return 2

    mode = "APPLY" if apply else "DRY RUN"
    results: list[dict[str, str]] = []
    for repo in selected:
        name = repo["name"]
        full_name = repo.get("full_name", f"{owner}/{name}")
        path = f"/repos/{owner}/{name}/topics"
        current = api_json(token, path).get("names", [])
        desired = merge_topics(current)
        status = "UNCHANGED" if desired == sorted(current) else "WOULD ADD"
        if apply and desired != sorted(current):
            api_json(token, path, method="PUT", payload={"names": desired})
            status = "UPDATED"
        results.append({"repository": full_name, "status": status})

    updated = sum(item["status"] == "UPDATED" for item in results)
    would_add = sum(item["status"] == "WOULD ADD" for item in results)
    unchanged = sum(item["status"] == "UNCHANGED" for item in results)
    summary = [
        "# DR-DK owned-fork topic tagging",
        "",
        f"- Owner: `{owner}`",
        f"- Mode: **{mode}**",
        f"- Repositories selected: **{len(selected)}** (limit {limit})",
        f"- Topics: {', '.join(DEFAULT_TOPICS)}",
        f"- Updated: **{updated}**",
        f"- Would add topics: **{would_add}**",
        f"- Already tagged: **{unchanged}**",
        "",
        "## Per-repository result",
        "",
    ]
    summary.extend(f"- {item['status']}: `{item['repository']}`" for item in results)
    rendered = "\n".join(summary) + "\n"
    print(rendered)
    summary_path = os.environ.get("GITHUB_STEP_SUMMARY")
    if summary_path:
        with Path(summary_path).open("a", encoding="utf-8") as handle:
            handle.write(rendered)
    return 0


if __name__ == "__main__":
    sys.exit(run())
