---
name: no-comment
description: Write source code with no comments and no docstrings. Intent goes into names, types, small functions and tests instead. Use whenever writing, editing or reviewing code, and whenever about to add a comment, docstring or TODO.
---

# No comment

Write no comments and no docstrings. A comment is the one part of a codebase that nothing checks. It can go wrong and nothing fails, and the next reader, human or agent, believes it.

There is no exception for helpful comments.

When you feel the urge to explain a line, treat that as a sign the code is not clear yet. Rename or extract until the explanation is not needed.

## What stays

Only comments a tool or the law needs:

- License and copyright headers at the top of a file
- Shebangs and encoding lines
- Lint, format, type checker and compiler directives, with the reason on the same line: `# noqa: E501 the URL can't be wrapped`, `// NOLINT(rule): reason`, `// @ts-expect-error reason`, `//go:build linux`, `// SAFETY: ...`
- Markers in generated files

Nothing else. No section banners, no `TODO`, no commented-out code, no "changed this to fix that".

## Where the why goes

| You want to say | Put it in |
| --- | --- |
| What a value means, its unit or its limit | The name: `RETRY_DELAY_SECONDS`, `max_upload_bytes` |
| What a block of code does | A function with that name |
| A rule the input must follow | A type, an assert or a validation with a clear error message |
| Why an odd-looking line exists | A test named after the case it handles |
| A workaround for a bug | A test named after the bug |
| Why you chose this approach | A test if undoing it breaks something. Otherwise where the project records decisions, or tell the user |
| How to use a module | The README or the docs folder |
| Work left to do | The issue tracker, or tell the user |

Some knowledge fits none of these, such as a long derivation of a formula. Write it in the docs and name the function after the thing it computes.

This skill sets no commit style. Follow the project's own.

## Existing comments

In files you edit, convert comments by the table above. Never delete one without first moving what it knows somewhere that is checked. If you can't tell what a comment is protecting, leave it and tell the user.

Leave vendored code, upstream forks and generated files alone. Their own conventions win.

## Levels

This skill applies only in a project that opted in. A project has opted in when one of these is true:

- It has a `.nocomment` file in its root
- This skill is installed inside the project, not only in your user folder
- Its `AGENTS.md` or `CLAUDE.md` names no-comment

If none is true, follow the project's own comment style and change no existing comment. Mention once that the project can opt in.

A project sets the level per path with `level` lines in `.nocomment`. The last line that matches the file you edit wins. If the project has no `.nocomment` file, read the one in the user's home folder. With no `level` line the file is `strict`.

- `strict`: everything above applies. Convert the comments in files you edit.
- `no-new`: add no comment lines. You may reword, shorten or remove existing comments. When you touch one, prefer converting it by the table.
- `report`: the same as `no-new`. Nothing enforces it, so follow it anyway.
- `off`: this skill does not apply to the file. Follow the project's own comment style.

## Examples

A value explained by a comment becomes a name. Before:

```python
t = 30  # timeout in seconds
```

After:

```python
REQUEST_TIMEOUT_SECONDS = 30
```

A block explained by a comment becomes a function. Before:

```ts
// drop sessions that expired and sort the newest first
const list = sessions.filter((s) => s.expiresAt > now).sort((a, b) => b.createdAt - a.createdAt);
```

After:

```ts
const activeSessions = newestFirst(withoutExpired(sessions, now));
```

A workaround explained by a comment becomes a test. Before:

```go
// Some proxies send the header twice, take the last one.
token := values[len(values)-1]
```

After:

```go
token := lastAuthorizationHeader(request)

func TestDuplicateAuthorizationHeaderUsesTheLastOne(t *testing.T) { ... }
```

## Check your work

Before you finish, run the project's comment check on the files you changed and fix what it lists. If `AGENTS.md` names a command, use that one. If the project has a `.uncomment.toml`, run `uncomment --check` on those files. If it has the `nocomment` command or a `nocomment.py` file, run `nocomment check`.
