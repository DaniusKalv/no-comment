# Working on this repo

This repo follows its own rule. Read `skills/no-comment/SKILL.md` before you write code here.

- No comments and no docstrings in `nocomment.py`, `tests/` or `benchmarks/`. The files under `tests/fixtures` are the exception, since they exist to hold comments.
- `nocomment.py` stays one file with no dependencies outside the Python standard library. Only `benchmarks/` may use a dependency, and it goes into `benchmarks/requirements.txt`.
- Before you finish, run both of these from the repo root and get them clean:

```
python -m unittest discover tests
python nocomment.py check
```

- A new language or a new allowed directive needs a line in a clean fixture and a line in a dirty fixture. In dirty fixtures every comment that must be reported has the word `FLAG` on its first line, and the test compares those lines with what the checker reports.
- When the checker reports something that isn't a comment, add the smallest case that shows it to a clean fixture first, then fix the scanner.
- Prose in the READMEs and the skill uses no em dashes, no semicolons and no Oxford comma.
- Every number in the README comes from a file in `benchmarks/results`. No result goes in before it is measured.