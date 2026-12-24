# Benchmarks

The scripts and results behind the numbers in the README.

## Read cost

What share of a repo's source tokens are comments. Results and commits are in [`results/read-cost.json`](results/read-cost.json), measured on 21 Dec 2026.

- Counts every file `nocomment check` would check, tests included. Docstrings count as comments. License headers, tool directives and generated files are left out.
- Tokens are counted with tiktoken `o200k_base`. Another tokenizer gives other totals.
- openclaw is not low because of generated or data files. Its files are ordinary source and tests with almost no comments.

```bash
pip install -r benchmarks/requirements.txt
git clone --depth 1 https://github.com/openai/codex
python benchmarks/read_cost.py codex
python benchmarks/chart.py
```

## Stale comments

How many comments in `codex-rs/tui/src/chatwidget.rs` are older than the code under them, at each of its 998 commits. Results are in [`results/stale-comments.json`](results/stale-comments.json).

- The code under a comment is the lines right below it, up to a blank line, the next comment or 30 lines. A comment is stale when any of that code changed in a later commit.
- Stale does not mean wrong. Nobody read the 128 comments to see how many still hold.
- A rename or a reformat counts as a change. Code that moves within the file can count as new.
- It is one busy file and not an average of the repo.

```bash
git clone --filter=blob:none https://github.com/openai/codex
python benchmarks/stale_comments.py codex codex-rs/tui/src/chatwidget.rs --revision f3db17136230eb1613c06906ee78aa6c13619c9f
```
