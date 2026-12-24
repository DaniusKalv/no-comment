import argparse
import difflib
import json
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import nocomment

TAB_WIDTH = 4
CODE_BLOCK_LINE_LIMIT = 30
NULL_OBJECT = "0" * 40
COMMENT_LINE_STARTS = ("//", "/*", "*", "#", '"""', "'''")


@dataclass(frozen=True)
class Version:
    index: int
    commit: str
    date: str
    lines: list
    ages: list
    findings: list
    stale: list


def git(repo, *arguments, stdin=None):
    return subprocess.run(["git", "-C", str(repo), *arguments], input=stdin, capture_output=True, check=True).stdout


def repository_label(repo):
    url = git(repo, "remote", "get-url", "origin").decode().strip()
    return "/".join(url.removesuffix(".git").rstrip("/").split("/")[-2:])


def fetch_file_blobs(repo, path, revision="HEAD"):
    is_partial_clone = subprocess.run(
        ["git", "-C", str(repo), "config", "--get", "remote.origin.promisor"], capture_output=True, check=False
    ).stdout.strip()
    if not is_partial_clone:
        return
    raw = git(repo, "log", "--no-renames", "--raw", "--no-abbrev", "--format=", revision, "--", path).decode()
    blobs = {line.split()[3] for line in raw.splitlines() if line.startswith(":")} - {NULL_OBJECT}
    git(
        repo,
        "-c",
        "fetch.negotiationAlgorithm=noop",
        "fetch",
        "origin",
        "--no-tags",
        "--no-write-fetch-head",
        "--recurse-submodules=no",
        "--filter=blob:none",
        "--stdin",
        stdin="".join(f"{blob}\n" for blob in sorted(blobs)).encode("ascii"),
    )


def file_commits(repo, path, revision="HEAD"):
    log = git(repo, "log", "--no-renames", "--format=%H %ad", "--date=short", revision, "--", path)
    return [line.split(" ", 1) for line in reversed(log.decode().splitlines())]


def file_texts(repo, path, commits):
    request = "".join(f"{commit}:{path}\n" for commit, _ in commits).encode()
    output = git(repo, "cat-file", "--batch", stdin=request)
    texts, position = [], 0
    for _ in commits:
        header_end = output.index(b"\n", position)
        header = output[position:header_end].split()
        if header[-1] == b"missing":
            texts.append(None)
            position = header_end + 1
            continue
        size = int(header[2])
        texts.append(output[header_end + 1 : header_end + 1 + size].decode("utf-8", errors="replace"))
        position = header_end + 1 + size + 1
    return texts


def comment_rows(finding):
    return range(finding.line - 1, finding.line - 1 + finding.line_count)


def code_block_under(lines, finding, comment_line_set):
    block = []
    row = finding.line - 1 + finding.line_count
    while row < len(lines) and len(block) < CODE_BLOCK_LINE_LIMIT:
        if not lines[row].strip() or row in comment_line_set:
            break
        block.append(row)
        row += 1
    return block


def stale_flags(lines, ages, findings):
    comment_line_set = {row for finding in findings for row in comment_rows(finding)}
    flags = []
    for finding in findings:
        is_trailing = not lines[finding.line - 1].lstrip().startswith(COMMENT_LINE_STARTS)
        block = [] if is_trailing else code_block_under(lines, finding, comment_line_set)
        comment_age = max(ages[row] for row in comment_rows(finding))
        flags.append(bool(block) and max(ages[row] for row in block) > comment_age)
    return flags


def file_versions(repo, path, revision="HEAD"):
    commits = file_commits(repo, path, revision)
    scan = nocomment.scanner_for(Path(path))
    config = nocomment.Config()
    versions, previous_lines, previous_ages = [], [], []
    for index, ((commit, date), text) in enumerate(zip(commits, file_texts(repo, path, commits))):
        if text is None:
            continue
        lines = text.expandtabs(TAB_WIDTH).splitlines()
        ages = [index] * len(lines)
        matcher = difflib.SequenceMatcher(None, previous_lines, lines, autojunk=False)
        for tag, old_start, old_end, new_start, new_end in matcher.get_opcodes():
            if tag == "equal":
                ages[new_start:new_end] = previous_ages[old_start:old_end]
        findings = nocomment.prose_comments(text, scan, config)
        versions.append(Version(index, commit, date, lines, ages, findings, stale_flags(lines, ages, findings)))
        previous_lines, previous_ages = lines, ages
    return versions


def summary(version):
    return {
        "number": version.index + 1,
        "commit": version.commit,
        "date": version.date,
        "lines": len(version.lines),
        "comments": len(version.findings),
        "stale_comments": sum(version.stale),
    }


def main(argv=None):
    parser = argparse.ArgumentParser(description="Count comments whose code changed after them, at every commit of a file.")
    parser.add_argument("clone", type=Path)
    parser.add_argument("path", help="file inside the clone, with forward slashes")
    parser.add_argument("--revision", default="HEAD", help="last commit to read")
    parser.add_argument("--out", type=Path, default=Path(__file__).resolve().parent / "results" / "stale-comments.json")
    arguments = parser.parse_args(argv)
    fetch_file_blobs(arguments.clone, arguments.path, arguments.revision)
    versions = file_versions(arguments.clone, arguments.path, arguments.revision)
    if not versions:
        parser.error(f"no commit of {arguments.path} found")
    stalest = max(versions, key=lambda version: sum(version.stale))
    result = {
        "checker": nocomment.VERSION,
        "repository": repository_label(arguments.clone),
        "path": arguments.path,
        "revision": git(arguments.clone, "rev-parse", arguments.revision).decode().strip(),
        "commits": len(file_commits(arguments.clone, arguments.path, arguments.revision)),
        "first": summary(versions[0]),
        "longest": summary(max(versions, key=lambda version: len(version.lines))),
        "stalest": summary(stalest),
        "last": summary(versions[-1]),
    }
    arguments.out.parent.mkdir(parents=True, exist_ok=True)
    arguments.out.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    for label in ("stalest", "last"):
        row = result[label]
        print(
            f"{label}: {row['stale_comments']} of {row['comments']} comments are older than their code"
            f" at commit {row['number']} of {result['commits']} ({row['date']})"
        )
    return 0


if __name__ == "__main__":
    sys.exit(main())
