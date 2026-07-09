import json
from pathlib import Path
from jsonschema import Draft202012Validator
from jsonschema.exceptions import ValidationError, best_match
from referencing import Registry, Resource

SCHEMAS_DIR = Path(__file__).parent / "schemas"

BASE_META_SCHEMA = "https://json-schema.org/draft/2020-12/schema"
STRICT_META_SCHEMA = "https://example.com/json-schema-meta-strict/2020-12/schema"


class DuplicateKeyError(ValueError):
    """A JSON object repeated a key at the same level (e.g. "type" appearing
    twice). Plain json.loads() silently keeps the last value and hides this
    from schema validation entirely, since by the time a validator sees the
    document it's already a dict with the duplicate collapsed away."""


def _reject_duplicate_keys(pairs: list[tuple[str, object]]) -> dict:
    seen = {}
    for key, value in pairs:
        if key in seen:
            raise DuplicateKeyError(f'duplicate key "{key}" in JSON object')
        seen[key] = value
    return seen


def load_strict_json(text: str) -> dict:
    """Parses JSON text like json.loads(), but raises DuplicateKeyError
    instead of silently keeping the last value if any object in the
    document repeats a key at the same level."""
    return json.loads(text, object_pairs_hook=_reject_duplicate_keys)


def _load_all_schemas() -> dict[str, dict]:
    schemas = {}
    for path in SCHEMAS_DIR.glob("*.json"):
        contents = load_strict_json(path.read_text())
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

