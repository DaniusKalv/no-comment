<h1 align="center">no-comment</h1>

<div align="center">

**A skill that stops coding agents from writing comments.**<br>
*Code moves. Comments don't.*

[![comments 0](https://img.shields.io/badge/comments-0-f5d90a)](https://github.com/DaniusKalv/no-comment)
[![test](https://github.com/DaniusKalv/no-comment/actions/workflows/test.yml/badge.svg)](https://github.com/DaniusKalv/no-comment/actions/workflows/test.yml)

![Code rain where only the comments are readable. They fall away, clear names replace the last one and its slashes form the no // logo.](docs/img/hero.gif)

</div>

*Real comments from [chatwidget.rs](https://github.com/openai/codex/blob/95b332c82028b4ef0ee896ebcba2005180feefe3/codex-rs/tui/src/chatwidget.rs) in openai/codex. Red ones are older than the code under them.*

---

Agentic workflows generate a lot of comments and many go stale as code changes. Every prompt that reads code spends context on them and outdated ones mislead agents.

**no-comment** keeps agents focused on code.

License headers are allowed. Old comments can stay too, with [one setting](#levels).

## Before / after

A trial check, the way agents tend to write it:

```ts
// Step 1: Calculate the difference
const d = daysBetween(start, now);
// Check if the trial has expired (14 days)
if (d > 14) {
  // Added error handling as requested
  throw new TrialExpired();
}
```

With no-comment:

```ts
const TRIAL_DAYS = 14;

const elapsedDays = daysBetween(start, now);
if (elapsedDays > TRIAL_DAYS) {
  throw new TrialExpired();
}
```

## Install

Paste into agent chat:

```text
Run `npx -y skills add DaniusKalv/no-comment -y` in this project and follow the no-comment skill from now on.
```

Or run in project root, with agent name from this table:

```bash
npx skills add DaniusKalv/no-comment -a claude-code
```

| Agent | Name |
| --- | --- |
| Claude Code | `claude-code` |
| GitHub Copilot | `github-copilot` |
| Codex | `codex` |
| Grok Build (formerly Cursor) | `grok` |
| Antigravity | `antigravity` |
| OpenCode | `opencode` |

Prompt and command both install the skill for one project only.

<details>
<summary>Install for all projects</summary>

Add `-g` to install command. Claude Code can also install it as a plugin:

```text
/plugin install no-comment --marketplace DaniusKalv/no-comment
```

Either way, nothing happens in a repo until it opts in with one line in `AGENTS.md` or `CLAUDE.md`:

```text
Write no comments and no docstrings. Follow the no-comment skill.
```

</details>

## Levels

Default is `strict`. To change it, add a `.nocomment` file to project root:

```text
level no-new
```

| Level | Old comments | New comments |
| --- | --- | --- |
| `strict` | Blocked, agents convert them in files they edit | Blocked |
| `no-new` | Stay | Blocked |
| `report` | Stay, listed by check | Listed by check |
| `off` | Stay | Allowed |

Add a path to set level for one folder, like `level strict src/billing`.

## Hard ban

No comments and no docstrings, not even helpful ones. An agent that may write good comments decides for itself which ones are good.

Only what a tool or the law needs stays:

- License headers
- Shebangs and encoding lines
- Lint and compiler directives
- Generated-file markers

What a comment would say goes into a name, a type or a test. [`SKILL.md`](skills/no-comment/SKILL.md) tells agents which one.

## Enforcement

Agents forget rules, so there is a check:

```bash
pipx install git+https://github.com/DaniusKalv/no-comment
nocomment check
```

It covers C, C++, Objective-C, JavaScript, TypeScript, Go, Rust, Java, C#, Swift, Kotlin, Python, Ruby, Shell and PowerShell.

[`setup/`](setup) has hooks for each step:

- **Claude Code, Codex, Copilot and Grok Build**: send comments back to agent to fix
- **pre-commit**: stops commit
- **CI**: fails pull request

Grok Build still uses `.cursor` folder. Codex and Grok Build terminal ask to trust project hooks first, with `/hooks` and `/hooks-trust`.

Exceptions go into `.nocomment` too:

```text
allow ^// Formula from
skip src/generated
```

`allow` keeps comments that match and `skip` leaves files out. `nocomment --help` has the rest.

## Numbers

**Comments go stale.** At worst, 128 of 357 comments in codex's `chatwidget.rs` were older than code under them. Older does not always mean wrong. [How it is counted](benchmarks/README.md#stale-comments).

**Stale comments cost more than none.** An outdated comment made GPT-4.1 [less correct than no comment at all](https://doi.org/10.1145/3832783.3834359).

**They take context from code.** An agent that opens a file reads every comment in it. Share of source tokens that are comments, in five agent-built repos:

![Share of source tokens that are comments: OpenHands 12.1%, opencode 10.5%, cline 7.2%, codex 5.2%, openclaw 0.5%.](benchmarks/results/read-cost.svg)

openclaw, largest of the five, gets by on 0.5% across 62,726 files. Method and limits are in [benchmarks/](benchmarks).

## FAQ

**Don't correct comments help?**
They do and [a study measured it](https://arxiv.org/abs/2609.09242). This is a bet that nobody keeps them correct at agent speed. In one test, [deleting 168,000 comment lines](https://stackness.dev/blog/do-code-comments-help-ai-coding-agents-168000-lines-deleted) didn't change quality of agent work. A team that reviews every line and updates every comment doesn't need this.

**Does it delete existing comments?**
Only in files an agent edits. It first moves what a comment says into a name, a type or a test, then removes it. Other files stay untouched. To only block new comments, set `level no-new`.

**What about comments that explain why?**
They become names or tests. If nothing can carry one, add an `allow` line to `.nocomment`.

**Why no docstrings?**
No comment.
