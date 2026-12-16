import tempfile
import unittest
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SETUP = ROOT/"skills/setup-research-project/scripts/setup.py"
sys.path.insert(0,str(ROOT/"skills/design-experiment/scripts"))
from verify_run import verify, identity


class TestRepo(unittest.TestCase):
    def setUp(self):
        t=tempfile.TemporaryDirectory()
        self.addCleanup(t.cleanup)
        self.r=Path(t.name)
        subprocess.run(["git","init","-q"],cwd=self.r,check=True)

    def cmd(self,*args,ok=True,script=SETUP):
        c=subprocess.run([sys.executable,str(script),*args],cwd=self.r,capture_output=True,text=True)
        self.assertEqual(c.returncode==0,ok,c.stderr+c.stdout)
        return c.stdout

    def matt(self,name="AGENTS.md"):
        (self.r/name).write_bytes(b"# Existing\r\n## Agent skills\r\nKeep me")
        d=self.r/"docs/agents"
        d.mkdir(parents=True)
        for f in ["issue-tracker.md","domain.md"]:
            (d/f).write_text("local configuration")

    def snapshot(self):
        return {p:p.read_bytes() for p in self.r.rglob("*") if p.is_file() and ".git" not in p.parts}

    def test_missing(self):
        self.assertIn("incomplete",self.cmd())
        self.cmd("--apply",ok=False)
        self.assertEqual(self.snapshot(),{})

    def test_repeat_and_preservation(self):
        self.matt()
        old=self.snapshot()
        self.cmd()
        self.assertEqual(old,self.snapshot())
        self.cmd("--apply")
        for path,data in old.items():
            self.assertTrue(path.read_bytes().startswith(data))
        (self.r/"book/index.qmd").write_text("real evidence")
        before=self.snapshot()
        self.cmd("--apply")
        self.assertEqual(before,self.snapshot())

    def test_claude(self):
        self.matt("CLAUDE.md")
        self.cmd("--apply")
        self.assertIn("CLAUDE.md",(self.r/"AGENTS.md").read_text())

    def test_shared_guidance(self):
        self.matt("CLAUDE.md")
        self.cmd("--apply")
        self.cmd("--apply")
        text=(self.r/"CLAUDE.md").read_text()
        self.assertIn("Keep me",text)
        self.assertEqual(text.count("@AGENTS.md"),1)

    def test_opt_out(self):
        self.matt()
        self.cmd("--apply","--no-claude")
        self.assertFalse((self.r/"CLAUDE.md").exists())

    def test_import_loop(self):
        self.matt()
        with (self.r/"AGENTS.md").open("a") as out:
            out.write("\n@CLAUDE.md\n")
        self.cmd("--apply",ok=False)
        self.assertFalse((self.r/"CLAUDE.md").exists())

    def test_book(self):
        self.matt()
        (self.r/"book").mkdir()
        self.cmd("--apply",ok=False)
        self.cmd("--apply","--skip-book")
        self.assertFalse(list((self.r/"book").iterdir()))

    def test_override(self):
        self.matt()
        (self.r/"AGENTS.override.md").write_text("active")
        self.cmd("--apply",ok=False)

    def test_link(self):
        self.matt()
        (self.r/"book").symlink_to(self.r/"docs")
        self.cmd("--apply",ok=False)

    def test_install(self):
        d=self.r/"skills"
        d.mkdir()
        (d/"ask-matt").mkdir()
        def run(action,ok=True):
            self.cmd(action,"--dest",str(d),script=ROOT/"install.py",ok=ok)
        x=d/"walkthrough"
        x.mkdir()
        run("install",False)
        self.assertEqual(len(list(d.iterdir())),2)
        x.rmdir()
        run("install")
        run("install")
        self.assertEqual(len(list(d.glob("*/SKILL.md"))),10)
        run("uninstall")
        self.assertEqual(list(d.iterdir()),[d/"ask-matt"])

    def test_wrong_model(self):
        class OtherTree: pass
        with self.assertRaisesRegex(ValueError,"estimator"):
            verify({"estimator":"xgboost.sklearn.XGBClassifier"},{"estimator":identity(OtherTree())})

    def test_fields(self):
        verify({"split":{"ids":[1,2]}},{"split":{"ids":[1,2]},"extra":True})
        for bad in [{},{"ids":[True,2]},{"ids":[2,1]}]:
            with self.assertRaises(ValueError):
                verify({"ids":[1,2]},bad)
