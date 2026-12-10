"""Tests for core/scripts/pull_check.py. Run: python3 -m unittest discover -s core/scripts/tests"""

from __future__ import annotations

import contextlib, io, shutil, sys, tempfile, unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))

import pull_check as P  # noqa: E402

README = """# How many active accounts?

- Date pulled: 2026-05-04
- Checked by: {checked}

## Files it uses

| File | What it holds |
| --- | --- |
| 01-active.sql | the count |
| 01-active.tsv | raw output |
"""


class PullCheckTest(unittest.TestCase):
    def setUp(self):
        self.dir = Path(tempfile.mkdtemp()) / "2026-05-04-active"
        self.dir.mkdir()
        self.write("README.md", README.format(checked="audit agent, 2026-05-04, pass: joins and window right"))
        self.write("01-active.sql", "SELECT count(*) AS n FROM accounts\n")
        self.write("01-active.tsv", "n\n412\n")

    def tearDown(self):
        shutil.rmtree(self.dir.parent, ignore_errors=True)

    def write(self, name, text):
        p = self.dir / name
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text, encoding="utf-8")
        return p

    def run_main(self, *args):
        out = io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(io.StringIO()):
            code = P.main([str(self.dir), *args])
        return code, out.getvalue()

    def test_clean_folder_passes(self):
        code, out = self.run_main()
        self.assertEqual(code, 0, out)
        self.assertTrue(out.strip().endswith("pull check: passed"))

    def test_checked_by_empty_or_in_sub_bullets_fails(self):
        self.write("README.md", README.format(checked="").replace(
            "- Checked by: \n", "- Checked by:\n  - audit agent, 2026-05-04, pass\n"))
        code, out = self.run_main()
        self.assertEqual(code, 1)
        self.assertIn("Checked by", out)

    def test_checked_by_placeholder_or_fail_verdict_fails(self):
        for checked in ("<reviewer agent or person>, <date>, <pass / fail and why>",
                        "audit agent, 2026-05-04, fail: join doubles rows"):
            self.write("README.md", README.format(checked=checked))
            code, _ = self.run_main()
            self.assertEqual(code, 1, checked)

    def test_scratch_subfolder_fails(self):
        self.write("scratch/00-checks.sql", "SELECT 1\n")
        code, out = self.run_main()
        self.assertEqual(code, 1)
        self.assertIn("scratch/", out)

    def test_query_without_output_or_empty_output_fails(self):
        self.write("02-check.sql", "SELECT 1\n")
        code, out = self.run_main()
        self.assertEqual(code, 1)
        self.assertIn("02-check.sql: no raw output", out)
        self.write("02-check.tsv", "n\n")
        code, out = self.run_main()
        self.assertIn("02-check.tsv: empty", out)

    def test_query_not_in_readme_fails(self):
        self.write("02-check.sql", "SELECT 1\n")
        self.write("02-check.tsv", "x\n1\n")
        code, out = self.run_main()
        self.assertEqual(code, 1)
        self.assertIn("02-check.sql: not named in the README", out)

    def test_unnumbered_file_fails(self):
        self.write("check.sql", "SELECT 1\n")
        code, out = self.run_main()
        self.assertEqual(code, 1)
        self.assertIn("check.sql: not a numbered", out)

    def test_answer_cites(self):
        ans = self.write("../answer.md", "412 active accounts (01-active.sql, checked by audit agent)\n")
        self.assertEqual(self.run_main("--answer", str(ans))[0], 0)
        ans.write_text("412 active accounts (02-other.sql)\n", encoding="utf-8")
        code, out = self.run_main("--answer", str(ans))
        self.assertEqual(code, 1)
        self.assertIn("02-other.sql", out)
        ans.write_text("412 active accounts, from a check sent to nul\n", encoding="utf-8")
        code, out = self.run_main("--answer", str(ans))
        self.assertEqual(code, 1)

    def test_answer_with_null_word_passes(self):
        ans = self.write("../answer.md", "412 active accounts, none null (01-active.sql)\n")
        self.assertEqual(self.run_main("--answer", str(ans))[0], 0)

    def test_answer_notes_numbers_no_output_holds(self):
        self.write("02-split.sql", "SELECT plan, n FROM x\n")
        self.write("02-split.tsv", "plan\tn\npro\t300\nfree\t112\n")
        self.write("README.md", README.format(checked="audit agent, 2026-05-04, pass: fine")
                   .replace("| 01-active.tsv", "| 02-split.sql | split |\n| 01-active.tsv"))
        ans = self.write("../answer.md", "412 active (01-active.sql): 300 pro, 72.8% of 412, 412 in total. "
                                         "Before filters 664 had an event (02-split.sql).\n")
        code, out = self.run_main("--answer", str(ans))
        self.assertEqual(code, 0, out)
        notes = [ln for ln in out.splitlines() if ln.startswith("note:")]
        self.assertEqual(len(notes), 1, out)
        self.assertIn("664", notes[0])

    def test_usage(self):
        with contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(P.main([]), 2)
            self.assertEqual(P.main([str(self.dir / "nope")]), 2)


if __name__ == "__main__":
    unittest.main()
