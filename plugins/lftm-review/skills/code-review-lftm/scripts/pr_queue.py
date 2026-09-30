#!/usr/bin/env python3
"""Lista PRs abertos contra a branch base e marca quais precisam de review.

Estado entre execuções vive no próprio PR: a marca `<!-- lftm-auto-review sha=... -->`
no corpo de uma review (ou de um issue comment, no fallback). Um PR precisa de review
quando nunca foi revisado ou quando o head mudou desde a última revisão marcada.

Uso:
    python pr_queue.py [--repo owner/repo | --repo ./caminho] [--base develop] [--pr 42]
"""
from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys
from datetime import datetime

MARKER = re.compile(r"<!--\s*lftm-auto-review(?:\s+sha=([0-9a-fA-F]+))?\s*-->")


def gh(*args: str, cwd: str | None = None) -> str:
    result = subprocess.run(["gh", *args], capture_output=True, text=True, cwd=cwd)
    if result.returncode != 0:
        sys.exit(f"gh {' '.join(args)} falhou: {result.stderr.strip()}")
    return result.stdout


def gh_lines(path: str, jq: str) -> list[dict]:
    # --paginate concatena páginas; com --jq '.[]' cada objeto sai numa linha.
    out = gh("api", "--paginate", path, "--jq", jq)
    return [json.loads(line) for line in out.splitlines() if line.strip()]


def resolve_repo(value: str | None) -> str:
    if value and not os.path.isdir(value):
        match = re.search(r"github\.com[/:]([^/]+/[^/.]+)", value)
        return match.group(1) if match else value.strip("/")
    cwd = value if value else None
    return gh("repo", "view", "--json", "nameWithOwner", "-q", ".nameWithOwner", cwd=cwd).strip()


def parse_ts(value: str) -> datetime:
    return datetime.fromisoformat(value.replace("Z", "+00:00"))


def last_marked_review(repo: str, number: int) -> dict | None:
    """Última revisão marcada: review (tem commit_id) ou issue comment (fallback)."""
    candidates = []

    reviews = gh_lines(
        f"repos/{repo}/pulls/{number}/reviews",
        ".[] | {id, body, commit_id, submitted_at}",
    )
    for r in reviews:
        m = MARKER.search(r.get("body") or "")
        if m and r.get("submitted_at"):
            candidates.append({
                "kind": "review",
                "id": r["id"],
                "sha": m.group(1) or r.get("commit_id"),
                "at": r["submitted_at"],
            })

    comments = gh_lines(
        f"repos/{repo}/issues/{number}/comments",
        ".[] | {id, body, created_at}",
    )
    for c in comments:
        m = MARKER.search(c.get("body") or "")
        if m:
            candidates.append({"kind": "comment", "id": c["id"], "sha": m.group(1), "at": c["created_at"]})

    if not candidates:
        return None
    return max(candidates, key=lambda c: parse_ts(c["at"]))


def head_commit_date(repo: str, sha: str) -> str:
    return gh("api", f"repos/{repo}/commits/{sha}", "--jq", ".commit.committer.date").strip()


def evaluate(repo: str, pr: dict) -> dict:
    head = pr["headRefOid"]
    last = last_marked_review(repo, pr["number"])

    if last is None:
        needs, reason = True, "nunca revisado"
    elif last["sha"]:
        same = head.startswith(last["sha"]) or last["sha"].startswith(head)
        needs, reason = (False, "já revisado, sem commits novos") if same else (True, "commits novos desde a última review")
    else:
        # Marca antiga sem sha: compara data do comentário com a do commit head.
        newer = parse_ts(head_commit_date(repo, head)) > parse_ts(last["at"])
        needs, reason = (True, "commits novos desde a última review") if newer else (False, "já revisado, sem commits novos")

    return {
        "number": pr["number"],
        "title": pr["title"],
        "url": pr["url"],
        "base": pr["baseRefName"],
        "head_ref": pr["headRefName"],
        "head_sha": head,
        "author": (pr.get("author") or {}).get("login"),
        "is_draft": pr["isDraft"],
        "needs_review": needs,
        "reason": reason,
        "last_review_sha": last["sha"] if last else None,
        "last_review_id": last["id"] if last and last["kind"] == "review" else None,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--repo", help="owner/repo, URL do GitHub ou caminho local. Default: pasta atual.")
    parser.add_argument("--base", default="develop")
    parser.add_argument("--pr", type=int, help="Avalia só este PR, independentemente da base.")
    args = parser.parse_args()

    repo = resolve_repo(args.repo)
    login = gh("api", "user", "--jq", ".login").strip()
    fields = "number,title,url,baseRefName,headRefName,headRefOid,author,isDraft"

    if args.pr:
        prs = [json.loads(gh("pr", "view", str(args.pr), "-R", repo, "--json", fields))]
    else:
        prs = json.loads(gh("pr", "list", "-R", repo, "--base", args.base, "--state", "open",
                            "--limit", "100", "--json", fields))

    result = {
        "repo": repo,
        "base": args.base,
        "login": login,
        "prs": [evaluate(repo, pr) for pr in sorted(prs, key=lambda p: p["number"])],
    }
    json.dump(result, sys.stdout, ensure_ascii=False, indent=2)
    print()


if __name__ == "__main__":
    main()
