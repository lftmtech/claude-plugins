#!/usr/bin/env python3
"""Coleta o contexto de uma revisão local, antes de o PR existir.

Compara a working tree (commits da branch + staged + unstaged + untracked) com o
merge-base entre HEAD e a branch base. É exatamente o que o PR vai conter se o dev
commitar tudo e abrir agora. Não altera nada no repositório além de um `git fetch`
da base.

Uso:
    python3 local_context.py [--base develop] [--jira-prefixes PLAT,SPRJ] [--no-fetch]
"""
from __future__ import annotations

import argparse
import fnmatch
import json
import os
import re
import subprocess
import sys
from pathlib import PurePosixPath

DEFAULT_EXCLUDES = [
    "**/Migrations/**",
    "**/*.Designer.cs",
    "**/packages.lock.json",
    "**/package-lock.json",
    "**/poetry.lock",
    "**/uv.lock",
]
HUNK = re.compile(r"^@@ -\d+(?:,\d+)? \+(\d+)(?:,(\d+))? @@")
CONFIG_PATH = ".claude/code-review.md"


def git(*args: str, check: bool = True) -> str:
    result = subprocess.run(["git", *args], capture_output=True, text=True, encoding="utf-8", errors="replace")
    if check and result.returncode != 0:
        sys.exit(f"git {' '.join(args)} falhou: {result.stderr.strip()}")
    return result.stdout if result.returncode == 0 else ""


def lines(text: str) -> list[str]:
    return [line for line in text.splitlines() if line.strip()]


def excluded(path: str, patterns: list[str]) -> bool:
    return any(fnmatch.fnmatch(path, p) or fnmatch.fnmatch(path, p.removeprefix("**/")) for p in patterns)


def resolve_base(base: str, fetch: bool, warnings: list[str]) -> str:
    if fetch and git("remote", check=False).strip():
        if subprocess.run(["git", "fetch", "origin", base, "--quiet"], capture_output=True).returncode != 0:
            warnings.append(f"git fetch origin {base} falhou; usando a referência local, que pode estar desatualizada.")
    for ref in (f"origin/{base}", base):
        if subprocess.run(["git", "rev-parse", "--verify", "--quiet", ref], capture_output=True).returncode == 0:
            return ref
    sys.exit(f"Branch base '{base}' não encontrada (nem origin/{base}). Informe --base.")


def added_ranges(diff_u0: str) -> dict[str, list[list[int]]]:
    """Faixas [início, fim] de linhas adicionadas/alteradas no arquivo novo, por caminho."""
    ranges: dict[str, list[list[int]]] = {}
    current = None
    for raw in diff_u0.splitlines():
        if raw.startswith("+++ "):
            target = raw[4:]
            current = None if target == "/dev/null" else target.removeprefix("b/")
            if current:
                ranges.setdefault(current, [])
            continue
        m = HUNK.match(raw)
        if m and current:
            start, count = int(m.group(1)), int(m.group(2) or "1")
            if count > 0:
                ranges[current].append([start, start + count - 1])
    return ranges


def changed_files(merge_base: str, excludes: list[str]) -> list[dict]:
    numstat = {}
    for row in lines(git("diff", "--numstat", "-M", merge_base)):
        added, deleted, path = row.split("\t", 2)
        path = path.split(" => ")[-1].replace("{", "").replace("}", "")
        numstat[path] = (added, deleted)

    ranges = added_ranges(git("diff", "-U0", "-M", "--no-color", merge_base))
    files = []
    for row in lines(git("diff", "--name-status", "-M", merge_base)):
        parts = row.split("\t")
        status, path = parts[0][0], parts[-1]
        added, deleted = numstat.get(path, ("0", "0"))
        files.append({
            "path": path,
            "status": {"A": "added", "M": "modified", "D": "deleted", "R": "renamed"}.get(status, status),
            "renamed_from": parts[1] if status == "R" else None,
            "added": int(added) if added.isdigit() else None,  # None = binário
            "deleted": int(deleted) if deleted.isdigit() else None,
            "changed_lines": ranges.get(path, []),
            "excluded": excluded(path, excludes),
        })

    for path in lines(git("ls-files", "--others", "--exclude-standard")):
        try:
            with open(path, encoding="utf-8") as fh:
                count = sum(1 for _ in fh)
        except (UnicodeDecodeError, OSError):
            count = None
        files.append({
            "path": path, "status": "untracked", "renamed_from": None,
            "added": count, "deleted": 0,
            "changed_lines": [[1, count]] if count else [],
            "excluded": excluded(path, excludes),
        })
    return sorted(files, key=lambda f: f["path"])


def applicable_claude_md(base_ref: str, paths: list[str]) -> list[str]:
    docs = [p for p in lines(git("ls-tree", "-r", "--name-only", base_ref)) if PurePosixPath(p).name == "CLAUDE.md"]
    result = []
    for doc in docs:
        folder = PurePosixPath(doc).parent
        if str(folder) == "." or any(PurePosixPath(p).is_relative_to(folder) for p in paths):
            result.append(doc)
    return sorted(result, key=lambda d: (d.count("/"), d))


def detect_stack(base_ref: str) -> list[str]:
    names = {PurePosixPath(p).name for p in lines(git("ls-tree", "-r", "--name-only", base_ref))}
    stack = []
    if "Directory.Packages.props" in names or any(n.endswith((".sln", ".slnx", ".csproj")) for n in names):
        stack.append("dotnet")
    if names & {"pyproject.toml", "setup.cfg"} or any(n.startswith("requirements") and n.endswith(".txt") for n in names):
        stack.append("python")
    return stack


def suggested_checks(stack: list[str], files: list[dict]) -> list[dict]:
    checks = []
    if "dotnet" in stack:
        solutions = lines(git("ls-files", "*.slnx", "*.sln"))
        if solutions:
            sln = sorted(solutions, key=lambda s: (s.count("/"), not s.endswith(".slnx"), s))[0]
            checks.append({"name": "build", "command": f"dotnet build {sln} -c Release -warnaserror"})
            checks.append({"name": "format", "command": f"dotnet format {sln} --verify-no-changes"})
        for proj in lines(git("ls-files", "*.csproj")):
            if re.search(r"Architecture[\w.]*Tests", PurePosixPath(proj).name):
                checks.append({"name": "architecture-tests", "command": f"dotnet test {proj} -c Release --no-build"})
    if "python" in stack:
        py = [f["path"] for f in files if f["path"].endswith(".py") and f["status"] != "deleted" and not f["excluded"]]
        pyproject = git("show", "HEAD:pyproject.toml", check=False)
        if py and "ruff" in pyproject:
            checks.append({"name": "ruff", "command": "ruff check " + " ".join(py)})
    return checks


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--base", default="develop")
    parser.add_argument("--jira-prefixes", default="PLAT,SPRJ")
    parser.add_argument("--no-fetch", action="store_true")
    args = parser.parse_args()

    repo_root = git("rev-parse", "--show-toplevel").strip()
    os.chdir(repo_root)

    warnings: list[str] = []
    base_ref = resolve_base(args.base, not args.no_fetch, warnings)
    branch = git("rev-parse", "--abbrev-ref", "HEAD").strip()
    merge_base = git("merge-base", "HEAD", base_ref).strip()
    if branch in (args.base, f"origin/{args.base}"):
        warnings.append(f"Você está na própria base ({branch}); só mudanças não commitadas entram na revisão.")

    config = git("show", f"{base_ref}:{CONFIG_PATH}", check=False) or None
    files = changed_files(merge_base, DEFAULT_EXCLUDES)
    if not files:
        warnings.append("Nenhuma mudança em relação à base.")

    commits = git("log", "--format=%h %s%n%b", f"{merge_base}..HEAD")
    prefixes = "|".join(re.escape(p.strip()) for p in args.jira_prefixes.split(",") if p.strip())
    jira = sorted(set(re.findall(rf"\b(?:{prefixes})-\d+\b", f"{branch}\n{commits}"))) if prefixes else []

    stack = detect_stack(base_ref)
    reviewed = [f for f in files if not f["excluded"]]
    result = {
        "repo_root": repo_root,
        "remote": git("remote", "get-url", "origin", check=False).strip() or None,
        "branch": branch,
        "base": args.base,
        "base_ref": base_ref,
        "merge_base": merge_base,
        "commits_ahead": int(git("rev-list", "--count", f"{merge_base}..HEAD").strip() or 0),
        "has_uncommitted": bool(git("status", "--porcelain").strip()),
        "totals": {
            "files": len(reviewed),
            "added": sum(f["added"] or 0 for f in reviewed),
            "deleted": sum(f["deleted"] or 0 for f in reviewed),
        },
        "files": files,
        "jira_keys": jira,
        "stack": stack,
        "claude_md": applicable_claude_md(base_ref, [f["path"] for f in files]),
        "config_in_base": config,
        "suggested_checks": suggested_checks(stack, files),
        "warnings": warnings,
    }
    json.dump(result, sys.stdout, ensure_ascii=False, indent=2)
    print()


if __name__ == "__main__":
    main()
