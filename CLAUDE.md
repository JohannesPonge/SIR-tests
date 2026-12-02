# Instructions for Claude

## Git: commits and pushes

- Never run `git commit` or `git push` without asking first and getting explicit approval,
  every time. Approval for one commit or push does not carry over to the next.
- Before every commit, show what changed: run `git status` and `git diff` (or
  `git diff --staged` for staged changes) and summarize the changes, then ask whether to commit.
- Do not get around this with other forms of the command, such as `git -C <path> commit`,
  aliases, scripts, or amending and force-pushing.
