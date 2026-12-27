"""Print one page with every registered mod, made from registry/.

python tools/mods.py

After each merge that changes registry/, .github/workflows/mods.yml puts the page on the branch `mods`.
"""
import re
import subprocess
import sys
from collections import defaultdict

from check import ROOT, section

MAIN = "https://github.com/dow4-mod-commons/mod-commons/blob/main/"


def page(mods, activities, specs):
    """`mods` is (file, date of its last change, text). `specs` maps an activity to its file, if somebody wrote one."""
    rows, adds = [], defaultdict(list)
    for file, date, text in mods:
        heading = re.search(r"^# (.+)$", text, re.M)
        name = heading[1].strip() if heading else file.removesuffix(".md")
        contact, ids = (re.search(rf"^- {key}: (.+)$", text, re.M)[1].strip() for key in ("Contact", "Plugin IDs"))
        cells = [f"[{name}]({MAIN}registry/{file})", contact, ids, date]
        rows.append("| " + " | ".join(c.replace("|", "\\|") for c in cells) + " |")
        for spec, what in re.findall(r"^- `([\w-]+)`: (.+)$", section(text, "What it adds"), re.M):
            adds[spec].append(f"- {name}: {what}")
    out = ["# Registered mods", "",
           f"This page is made from [registry/]({MAIN.replace('/blob/', '/tree/')}registry) after each merge. To change it, change your mod's file there.", "",
           "| Mod | Contact | Plugin IDs | Last change |", "|---|---|---|---|", *rows, "", "## What they add"]
    for spec in activities:
        if adds[spec]:
            out += ["", f"### {f'[{spec}]({MAIN}{specs[spec]})' if spec in specs else spec}", "", *adds[spec]]
    return "\n".join(out) + "\n"


def main():
    files = sorted(p for p in (ROOT / "registry").glob("*.md") if p.name != "TEMPLATE.md")
    mods = [(p.name, subprocess.run(["git", "log", "-1", "--format=%cs", "--", p], cwd=ROOT, capture_output=True, text=True, check=True).stdout.strip(),
             p.read_text(encoding="utf-8")) for p in files]
    activities = re.findall(r"`([\w-]+)\.md`", (ROOT / "specs/README.md").read_text(encoding="utf-8"))
    specs = {p.stem: p.relative_to(ROOT).as_posix() for folder in ("specs/drafts", "specs") for p in (ROOT / folder).glob("*.md")}
    sys.stdout.reconfigure(encoding="utf-8", newline="\n")
    print(page(mods, dict.fromkeys(activities), specs), end="")


if __name__ == "__main__":
    main()
