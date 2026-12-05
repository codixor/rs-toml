import itertools
from pathlib import Path
import subprocess
import tempfile
import unittest

from fuzz_gate import passed, required


class FuzzGateTests(unittest.TestCase):
    def test_only_two_result_combinations_pass(self):
        states = ("success", "skipped", "cancelled", "failure", "", None)
        accepted = {
            row for row in itertools.product(states, ("true", "false", "", None), states)
            if passed(*row)
        }
        self.assertEqual(accepted, {
            ("success", "true", "success"),
            ("success", "false", "skipped"),
        })

    def test_non_pr_events(self):
        for event in ("schedule", "workflow_dispatch"):
            self.assertTrue(required(event, None, None))
        with self.assertRaises(ValueError):
            required("pull_request", "", "head")

    def test_compare_only_pr_changes_and_include_renames(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)

            def git(*args):
                return subprocess.check_output(
                    ["git", "-c", "user.name=Test", "-c", "user.email=test@example.invalid",
                     "-c", "commit.gpgsign=false", *args], cwd=root, text=True,
                ).strip()

            def commit():
                git("add", "-A")
                git("commit", "-qm", "fixture")
                return git("rev-parse", "HEAD")

            git("init", "-q")
            (root / "src").mkdir()
            source = root / "src" / "lib.rs"
            source.write_text("initial")
            common = commit()
            source.write_text("base only")
            base = commit()
            git("checkout", "-q", "--detach", common)
            (root / "README.md").write_text("docs")
            docs = commit()
            self.assertFalse(required("pull_request", base, docs, tmp))
            source.rename(root / "moved")
            self.assertTrue(required("pull_request", base, commit(), tmp))
            for path in ("Cargo.toml", "fuzz/corpus/example", ".github/workflows/fuzz.yml",
                         "scripts/fuzz_gate.py", "scripts/test_fuzz_gate.py"):
                target = root / path
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_text("changed")
                head = commit()
                self.assertTrue(required("pull_request", head + "^", head, tmp))
            with self.assertRaises(subprocess.CalledProcessError):
                required("pull_request", "missing-ref", docs, tmp)


if __name__ == "__main__":
    unittest.main()
