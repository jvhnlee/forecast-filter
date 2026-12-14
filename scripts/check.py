"""Validate the plugin and keep shared reference files in sync.

    python scripts/check.py          # check only (use in CI)
    python scripts/check.py --sync   # copy canonical references into every skill, then check
    python scripts/check.py --prefs ~/.claude/forecast-filter.md   # also validate a preferences file

Canonical copies of shared references live in skills/forecast-audit/references/.
Each skill keeps its own copy so it also works when uploaded on its own (e.g. claude.ai).
"""
import json, re, shutil, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CANON = ROOT / "skills/forecast-audit/references"
SHARED = {  # skill -> shared reference files it needs
    "forecast-generation": ["rubric.md", "sources.md", "analysis.md", "design.md", "report.html"],
    "anchor-check": ["rubric.md", "sources.md"],
    "source-check": ["sources.md"],
}

OPTIONS = ROOT / "skills/forecast-setup/references/options.md"
FREE = {"language", "regions", "units", "save_outputs", "author", "my_stake", "preset", "register_rules"}

def allowed_settings():
    """key -> allowed values (None = free text), read from the options.md settings table."""
    out = {}
    for m in re.finditer(r"^\| [^|]+ \| `(\w+)` \| ([^|]+) \|", OPTIONS.read_text(encoding="utf-8"), re.M):
        key, opts = m.groups()
        out[key] = None if key in FREE else {o.strip() for o in opts.split("·")}
    return out

def check_prefs(text, where, errors):
    allowed, presets = allowed_settings(), preset_names()
    for line in text.splitlines():
        m = re.match(r"^(\w+):\s*(.*)$", line.strip())
        if not m:
            continue
        key, val = m.groups()
        if key == "preset":
            if val not in presets:
                errors.append(f"{where}: unknown preset {val!r}")
        elif key not in allowed and key not in FREE:
            errors.append(f"{where}: unknown setting {key!r}")
        elif allowed.get(key) and val and val not in allowed[key]:
            errors.append(f"{where}: {key}: {val!r} is not one of {sorted(allowed[key])}")

def preset_names():
    return set(re.findall(r"^\| \d+ \| \*\*([\w-]+)\*\*", OPTIONS.read_text(encoding="utf-8"), re.M))

def check_options(errors):
    text = OPTIONS.read_text(encoding="utf-8")
    for name, keys in re.findall(r"^\| \d+ \| \*\*([\w-]+)\*\*[^|]*\|[^|]+\| (.+) \|$", text, re.M):
        check_prefs("\n".join(k.strip(" `;") for k in re.findall(r"`[^`]+`", keys)), f"preset {name}", errors)
    sample = re.search(r"```markdown\n(.*?)```", (ROOT / "skills/forecast-setup/SKILL.md").read_text(encoding="utf-8"), re.S)
    check_prefs(sample.group(1), "forecast-setup sample file", errors)
    for md in (ROOT / "skills").glob("*/SKILL.md"):  # keys a skill says it applies must exist
        for key in re.findall(r"preferences set `(\w+)", md.read_text(encoding="utf-8")):
            if key not in allowed_settings():
                errors.append(f"{md.parent.name}: refers to unknown setting {key!r}")

def main(sync, prefs=None):
    errors = []
    for skill, files in SHARED.items():
        for f in files:
            dst = ROOT / "skills" / skill / "references" / f
            if sync:
                dst.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(CANON / f, dst)
            if not dst.exists() or dst.read_bytes() != (CANON / f).read_bytes():
                errors.append(f"{dst.relative_to(ROOT)} differs from canonical; run with --sync")

    for p in (".claude-plugin/plugin.json", ".claude-plugin/marketplace.json"):
        try:
            json.loads((ROOT / p).read_text(encoding="utf-8"))
        except Exception as e:
            errors.append(f"{p}: {e}")

    for md in sorted(ROOT.glob("skills/*/SKILL.md")):
        text = md.read_text(encoding="utf-8")
        m = re.match(r"---\n(.*?)\n---\n", text, re.S)
        if not m:
            errors.append(f"{md.parent.name}: missing frontmatter"); continue
        fm = dict(line.split(": ", 1) for line in m.group(1).splitlines() if ": " in line)
        if fm.get("name") != md.parent.name:
            errors.append(f"{md.parent.name}: name must match folder")
        if not 0 < len(fm.get("description", "")) <= 1024:
            errors.append(f"{md.parent.name}: description missing or over 1024 chars")
        for ref in set(re.findall(r"`references/([\w.-]+)`", text)):
            if not (md.parent / "references" / ref).exists():
                errors.append(f"{md.parent.name}: references/{ref} not found")

    # The Inter rule is one long selector list; a stray insert inside it silently drops Inter everywhere.
    css = re.search(r"<style>(.*?)</style>", (ROOT / CANON / "report.html").read_text(encoding="utf-8"), re.S).group(1)
    if not re.search(r"\.credit\{font-family:var\(--sans\)", css):
        errors.append("report.html: the Inter selector list is broken")

    check_options(errors)
    if prefs:
        check_prefs(Path(prefs).expanduser().read_text(encoding="utf-8"), prefs, errors)

    for e in errors:
        print("FAIL", e)
    print("OK" if not errors else f"{len(errors)} problem(s)")
    return 1 if errors else 0

if __name__ == "__main__":
    a = sys.argv
    sys.exit(main("--sync" in a, a[a.index("--prefs") + 1] if "--prefs" in a else None))
