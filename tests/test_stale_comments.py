import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "benchmarks"))

import stale_comments

FILE_NAME = "price.py"


@unittest.skipUnless(shutil.which("git"), "needs git")
class StaleCommentTests(unittest.TestCase):
    def stale_after(self, *texts):
        with tempfile.TemporaryDirectory() as folder:
            self.git(folder, "init", "--quiet")
            for text in texts:
                (Path(folder) / FILE_NAME).write_text(text, encoding="utf-8", newline="\n")
                self.git(folder, "add", FILE_NAME)
                self.git(folder, "commit", "--quiet", "--message", "change")
            return stale_comments.file_versions(folder, FILE_NAME)[-1].stale

    def git(self, folder, *arguments):
        identity = ["-c", "user.name=test", "-c", "user.email=test@example.com", "-c", "core.autocrlf=false"]
        subprocess.run(["git", "-C", folder, *identity, *arguments], capture_output=True, check=True)

    def test_new_comment_is_not_stale(self):
        self.assertEqual([False], self.stale_after("# ten percent\nrate = 10\n"))

    def test_code_changed_after_its_comment_is_stale(self):
        self.assertEqual([True], self.stale_after("# ten percent\nrate = 10\n", "# ten percent\nrate = 20\n"))

    def test_comment_changed_with_its_code_is_not_stale(self):
        self.assertEqual([False], self.stale_after("# ten percent\nrate = 10\n", "# twenty percent\nrate = 20\n"))

    def test_change_past_a_blank_line_does_not_count(self):
        self.assertEqual([False], self.stale_after("# rate\nrate = 10\n\nfee = 1\n", "# rate\nrate = 10\n\nfee = 2\n"))

    def test_trailing_comment_is_never_counted_as_stale(self):
        self.assertEqual([False], self.stale_after("rate = 10  # percent\n", "rate = 20  # percent\n"))


if __name__ == "__main__":
    unittest.main()
