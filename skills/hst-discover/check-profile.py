#!/usr/bin/env python3
"""Validate a project profile without inspecting the repository."""

import argparse
import json
import stat
import sys
from pathlib import Path


FIELDS = {
    "stack": {"languages": list, "frameworks": list},
    "dependencies": {"package_manager": str, "manifests": list},
    "services": list,
    "structure": {"source": str, "tests": str, "migrations": str},
    "commands": dict.fromkeys(("install", "run", "test", "lint", "format", "migrate"), str),
    "testing": {"framework": str, "config": str, "requires": list},
    "environment": {"template": str, "infrastructure": str},
}


def check_fields(value, fields, location):
    if not isinstance(value, dict):
        raise ValueError(f"{location} must be an object")
    for name, item in value.items():
        if name not in fields:
            continue
        field = f"{location}.{name}"
        expected = fields[name]
        if isinstance(expected, dict):
            check_fields(item, expected, field)
        elif expected is list:
            if not isinstance(item, list) or not all(isinstance(entry, str) for entry in item):
                raise ValueError(f"{field} must be an array of strings")
        elif not isinstance(item, str):
            raise ValueError(f"{field} must be a string")


def reject_constant(value):
    raise ValueError(f"{value} is not valid JSON")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project_root", type=Path)
    root = parser.parse_args().project_root
    runtime = root / ".harnester"
    profile = runtime / "project.json"

    try:
        if runtime.is_symlink() or not stat.S_ISREG(profile.lstat().st_mode):
            print(f"Unsafe profile path: {profile}", file=sys.stderr)
            return 2
        data = json.loads(profile.read_text(encoding="utf-8"), parse_constant=reject_constant)
        check_fields(data, FIELDS, "profile")
        if type(data.get("version")) is not int or data["version"] != 1:
            raise ValueError("profile.version must be the integer 1")
    except FileNotFoundError:
        print(f"Missing profile: {profile}", file=sys.stderr)
        return 1
    except (ValueError, RecursionError) as error:
        print(f"Invalid profile: {profile}: {error}", file=sys.stderr)
        return 1
    except OSError as error:
        print(f"Could not read profile: {profile}: {error.strerror}", file=sys.stderr)
        return 2

    return 0


if __name__ == "__main__":
    sys.exit(main())
