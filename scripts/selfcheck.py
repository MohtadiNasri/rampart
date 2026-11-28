#!/usr/bin/env python3
"""Rampart self-check: free, offline, no Claude tokens.

Checks the plugin structure and the secret scanner. Run from the repo root:
    python3 scripts/selfcheck.py      (Windows: py scripts/selfcheck.py)
Exit code 0 = all checks passed.
"""
import json
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EXPECTED_SKILLS = 15
EXPECTED_SECRETS_IN_EXAMPLES = 5
results = []
failures = []


def check(name, ok, detail="", fix=""):
    results.append(ok)
    print(("PASS " if ok else "FAIL ") + name + (f"  ({detail})" if detail else ""))
    if not ok:
        failures.append((name, fix))


PLUGIN = os.path.join("plugins", "rampart")


def path(*p):
    return os.path.join(ROOT, *p)


# 1. Manifests
try:
    plugin = json.load(open(path(PLUGIN, ".claude-plugin", "plugin.json"), encoding="utf-8"))
    market = json.load(open(path(".claude-plugin", "marketplace.json"), encoding="utf-8"))
    entry = next(p for p in market["plugins"] if p["name"] == plugin["name"])
    check("manifests parse", True)
    check("versions match", plugin["version"] == entry["version"], f'{plugin["version"]} / {entry["version"]}',
          "set the same \"version\" in plugins/rampart/.claude-plugin/plugin.json and .claude-plugin/marketplace.json")
except Exception as e:  # noqa: BLE001
    check("manifests parse", False, str(e), "fix the JSON syntax in .claude-plugin/*.json")

# 2. Skills
skills_dir = path(PLUGIN, "skills")
skills = sorted(d for d in os.listdir(skills_dir) if os.path.isdir(os.path.join(skills_dir, d)))
check(f"{EXPECTED_SKILLS} skills present", len(skills) == EXPECTED_SKILLS, f"found {len(skills)}",
      "a skill folder is missing or extra in plugins/rampart/skills/; update EXPECTED_SKILLS if intended")
fm = re.compile(r"^---\nname: (.+)\ndescription: (.+)\n---\n")
for s in skills:
    text = open(os.path.join(skills_dir, s, "SKILL.md"), encoding="utf-8").read()
    m = fm.match(text)
    ok = bool(m) and m.group(1).strip() == s and 0 < len(m.group(2)) <= 1024
    check(f"skill {s}: frontmatter", ok, "", f"plugins/rampart/skills/{s}/SKILL.md must start with ---, name: {s}, description: ..., ---")

# 3. Shipped plugin holds only files the plugin directory accepts (no scripts)
ALLOWED = {".md", ".json", ".png"}
bad = []
for dp, _, fns in os.walk(path(PLUGIN)):
    for fn in fns:
        if fn != "LICENSE" and os.path.splitext(fn)[1].lower() not in ALLOWED:
            bad.append(os.path.relpath(os.path.join(dp, fn), ROOT))
check("shipped plugin has no scripts or restricted files", not bad, ", ".join(bad) or "only .md/.json/.png + LICENSE",
      "move these out of plugins/rampart/ (scripts go in tools/ or scripts/)")

# 4. Every example named in TESTING.md exists
testing = open(path("TESTING.md"), encoding="utf-8").read()
named = sorted(set(re.findall(r"examples/[\w./-]+\.\w+", testing)))
missing = [n for n in named if not os.path.exists(path(n))]
check("examples referenced in TESTING.md exist", not missing, ", ".join(missing) or f"{len(named)} files",
      "restore the missing files in examples/ (git checkout -- examples/) or fix the path in TESTING.md")

# 5. Secret scanner behaves
sweep = path("tools", "sweep.py")


def sweep_count(target):
    out = subprocess.run([sys.executable, sweep, target, "--json"], capture_output=True, text=True)
    return len(json.loads(out.stdout or "[]"))


n = sweep_count(path("examples"))
check("scanner finds planted secrets in examples/", n == EXPECTED_SECRETS_IN_EXAMPLES, f"found {n}, expected {EXPECTED_SECRETS_IN_EXAMPLES}",
      "examples/ were edited (git checkout -- examples/) or the scanner rules in tools/sweep.py changed")
n = sweep_count(path(PLUGIN))
check("scanner reports no secrets in the shipped plugin", n == 0, f"found {n}",
      f"run: python3 {os.path.relpath(sweep, ROOT)} plugins/rampart  to see where")

print(f"\n{sum(results)}/{len(results)} checks passed")
if failures:
    print("\nNext steps:")
    for i, (name, fix) in enumerate(failures, 1):
        print(f"  {i}. {name}: {fix or 'see the FAIL line above'}")
else:
    print("Next step: ask Claude in this repo: Run the smoke test from TESTING.md")
sys.exit(0 if all(results) else 1)
