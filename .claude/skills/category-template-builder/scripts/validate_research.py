#!/usr/bin/env python3
"""Validate research JSON files against site-research.schema.json.

Dependency-free subset of JSON Schema: type, required, enum, properties, items.
Usage: python3 validate_research.py products/<id>/research/*.json
"""
import json
import sys
from pathlib import Path

SCHEMA = Path(__file__).resolve().parent.parent / "references" / "site-research.schema.json"
TYPES = {"object": dict, "array": list, "string": str, "integer": int, "number": (int, float), "boolean": bool}


def check(value, schema, path, errors):
    expected = schema.get("type")
    if expected and not isinstance(value, TYPES[expected]):
        errors.append(f"{path}: expected {expected}, got {type(value).__name__}")
        return
    if "enum" in schema and value not in schema["enum"]:
        errors.append(f"{path}: {value!r} not in {schema['enum']}")
    if isinstance(value, dict):
        for key in schema.get("required", []):
            if key not in value:
                errors.append(f"{path}: missing required '{key}'")
        for key, sub in schema.get("properties", {}).items():
            if key in value:
                check(value[key], sub, f"{path}.{key}", errors)
    if isinstance(value, list) and "items" in schema:
        for i, item in enumerate(value):
            check(item, schema["items"], f"{path}[{i}]", errors)


def main(paths):
    schema = json.loads(SCHEMA.read_text())
    failed = 0
    for p in paths:
        if Path(p).name == "references.json":
            continue
        errors = []
        try:
            check(json.loads(Path(p).read_text()), schema, "$", errors)
        except json.JSONDecodeError as exc:
            errors.append(f"invalid JSON: {exc}")
        status = "OK" if not errors else f"{len(errors)} error(s)"
        print(f"{p}: {status}")
        for e in errors[:20]:
            print(f"  - {e}")
        failed += bool(errors)
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
