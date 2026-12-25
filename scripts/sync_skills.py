#!/usr/bin/env python3
"""
Sync all 24 GitHub skills from skills.json into ./skills/<skill-name>/
for Google Antigravity (.agents/skills or ~/.gemini/config/skills).
"""

import json
import os
import shutil
import subprocess
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MANIFEST = ROOT / "skills.json"
OUT_DIR = ROOT / "skills"

IGNORE_PATTERNS = shutil.ignore_patterns(
    ".git", "node_modules", "__pycache__", ".github", ".changeset",
    "tests", "evals", "*.mp4", "*.mov", "*.webm", "*.zip"
)


def copy_entry(src: Path, dst: Path, include=None):
    if dst.exists():
        shutil.rmtree(dst)
    dst.mkdir(parents=True, exist_ok=True)
    if include:
        for item in include:
            sp = src / item
            dp = dst / item
            if sp.is_dir():
                shutil.copytree(sp, dp, ignore=IGNORE_PATTERNS)
            elif sp.is_file():
                shutil.copy2(sp, dp)
    else:
        for entry in src.iterdir():
            if entry.name in {".git", "node_modules", "__pycache__", ".github", ".changeset", "tests", "evals"}:
                continue
            dp = dst / entry.name
            if entry.is_dir():
                shutil.copytree(entry, dp, ignore=IGNORE_PATTERNS)
            elif entry.is_file() and entry.stat().st_size < 5 * 1024 * 1024:
                shutil.copy2(entry, dp)


def main():
    data = json.loads(MANIFEST.read_text(encoding="utf-8"))
    OUT_DIR.mkdir(parents=True, exist_ok=True)

    cloned = {}
    with tempfile.TemporaryDirectory() as tmp:
        tmp_path = Path(tmp)
        for item in data["github_skills"]:
            repo = item["repo"]
            name = item["name"]
            subpath = item["source_subpath"]
            sparse = item.get("sparse", False)

            if repo not in cloned:
                repo_dir = tmp_path / repo.replace("/", "__")
                url = f"https://github.com/{repo}.git"
                print(f"Cloning {repo}...")
                if sparse:
                    subprocess.run(
                        ["git", "clone", "--depth", "1", "--filter=blob:none", "--sparse", url, str(repo_dir)],
                        check=True
                    )
                    subprocess.run(["git", "-C", str(repo_dir), "sparse-checkout", "set", subpath], check=True)
                else:
                    subprocess.run(["git", "clone", "--depth", "1", url, str(repo_dir)], check=True)
                cloned[repo] = repo_dir

            src = cloned[repo] / subpath if subpath != "." else cloned[repo]
            if not src.exists():
                print(f"WARNING: Missing {subpath} in {repo}")
                continue

            if item.get("multi_skill"):
                for sub in sorted(src.iterdir()):
                    if sub.is_dir() and (sub / "SKILL.md").exists():
                        copy_entry(sub, OUT_DIR / sub.name)
                        print(f"  Synced {sub.name}")
            else:
                copy_entry(src, OUT_DIR / name, include=item.get("include"))
                print(f"  Synced {name}")

    print(f"\nDone! Synced {len(list(OUT_DIR.iterdir()))} skill folders into {OUT_DIR}")


if __name__ == "__main__":
    main()
