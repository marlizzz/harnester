---
name: hst-init
description: Initialize an installed Harnester in a target project or repair missing workflow prerequisites.
---

# Init

1. Resolve the physical directory of this `SKILL.md` and read shared `../../AGENTS.md`. Identify the target project root separately. Ask if ambiguous.
2. Run `sh prepare.sh <shared-root> <project-root> <codex|claude>` using the helper path beside this skill. Pass absolute paths. Stop on errors.
3. Validate shared defaults and any project override per the shared instructions. If `.harnester/project.json` is missing, invoke `hst-discover` for the target root. Preserve existing profiles.
4. Confirm the profile parses as a version 1 JSON object and the project-local task directory is usable. Report both roots, changes, and blockers. Preserve invalid existing profiles and report how to refresh them.
