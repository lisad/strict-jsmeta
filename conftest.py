import json
from pathlib import Path

import pytest
from jsonschema import Draft202012Validator
from jsonschema.exceptions import ValidationError, best_match
from referencing import Registry, Resource

SCHEMAS_DIR = Path(__file__).parent / "schemas"

BASE_META_SCHEMA = "https://json-schema.org/draft/2020-12/schema"
STRICT_META_SCHEMA = "https://example.com/json-schema-meta-strict/2020-12/schema"


def _load_all_schemas() -> dict[str, dict]:
    schemas = {}
    for path in SCHEMAS_DIR.glob("*.json"):
        contents = json.loads(path.read_text())
        schemas[contents["$id"]] = contents
    return schemas

def registry():
    resources = [
        Resource.from_contents(contents) for contents in _load_all_schemas().values()
    ]
    return Registry().with_resources(
        (resource.id(), resource) for resource in resources
    )


def base_validator():
    """Validates candidate schemas against the untouched, official meta-schema."""
    return Draft202012Validator({"$ref": BASE_META_SCHEMA}, registry=registry())


def strict_validator():
    """Validates candidate schemas against the strict add-on meta-schema."""
    return Draft202012Validator({"$ref": STRICT_META_SCHEMA}, registry=registry())

