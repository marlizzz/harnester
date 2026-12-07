#!/bin/sh
set -eu

root=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd -P)
claude=${CLAUDE_CONFIG_DIR:-"$HOME/.claude"}/skills
codex=$HOME/.agents/skills

# Check both destinations before making changes.
for dest in "$claude" "$codex"; do
    for skill in "$root"/skills/hst-*; do
        [ -f "$skill/SKILL.md" ] || exit 1
        link=$dest/${skill##*/}
        if [ -L "$link" ] && [ "$(readlink "$link")" = "$skill" ]; then
            continue
        fi
        if [ -e "$link" ] || [ -L "$link" ]; then
            printf 'Skill registration conflict: %s\n' "$link" >&2
            exit 1
        fi
    done
done

for dest in "$claude" "$codex"; do
    mkdir -p "$dest"
    for skill in "$root"/skills/hst-*; do
        link=$dest/${skill##*/}
        if [ -L "$link" ] && [ "$(readlink "$link")" = "$skill" ]; then
            continue
        fi
        ln -s "$skill" "$link"
    done
done
printf 'Registered Harnester skills from %s\n' "$root"
