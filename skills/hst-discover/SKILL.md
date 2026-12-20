---
name: hst-discover
description: Inspect a project and generate or update its language-agnostic .harnester/project.json profile for agents and orchestrators.
---

# Discover

Read shared `../../AGENTS.md` relative to this skill's physical directory for root and artifact conventions.

## When to use

Use for an explicit discovery or refresh request, or to create, repair or
refresh a missing, invalid or demonstrably outdated profile. Routine workflow
preflight uses the shared [profile checks](../../AGENTS.md#project-profile).

## Preconditions

Identify the project root and read applicable project instructions. Inspect an
existing `.harnester/project.json` and working-tree changes before editing. If the root or
an existing profile's ownership is ambiguous, ask before writing. Decline to
write through a symlinked runtime directory or replace a symlinked profile.

## Workflow

1. For a known change, inspect only the evidence needed to update the affected
   fields, including related facts in other sections. For initial creation, an
   invalid profile that cannot be repaired locally, or an explicit full refresh,
   inspect the relevant repository structure, manifests and lockfiles, runtime
   version files, configuration, scripts, documentation, CI, tests, and
   infrastructure definitions. Exclude generated, vendored, and dependency
   directories unless they provide necessary evidence.
2. Identify languages, frameworks, package managers, services, relevant paths,
   and install, run, test, lint, format, and migration commands. Record versions
   only when supported by evidence; distinguish a declared constraint from an
   installed version. Capture available testing frameworks, commands,
   configuration, and environment requirements only when supported by evidence.
3. Ensure the project-local .harnester/ directory exists and is not a symlink.
   Generate or update `.harnester/project.json` under the project root using the schema below.
   Preserve supported existing facts and unrelated extensions. For a targeted
   update leave unaffected fields intact, and remove entries that the evidence
   shows no longer apply. Do not silently overwrite conflicting user changes.
   Omit unknown fields rather than guessing. Report conflicts, uncertainty, and
   evidence that could not be verified.
4. Validate the candidate's JSON syntax, field types, paths, and commands against
   the evidence before replacing the profile atomically. Review the resulting
   diff. Commands are discovered, not automatically run;
   execute a check only when safe and authorized, and report whether it ran.

## Profile format

The profile is factual project data for agents and orchestrators. Use relative
paths from the project root and command strings executable from that root.
Keep the schema language-agnostic. Use integer `"version": 1` and omit sections or keys
without evidence. Lists may contain multiple values; use a string for each
command, path, name, or version. Do not put secret values in the profile.

```json
{
  "version": 1,
  "stack": {
    "languages": [],
    "frameworks": []
  },
  "dependencies": {
    "package_manager": "",
    "manifests": []
  },
  "services": [],
  "structure": {
    "source": "",
    "tests": "",
    "migrations": ""
  },
  "commands": {
    "install": "",
    "run": "",
    "test": "",
    "lint": "",
    "format": "",
    "migrate": ""
  },
  "testing": {
    "framework": "",
    "config": "",
    "requires": []
  },
  "environment": {
    "template": "",
    "infrastructure": ""
  }
}
```

The example shows field types, not default values. Use a path pattern only
when it accurately describes multiple locations. For multiple independently
configured components, preserve their distinctions in clearly named extensions
rather than inventing a single project-wide command or path.

## Rules and decisions

- Record only evidence-backed facts; do not infer a command solely from a
  dependency or claim a command was tested when it was only discovered.
- Keep architectural rules and coding conventions in `AGENTS.md`, not the
  profile. Do not modify `AGENTS.md` as part of discovery.
- Resolve minor choices from repository evidence. Ask when conflicting evidence
  or a material ambiguity would produce a misleading profile; preserve existing
  data until resolved.
- Do not install dependencies, start services, or expose environment secrets as
  part of discovery.

## Failure handling and output

If evidence is missing, omit the field and report the gap. If a profile cannot
be safely updated or validated, preserve existing data and report the blocker.
Summarize the profile created or updated, material changes, unresolved conflicts,
and validation performed or unavailable. Identify discovered commands as
unverified unless actually checked.
