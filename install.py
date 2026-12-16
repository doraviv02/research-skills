"""Link this checkout into Codex's user skill directory. No project edits."""
import argparse
from pathlib import Path
import os

src = Path(__file__).resolve().parent / "skills"
p = argparse.ArgumentParser(description=__doc__)
p.add_argument("action", choices=["install", "status", "uninstall"], nargs="?", default="install")
p.add_argument("--dest", type=Path, default=Path.home()/".agents"/"skills")
p.add_argument("--dry-run", action="store_true")
args = p.parse_args()
dest = args.dest.expanduser().resolve()
if src == dest or src in dest.parents:
    p.error("Choose a destination outside skills/")
items = []
for skill in sorted(src.iterdir()):
    if not (skill/"SKILL.md").is_file():
        continue
    target = dest/skill.name
    state = ("linked" if target.is_symlink() and os.readlink(target)==str(skill)
             else "occupied" if os.path.lexists(target) else "absent")
    print(state, target)
    items.append((skill, target, state))
if len(items)!=10:
    p.error("Expected ten skills. Check your download.")
if args.action=="install" and any(s=="occupied" for _,_,s in items):
    p.error("Name collision. Nothing installed. Inspect occupied paths above.")
if args.action=="status" or args.dry_run:
    raise SystemExit()
if args.action=="install":
    dest.mkdir(parents=True, exist_ok=True)
for skill,target,state in items:
    if args.action=="install" and state=="absent":
        target.symlink_to(skill, target_is_directory=True)
        print("linked", target)
    if args.action=="uninstall" and state=="linked":
        target.unlink()
        print("unlinked", target)
