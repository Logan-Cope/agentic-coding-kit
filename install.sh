#!/usr/bin/env bash
# Install the "eyes open" agentic coding kit for Claude Code.
#
#   ./install.sh             skills -> ~/.claude/skills, CLAUDE.md -> ~/.claude/CLAUDE.md
#   ./install.sh --project   skills -> ./.claude/skills, CLAUDE.md -> ./CLAUDE.md
#
# Never overwrites anything without asking. With no terminal to ask on, it skips.
set -euo pipefail

KIT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
MODE="user"

for arg in "$@"; do
  case "$arg" in
    --project) MODE="project" ;;
    -h|--help) sed -n '2,7p' "$0" | sed 's/^# \{0,1\}//'; exit 0 ;;
    *) echo "Unknown option: $arg (try --help)" >&2; exit 2 ;;
  esac
done

if [ "$MODE" = "project" ]; then
  SKILLS_DEST="$PWD/.claude/skills"
  CLAUDE_DEST="$PWD/CLAUDE.md"
  if [ "$PWD" = "$KIT_DIR" ]; then
    echo "Run --project from the root of the repo you want to install into, not from the kit folder." >&2
    exit 2
  fi
else
  SKILLS_DEST="$HOME/.claude/skills"
  CLAUDE_DEST="$HOME/.claude/CLAUDE.md"
fi

# Ask a yes/no question on the terminal. Returns 1 (no) when there's no terminal.
ask() {
  local reply
  if [ -r /dev/tty ] && { true </dev/tty; } 2>/dev/null; then
    printf '%s [y/N] ' "$1" >/dev/tty
    read -r reply </dev/tty || reply=""
    case "$reply" in y|Y|yes|YES) return 0 ;; esac
  fi
  return 1
}

installed=(); skipped=(); updated=()

mkdir -p "$SKILLS_DEST"
for skill_dir in "$KIT_DIR"/skills/*/; do
  name="$(basename "$skill_dir")"
  dest="$SKILLS_DEST/$name"
  if [ ! -e "$dest" ]; then
    cp -R "$skill_dir" "$dest"
    installed+=("skill $name")
  elif diff -rq "$skill_dir" "$dest" >/dev/null 2>&1; then
    skipped+=("skill $name (already up to date)")
  elif ask "A skill named '$name' already exists at $dest. Replace it with the kit's version?"; then
    # Back up outside the skills folder, or Claude Code would load the old copy as a second skill.
    backup="$(dirname "$SKILLS_DEST")/skills-backup/$name.$(date +%Y%m%d%H%M%S)"
    mkdir -p "$(dirname "$backup")"
    mv "$dest" "$backup"
    cp -R "$skill_dir" "$dest"
    updated+=("skill $name (old copy saved to $backup)")
  else
    skipped+=("skill $name (kept yours)")
  fi
done

mkdir -p "$(dirname "$CLAUDE_DEST")"
if [ ! -e "$CLAUDE_DEST" ]; then
  cp "$KIT_DIR/CLAUDE.md" "$CLAUDE_DEST"
  installed+=("CLAUDE.md")
elif grep -q "My methodology lives in skills" "$CLAUDE_DEST"; then
  skipped+=("CLAUDE.md (kit section already there)")
elif ask "$CLAUDE_DEST already exists. Append the kit's instructions to the end of it?"; then
  { printf '\n\n'; cat "$KIT_DIR/CLAUDE.md"; } >>"$CLAUDE_DEST"
  updated+=("CLAUDE.md (kit instructions appended)")
else
  skipped+=("CLAUDE.md (kept yours; merge $KIT_DIR/CLAUDE.md by hand if you want it)")
fi

echo
echo "Installed to: $SKILLS_DEST and $CLAUDE_DEST"
for x in ${installed[@]+"${installed[@]}"}; do echo "  + $x"; done
for x in ${updated[@]+"${updated[@]}"};   do echo "  ~ $x"; done
for x in ${skipped[@]+"${skipped[@]}"};   do echo "  = $x"; done
echo
echo "Next: fill in the 'This repo' section of $CLAUDE_DEST with your build, test and lint commands."
echo "Then start Claude Code and ask it to build something. It should plan before it codes."
