---
name: hst-init
description: Initialize an installed Harnester in a target project or repair missing workflow prerequisites.
---

# Init

1. Resolve the physical directory of this `SKILL.md` and read shared `../../AGENTS.md`. Identify the target project root separately. Ask if ambiguous.
2. Run `sh prepare.sh <shared-root> <project-root> <codex|claude>` using the helper path beside this skill. Pass absolute paths. Apply the shared [environment and command execution rules](../../AGENTS.md#environment-and-command-execution) to Harnester setup. Resolve recoverable setup errors and stop if prerequisites remain unmet. Application setup belongs to the execution stage.
3. Validate shared defaults and any project override per the shared instructions. Apply the shared [profile checks](../../AGENTS.md#project-profile). If the profile is missing, invoke `hst-discover` for the target root and validate the result. Preserve existing profiles, including invalid ones, and report any validation error.
4. Confirm the project-local task directory is usable. Report both roots, setup results, changes and blockers. Distinguish invalid profile contents from setup failures so workflow preflight can handle profile recovery separately.
