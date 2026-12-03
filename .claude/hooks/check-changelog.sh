#!/usr/bin/env bash
# PreToolUse hook (Bash and PowerShell tools): stop "git commit" until this
# branch updates CHANGELOG.md. Exit 2 blocks the command and sends the message
# on stderr back to Claude. Put "[skip changelog]" in the commit message to skip.

input=$(cat)

# Only check commands that run "git commit" (at the start, or after && ; |).
printf '%s' "$input" | grep -qE '("command" *: *"|&& *|; *|\| *)git( -C [^ ]+)? commit' || exit 0

# Escape hatch for commits that need no changelog entry.
printf '%s' "$input" | grep -qF '[skip changelog]' && exit 0

cd "${CLAUDE_PROJECT_DIR:-.}" || exit 0
git rev-parse --git-dir >/dev/null 2>&1 || exit 0

# Changed in the working tree or staged?
[ -n "$(git status --porcelain -- CHANGELOG.md)" ] && exit 0

# Changed in an earlier commit on this branch?
base=$(git merge-base HEAD origin/main 2>/dev/null || git merge-base HEAD main 2>/dev/null)
if [ -n "$base" ] && [ -n "$(git diff --name-only "$base" HEAD -- CHANGELOG.md)" ]; then
  exit 0
fi

echo "CHANGELOG.md is not updated on this branch. Run the changelog skill (/changelog) to add an entry, stage CHANGELOG.md, then commit again. If this commit needs no entry, add [skip changelog] to the commit message." >&2
exit 2
