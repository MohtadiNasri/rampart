#!/usr/bin/env python3
"""Rampart secret sweep: a small, dependency-free, pattern-based secret scanner.

Usage: sweep.py <path> [--json]
Exit code: 0 = nothing found, 1 = likely secrets found, 2 = usage error.
Values are always masked: only the first 4 characters are shown.
"""
import json
import math
import os
import re
import sys

PATTERNS = [
    ("AWS access key", re.compile(r"\b(AKIA|ASIA)[0-9A-Z]{16}\b")),
    ("GitHub token", re.compile(r"\b(ghp|gho|ghu|ghs|ghr)_[A-Za-z0-9]{36,}\b")),
    ("GitLab token", re.compile(r"\bglpat-[A-Za-z0-9_\-]{20,}\b")),
    ("Slack token", re.compile(r"\bxox[abprs]-[A-Za-z0-9-]{10,}\b")),
    ("Google API key", re.compile(r"\bAIza[0-9A-Za-z_\-]{35}\b")),
    ("Stripe live key", re.compile(r"\b(sk|rk)_live_[0-9A-Za-z]{20,}\b")),
    ("Private key", re.compile(r"-----BEGIN (RSA |EC |OPENSSH |DSA |PGP )?PRIVATE KEY")),
    ("JWT", re.compile(r"\beyJ[A-Za-z0-9_-]{10,}\.eyJ[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}")),
    ("URL with password", re.compile(r"[a-z][a-z0-9+.-]*://[^/\s:@]+:([^/\s:@]{4,})@")),
]

# key = value / key: value / <key>value</key> where the key name smells like a secret
GENERIC = re.compile(
    r"""(?ix)
    (api[_-]?key|apikey|secret|token|passw(or)?d|pwd|access[_-]?key|private[_-]?key|auth)
    [a-z0-9_\-]*
    (\s*[:=]\s*["']?|>)
    ([^\s"'<>,;]{8,})
    """
)

# references to variables, templates, or obvious dummy words are not secrets
PLACEHOLDER_PREFIX = re.compile(r"^(\$\{|\$\(|\$[A-Za-z_]|\{\{|%\(|<)")
PLACEHOLDER_WORD = re.compile(
    r"(?i)^(changeme|change_me|example|dummy|placeholder|xxx+|\*+|redacted|test|null|none|true|false|your[_-]?\w*)$"
)


def is_placeholder(value):
    return bool(PLACEHOLDER_PREFIX.match(value) or PLACEHOLDER_WORD.match(value))


SKIP_DIRS = {".git", "node_modules", "target", "build", "dist", ".venv", "venv", "__pycache__", ".idea"}
SKIP_EXT = {".png", ".jpg", ".jpeg", ".gif", ".pdf", ".zip", ".jar", ".class", ".so", ".exe", ".ico", ".woff", ".woff2", ".lock"}


def entropy(s):
    if not s:
        return 0.0
    counts = {c: s.count(c) for c in set(s)}
    return -sum(n / len(s) * math.log2(n / len(s)) for n in counts.values())


def mask(value):
    return value[:4] + "..."


def scan_line(line):
    hits = []
    for name, rx in PATTERNS:
        m = rx.search(line)
        if m:
            hits.append((name, m.group(0)))
    if not hits:
        m = GENERIC.search(line)
        if m:
            value = m.group(4)
            if not is_placeholder(value) and entropy(value) >= 3.0:
                hits.append((f"Generic secret ({m.group(1).lower()})", value))
    return hits


def iter_files(root):
    if os.path.isfile(root):
        yield root
        return
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
        for f in filenames:
            if os.path.splitext(f)[1].lower() not in SKIP_EXT:
                yield os.path.join(dirpath, f)


def main(argv):
    args = [a for a in argv if not a.startswith("--")]
    as_json = "--json" in argv
    if len(args) != 1:
        print(__doc__.strip(), file=sys.stderr)
        return 2
    findings = []
    for path in iter_files(args[0]):
        try:
            if os.path.getsize(path) > 2_000_000:
                continue
            with open(path, encoding="utf-8", errors="ignore") as fh:
                for n, line in enumerate(fh, 1):
                    if "rampart:ignore" in line:
                        continue
                    for kind, value in scan_line(line):
                        findings.append({"type": kind, "file": path, "line": n, "preview": mask(value)})
        except OSError:
            continue
    if as_json:
        print(json.dumps(findings, indent=2))
    elif findings:
        files = len({f["file"] for f in findings})
        print(f"Secret sweep: {len(findings)} likely secrets in {files} files\n")
        for f in findings:
            print(f"  {f['type']:<28} {f['file']}:{f['line']}  {f['preview']}")
    else:
        print("Secret sweep: no likely secrets found (pattern-based, not a guarantee).")
    return 1 if findings else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
