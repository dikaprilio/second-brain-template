"""Exercise the notebook with a disposable copy of the actual templates."""

import os
import shutil
import tempfile
import unittest
from datetime import date
from pathlib import Path

import brain

ROOT = Path(__file__).resolve().parent.parent
TODAY = date(2026, 3, 11)


class NotebookTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.addCleanup(os.chdir, Path.cwd())
        os.chdir(temp.name)
        Path("HOME.md").write_text("# Home\n")
        Path("projects").mkdir()

    def inspect(self):
        return brain.inspect_notes(
            {p.as_posix() for p in Path(".").rglob("*.md")}, TODAY
        )

    def test_all_templates_are_findable(self):
        shutil.copytree(
            ROOT / "templates", "templates", ignore=shutil.ignore_patterns("README.md")
        )
        for kind, folder in brain.DESTINATIONS.items():
            Path(folder).mkdir(exist_ok=True)
            index = Path(folder, "README.md")
            if not index.exists():
                index.write_text("# Index\n")
                with Path("HOME.md").open("a") as out:
                    out.write(f"[{folder}]({index.as_posix()})\n")
            brain.new(kind, f"[Trial] {kind} café", TODAY)
            page = Path(folder, f"{TODAY}-trial-{kind}-café.md")
            self.assertIn(kind, page.read_text().splitlines()[0])
        self.assertEqual(self.inspect()[:2], ([], []))

    def test_no_overwrite(self):
        shutil.copytree(ROOT / "templates", "templates")
        Path("projects/README.md").write_text("# Projects\n")
        brain.new("project", "Our first event", TODAY)
        file = Path(f"projects/{TODAY}-our-first-event.md")
        file.write_text("Progress")
        with self.assertRaises(FileExistsError):
            brain.new("project", "Our first event", TODAY)
        self.assertEqual(file.read_text(), "Progress")
        self.assertEqual(Path("projects/README.md").read_text().count(file.name), 1)

    def test_missing_path_and_heading(self):
        Path("HOME.md").write_text("[a](absent.md) [b](#missing)\n")
        errors, _, _ = self.inspect()
        self.assertEqual(len(errors), 2)
        self.assertIn("missing file", errors[0])
        self.assertIn("missing heading", errors[1])

    def test_links_and_examples(self):
        Path("HOME.md").write_text(
            "[note](projects/a%20b.md#try-again-1) [web](https://example.org)\n"
            "`[inline](absent.md)`\n~~~md\n[code](absent.md)\n~~~\n"
        )
        Path("projects/a b.md").write_text(
            "# Try again\n## Try again\n[home](../HOME.md)\n"
        )
        self.assertEqual(self.inspect()[:2], ([], []))

    def test_disconnected_cycle(self):
        Path("projects/a.md").write_text("[next](b.md)")
        Path("projects/b.md").write_text("[previous](a.md)")
        errors, queue, _ = self.inspect()
        self.assertEqual(errors, [])
        self.assertEqual(len(queue), 2)

    def test_review(self):
        Path("INBOX.md").write_text("- [ ] capture\n- [x] filed\n")
        Path("QUESTIONS.md").write_text("- [ ] decide\n```\n- [ ] skip\n```\n")
        Path("HOME.md").write_text(
            "**Review by** 2026-03-10\n**Review by** 2026-03-11\n"
            "**Review by** 2026-03-12\n**Review by** 2026-02-30\n"
        )
        errors, queue, _ = self.inspect()
        self.assertEqual(len(errors), 1)
        self.assertEqual(len(queue), 4)
        self.assertEqual(sum(item.startswith("Review due") for item in queue), 2)
