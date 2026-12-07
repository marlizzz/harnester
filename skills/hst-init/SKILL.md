---
name: hst-init
description: Initialize an installed Harnester in a target project or repair missing workflow prerequisites.
---

# Init

1. Resolve the target project root and Harnester root separately. Verify Harnester's `AGENTS.md`, `schemas/task-state.json`, and the skill files for `hst-init` and every workflow step, including `hst-workflow` itself. Report missing installation files as blockers. Resolve ambiguous roots before writing.
2. Read Harnester's `settings.yaml`. If absent, create it with the workflow defaults below. Preserve existing settings and report invalid configuration.

   ```yaml
   workflow:
     max_plan_revisions: 3
     max_review_revisions: 3
   ```

3. Ensure the project-root `AGENTS.md` and, for Claude projects, `CLAUDE.md` reference Harnester's instructions via paths relative to each file. Create applicable files if missing. Preserve existing text, recognize equivalent references, and avoid self-references when roots coincide.
4. In the Git repository containing Harnester's runtime directory, verify that `<Harnester root>/tasks/` is ignored and has no tracked contents. If needed, add one anchored rule to the repository's root `.gitignore` using the repository-relative path. Report tracked artifacts as blockers and preserve the index. If no Git repository applies, skip the ignore check. Create `tasks/` if missing. Preserve existing task state and artifacts.
5. If the project root lacks `project.yaml`, read and invoke `hst-discover` for that root. Preserve existing profiles.
6. Confirm prerequisites are met. Report both roots, changed paths and settings, and unresolved issues. Repeated runs should leave valid setup unchanged.
