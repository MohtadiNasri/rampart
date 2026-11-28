#!/usr/bin/env python3
"""Run Rampart's automated evals without shipping them in the plugin.

The eval cases live in evals/ (outside the plugin, because they contain fake
secrets that the plugin directory must not receive). This script copies the
plugin and the cases into a temporary folder, runs `claude plugin eval` there,
and copies the results back to evals/results/.

Usage (from the repo root, in a normal terminal, not inside Claude):
    python3 scripts/run_evals.py --runs 1 --ablation none --tag core
    python3 scripts/run_evals.py --case dependency-triage --runs 1 --ablation none
Every argument is passed to `claude plugin eval`. Each case is a real Claude
session on your account, so start with one case or the core tag.
"""
import os
import shutil
import subprocess
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PLUGIN = os.path.join(ROOT, "plugins", "rampart")
EVALS = os.path.join(ROOT, "evals")


def main(args):
    claude = shutil.which("claude")
    if not claude:
        print("claude not found on PATH. Install Claude Code first.", file=sys.stderr)
        return 2
    with tempfile.TemporaryDirectory(prefix="rampart-evals-") as tmp:
        target = os.path.join(tmp, "rampart")
        shutil.copytree(PLUGIN, target)
        shutil.copytree(EVALS, os.path.join(target, "evals"), ignore=shutil.ignore_patterns("results"))
        code = subprocess.call([claude, "plugin", "eval", target, *args])
        results = os.path.join(target, "evals", "results")
        if os.path.isdir(results):
            shutil.copytree(results, os.path.join(EVALS, "results"), dirs_exist_ok=True)
            print(f"\nResults copied to {os.path.join('evals', 'results')}")
        return code


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
