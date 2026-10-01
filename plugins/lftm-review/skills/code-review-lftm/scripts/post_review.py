#!/usr/bin/env python3
"""Publica uma review do GitHub com comentários inline, validando âncoras contra o diff.

A API de reviews rejeita a review inteira (422) se um único comentário apontar para
linha fora do diff. Este script valida cada âncora antes, move as inválidas para o
corpo como "arquivo:linha — achado", e, se ainda assim a API recusar, cai para um
issue comment único com todos os achados.

Uso:
    python post_review.py review.json [--dry-run]

review.json:
    {"repo": "owner/repo", "pr": 42, "commit_id": "<sha>", "event": "COMMENT|APPROVE|REQUEST_CHANGES",
     "body": "<!-- lftm-auto-review sha=<sha> --> ...",
     "comments": [{"path": "...", "line": 10, "side": "RIGHT", "start_line": 8, "body": "..."}]}
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys

HUNK = re.compile(r"^@@ -(\d+)(?:,\d+)? \+(\d+)(?:,\d+)? @@")
EVENTS = {"COMMENT", "APPROVE", "REQUEST_CHANGES"}
INLINE_TITLE = re.compile(r"^\*\*\[(Alta|Média|Baixa)\] .+\*\*\s*$")


def check_format(p: dict) -> None:
    """Recusa formato fora do contrato de formato-saida.md, antes de publicar."""
    errors = []
    for c in p.get("comments", []):
        first = c["body"].strip().splitlines()[0] if c["body"].strip() else ""
        if not INLINE_TITLE.match(first) or len(c["body"].strip().splitlines()) < 2:
            errors.append(f"{c['path']}:{c['line']} — comentário deve abrir com **[Alta|Média|Baixa] Título** e ter texto.")
    if p.get("mode") == "pontual":
        extra = [l for l in p["body"].strip().splitlines()[1:] if l.strip()]
        if len(extra) > 1:
            errors.append("modo pontual: corpo deve ter só a marca e uma linha (sem overview, 'Abertos' ou esforço).")
    if errors:
        sys.exit("Formato recusado:\n- " + "\n- ".join(errors))


def gh(*args: str, stdin: str | None = None) -> subprocess.CompletedProcess:
    return subprocess.run(["gh", *args], capture_output=True, text=True, input=stdin)


def gh_ok(*args: str, stdin: str | None = None) -> str:
    result = gh(*args, stdin=stdin)
    if result.returncode != 0:
        sys.exit(f"gh {' '.join(args[:3])} falhou: {result.stderr.strip()}")
    return result.stdout


def commentable_lines(patch: str | None) -> tuple[set[int], set[int]]:
    """Linhas ancoráveis por lado: RIGHT = arquivo novo, LEFT = arquivo antigo."""
    right: set[int] = set()
    left: set[int] = set()
    if not patch:
        return right, left
    old = new = 0
    for raw in patch.splitlines():
        m = HUNK.match(raw)
        if m:
            old, new = int(m.group(1)), int(m.group(2))
            continue
        if raw.startswith("\\"):  # "\ No newline at end of file"
            continue
        if raw.startswith("+"):
            right.add(new)
            new += 1
        elif raw.startswith("-"):
            left.add(old)
            old += 1
        else:  # contexto vale nos dois lados
            right.add(new)
            left.add(old)
            new += 1
            old += 1
    return right, left


def load_diff_index(repo: str, pr: int) -> dict[str, tuple[set[int], set[int]]]:
    out = gh_ok("api", "--paginate", f"repos/{repo}/pulls/{pr}/files", "--jq", ".[] | {filename, patch}")
    index = {}
    for line in out.splitlines():
        if line.strip():
            f = json.loads(line)
            index[f["filename"]] = commentable_lines(f.get("patch"))
    return index


def split_comments(comments: list[dict], index: dict) -> tuple[list[dict], list[dict]]:
    anchored, orphan = [], []
    for c in comments:
        side = c.get("side", "RIGHT").upper()
        lines = index.get(c["path"])
        if not lines:
            orphan.append(c)
            continue
        valid = lines[0] if side == "RIGHT" else lines[1]
        if c["line"] not in valid:
            orphan.append(c)
            continue
        item = {"path": c["path"], "line": c["line"], "side": side, "body": c["body"]}
        start = c.get("start_line")
        # Intervalo só se o início também estiver no diff, no mesmo lado e antes do fim.
        if start and start < c["line"] and all(n in valid for n in range(start, c["line"] + 1)):
            item["start_line"] = start
            item["start_side"] = side
        anchored.append(item)
    return anchored, orphan


def as_list(comments: list[dict]) -> str:
    return "\n".join(f"- `{c['path']}:{c['line']}` — {c['body'].strip()}" for c in comments)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("payload")
    parser.add_argument("--dry-run", action="store_true", help="Valida e imprime o payload sem publicar.")
    args = parser.parse_args()

    with open(args.payload, encoding="utf-8") as fh:
        p = json.load(fh)

    repo, pr, event = p["repo"], int(p["pr"]), p["event"].upper()
    if event not in EVENTS:
        sys.exit(f"event inválido: {event}")
    if "lftm-auto-review" not in p["body"]:
        sys.exit("body sem a marca <!-- lftm-auto-review sha=... --> — a próxima execução não reconheceria esta review.")

    check_format(p)
    warnings = []
    pr_info = json.loads(gh_ok("pr", "view", str(pr), "-R", repo, "--json", "author,isDraft"))
    login = gh_ok("api", "user", "--jq", ".login").strip()
    if event == "APPROVE" and (pr_info["isDraft"] or (pr_info.get("author") or {}).get("login") == login):
        event = "COMMENT"
        warnings.append("APPROVE rebaixado para COMMENT: PR em draft ou de autoria do revisor atual.")

    anchored, orphan = split_comments(p.get("comments", []), load_diff_index(repo, pr))
    body = p["body"].rstrip()
    if orphan:
        body += "\n\n**Achados fora das linhas do diff**\n" + as_list(orphan)

    review = {"commit_id": p["commit_id"], "event": event, "body": body, "comments": anchored}

    if args.dry_run:
        json.dump({"review": review, "warnings": warnings, "orphans": len(orphan)}, sys.stdout,
                  ensure_ascii=False, indent=2)
        print()
        return

    result = gh("api", "--method", "POST", f"repos/{repo}/pulls/{pr}/reviews", "--input", "-",
                stdin=json.dumps(review))

    if result.returncode == 0:
        data = json.loads(result.stdout)
        out = {"mode": "review", "review_url": data.get("html_url"), "review_id": data.get("id"),
               "event": event, "inline_count": len(anchored), "moved_to_body": len(orphan)}
    else:
        # Fallback: comentário único no PR com todos os achados em lista.
        warnings.append(f"Review inline recusada pela API: {result.stderr.strip()[:300]}")
        all_items = anchored + orphan
        fallback_body = p["body"].rstrip()
        if all_items:
            fallback_body += "\n\n**Achados**\n" + as_list(all_items)
        data = json.loads(gh_ok("api", "--method", "POST", f"repos/{repo}/issues/{pr}/comments",
                                "--input", "-", stdin=json.dumps({"body": fallback_body})))
        out = {"mode": "issue_comment", "review_url": data.get("html_url"), "event": "COMMENT",
               "inline_count": 0, "moved_to_body": len(all_items)}

    out["warnings"] = warnings
    json.dump(out, sys.stdout, ensure_ascii=False, indent=2)
    print()


if __name__ == "__main__":
    main()
