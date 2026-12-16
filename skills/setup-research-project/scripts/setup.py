"""Run from the selected project root. Preview unless --apply is passed."""
import argparse
import re
import subprocess
from pathlib import Path

root = Path.cwd().resolve()
templates = Path(__file__).resolve().parents[1]/"templates"
p = argparse.ArgumentParser(description=__doc__)
p.add_argument("--apply", action="store_true")
p.add_argument("--custom-layout", action="store_true", help="Acknowledge manually checked Matt setup or explicit standalone project")
p.add_argument("--skip-book", action="store_true")
p.add_argument("--no-claude", action="store_true", help="Skip creating or extending CLAUDE.md")
a = p.parse_args()
git = subprocess.run(["git","rev-parse","--show-toplevel"], capture_output=True, text=True)
if git.returncode or Path(git.stdout.strip()).resolve()!=root:
    p.error("Run at a Git project root.")
if root in templates.parents or root==Path.home().resolve():
    p.error("Select the research project, not this toolkit or home.")

def safe(rel):
    here = root
    for part in Path(rel).parts:
        here = here/part
        if here.is_symlink():
            p.error(f"Inspect symlink manually: {here}")
        if here.exists() and here!=root/rel and not here.is_dir():
            p.error(f"Expected a directory: {here}")
    if here.exists() and not here.is_file():
        p.error(f"Expected a file: {here}")
    return here

def read(rel):
    path = safe(rel)
    return path.read_bytes().decode() if path.exists() else ""

if read("AGENTS.override.md").strip():
    p.error("Active AGENTS.override.md shadows AGENTS.md. Reconcile manually.")
old = read("AGENTS.md")
claude = "" if a.no_claude and (root/"CLAUDE.md").is_symlink() else read("CLAUDE.md")
docs = ["docs/agents/issue-tracker.md","docs/agents/domain.md"]
if "### Triage labels" in old+claude:
    docs.append("docs/agents/triage-labels.md")
missing = [f for f in docs if not read(f).strip()]
if "## Agent skills" not in old+claude:
    missing.append("Matt's Agent skills section")
if missing:
    print("Matt setup incomplete or custom:", ", ".join(missing))
    if a.apply and not a.custom_layout:
        p.error("Run $setup-matt-pocock-skills first, then resume.")
else:
    print("Found standard Matt setup markers. Check contents against installed skill.")

start,end = "<!-- research-skills:begin -->","<!-- research-skills:end -->"
if old.count(start)!=old.count(end) or old.count(start)>1 or (start in old and old.index(start)>old.index(end)):
    p.error("Repair research markers manually.")
plan = []
if start not in old:
    block = (templates/"instructions.txt").read_text()
    if "## Agent skills" in claude and "## Agent skills" not in old:
        block += "\nFor engineering read the Agent skills section in CLAUDE.md and its linked instructions.\n"
    plan.append((safe("AGENTS.md"),old+("\n\n" if old else "")+start+"\n"+block+end+"\n"))
else:
    print("Preserve managed instructions. Review any drift manually.")

if not a.no_claude:
    if re.search(r"(?m)^\s*@(?:\./)?CLAUDE\.md\b",old):
        p.error("AGENTS.md imports CLAUDE.md. Resolve import direction before linking.")
    if not re.search(r"(?m)^\s*@(?:\./)?AGENTS\.md\s*$",claude):
        plan.append((safe("CLAUDE.md"),claude+("\n\n" if claude else "")+"@AGENTS.md\n"))

if not a.skip_book and (root/"book").exists() and not (root/"book"/".research-book").is_file():
    p.error("Existing book detected. Inspect it and use --skip-book to preserve its layout.")
for f in sorted(templates.rglob("*")):
    if not f.is_file() or f.name=="instructions.txt":
        continue
    rel=f.relative_to(templates)
    if a.skip_book and rel.parts[0]=="book":
        continue
    target=safe(rel)
    if not target.exists():
        plan.append((target,f.read_text()))
    else:
        print("preserve",rel)
for path,_ in plan:
    print("extend" if path.exists() else "create",path.relative_to(root))
if a.apply:
    for path,content in plan:
        path.parent.mkdir(exist_ok=True,parents=True)
        if path.name in ("AGENTS.md","CLAUDE.md") and path.exists():
            old = claude if path.name=="CLAUDE.md" else old
            if read(path.name)!=old:
                p.error("Instructions changed. Inspect and retry.")
            with path.open("ab") as out:
                out.write(content[len(old):].encode())
        else:
            with path.open("x", encoding="utf-8") as out:
                out.write(content)
print("Applied" if a.apply else "Preview only",len(plan),"changes")
