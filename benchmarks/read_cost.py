import argparse
import json
import subprocess
import sys
from pathlib import Path

import tiktoken

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import nocomment

ENCODING_NAME = "o200k_base"
INLINE_SPACE = " \t"


def git(directory, *arguments):
    completed = subprocess.run(["git", "-C", str(directory), *arguments], capture_output=True, check=True)
    return completed.stdout.decode().strip()


def repository_label(directory):
    url = git(directory, "remote", "get-url", "origin")
    return "/".join(url.removesuffix(".git").rstrip("/").split("/")[-2:])


def widened(text, start, end):
    left = start
    while left > 0 and text[left - 1] in INLINE_SPACE:
        left -= 1
    right = end
    while right < len(text) and text[right] in INLINE_SPACE + "\r":
        right += 1
    starts_the_line = left == 0 or text[left - 1] == "\n"
    ends_the_line = right == len(text) or text[right] == "\n"
    if starts_the_line and ends_the_line:
        return left, min(right + 1, len(text))
    return (left, end) if ends_the_line else (start, end)


def without_comments(text, comments):
    kept = []
    position = 0
    for comment in comments:
        start, end = widened(text, comment.start, comment.start + len(comment.text))
        kept.append(text[position:start])
        position = max(position, end)
    kept.append(text[position:])
    return "".join(kept)


def measure(directory, encoding):
    config = nocomment.Config()
    totals = {"files": 0, "files_with_comments": 0, "tokens": 0, "comment_tokens": 0}
    for path in nocomment.files_under(directory):
        scan = nocomment.scanner_for(path)
        if scan is None or not path.is_file() or nocomment.is_skipped(nocomment.display_name(path, directory), config):
            continue
        try:
            text = path.read_bytes().decode("utf-8-sig")
        except (OSError, UnicodeDecodeError):
            continue
        comments = nocomment.prose_parts(text, scan, config)
        tokens = len(encoding.encode_ordinary(text))
        totals["files"] += 1
        totals["tokens"] += tokens
        if comments:
            totals["files_with_comments"] += 1
            totals["comment_tokens"] += tokens - len(encoding.encode_ordinary(without_comments(text, comments)))
    return totals


def main(argv=None):
    parser = argparse.ArgumentParser(description="Measure what share of a repo's source tokens are comments.")
    parser.add_argument("clones", nargs="+", type=Path)
    parser.add_argument("--out", type=Path, default=Path(__file__).resolve().parent / "results" / "read-cost.json")
    arguments = parser.parse_args(argv)
    encoding = tiktoken.get_encoding(ENCODING_NAME)
    rows = []
    for directory in arguments.clones:
        row = {
            "repository": repository_label(directory),
            "commit": git(directory, "rev-parse", "HEAD"),
            "date": git(directory, "log", "-1", "--format=%cs"),
            **measure(directory, encoding),
        }
        row["comment_share"] = round(row["comment_tokens"] / row["tokens"], 4) if row["tokens"] else 0
        rows.append(row)
        print(
            f"{row['repository']}: {row['comment_tokens']:,} of {row['tokens']:,} tokens"
            f" are comments ({100 * row['comment_share']:.1f}%) in {row['files']:,} files"
        )
    result = {"encoding": ENCODING_NAME, "checker": nocomment.VERSION, "repositories": rows}
    arguments.out.parent.mkdir(parents=True, exist_ok=True)
    arguments.out.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
