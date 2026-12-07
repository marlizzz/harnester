#!/bin/sh
set -eu

# Called by hst-init with its resolved shared root, target root, and runtime.
[ "$#" -eq 3 ] || exit 2
shared=$(CDPATH= cd -- "$1" && pwd -P)
project=$(CDPATH= cd -- "$2" && pwd -P)
case $3 in codex|claude) ;; *) exit 2 ;; esac

fail() { printf '%s\n' "$*" >&2; exit 1; }

for file in AGENTS.md settings.yaml schemas/task-state.json; do
    [ -r "$shared/$file" ] || fail "Missing shared file: $shared/$file"
done
for role in init discover plan critique dev review resolve cleanup workflow; do
    [ -r "$shared/skills/hst-$role/SKILL.md" ] || fail "Missing skill: hst-$role"
done

command -v check-jsonschema >/dev/null 2>&1 ||
    fail "Install check-jsonschema and make it available on PATH (see Harnester README.md)."
check-jsonschema --check-metaschema "$shared/schemas/task-state.json" ||
    fail "Cannot validate the Harnester task-state schema."

local_dir=$project/.harnester
for path in "$local_dir" "$local_dir/tasks"; do
    [ ! -L "$path" ] || fail "Expected a project-local directory: $path"
    if [ -e "$path" ]; then
        [ -d "$path" ] || fail "Expected a directory: $path"
    fi
done

if git -C "$project" rev-parse --is-inside-work-tree >/dev/null 2>&1; then
    tracked=$(git -C "$project" ls-files -- .harnester/tasks/)
    [ -z "$tracked" ] || fail "Task files are already tracked: $tracked"
    if ! git -C "$project" check-ignore -q -- .harnester/tasks/; then
        ignore=$project/.gitignore
        [ ! -L "$ignore" ] || fail "Refusing to edit symlink: $ignore"
        # A later negation can override an existing exact rule.
        if [ -f "$ignore" ] && grep -Fxq '/.harnester/tasks/' "$ignore"; then
            fail "Existing task ignore rule is overridden: $ignore"
        fi
        printf '\n/.harnester/tasks/\n' >> "$ignore"
        git -C "$project" check-ignore -q -- .harnester/tasks/ ||
            fail "Task directory is not ignored: $local_dir/tasks"
        printf 'Updated %s\n' "$ignore"
    fi
fi

mkdir -p "$local_dir/tasks"

add_reference() {
    file=$1
    [ ! -L "$file" ] || fail "Refusing to edit symlink: $file"
    [ "$file" != "$shared/AGENTS.md" ] || return 0
    if [ -f "$file" ] && grep -Fq 'Read Harnester’s shared instructions' "$file"; then
        return 0
    fi
    printf '\n## Harnester\n\nRead Harnester’s shared instructions before using Harnester skills. Resolve the physical directory of the registered `hst-init/SKILL.md` and read `../../AGENTS.md` from that directory. Use this project as the target root.\n' >> "$file"
    printf 'Updated %s\n' "$file"
}

add_reference "$project/AGENTS.md"
if [ "$3" = claude ] || [ -f "$project/CLAUDE.md" ]; then
    file=$project/CLAUDE.md
    [ ! -L "$file" ] || fail "Refusing to edit symlink: $file"
    if ! { [ -f "$file" ] && grep -Eq '^@(\./)?AGENTS\.md[[:space:]]*$' "$file"; }; then
        printf '\n@AGENTS.md\n' >> "$file"
        printf 'Updated %s\n' "$file"
    fi
fi
printf 'Prepared %s using %s\n' "$local_dir" "$shared"
