import pytest
from custom_assertions import assert_fails_strict, assert_passes_strict, assert_passes_base

# Schemas that are valid under the base 2020-12 meta-schema and also satisfy
# the strict add-on's oneOf/anyOf type-correspondence rules.
PASSES_STRICT_ONEOF_TYPE = [
    {"type": ["string", "number"], "oneOf": [{"type": "string"}, {"type": "number"}]},
    {"type": "string", "oneOf": [{"type": "string", "maxLength": 3}, {"type": "string", "pattern": "^a"}]},
    {"type": "integer", "oneOf": [{"type": "integer", "multipleOf": 2}, {"type": "integer", "multipleOf": 3}]},
    {"oneOf": [{"const": 1}]},
    {"type": "number", "anyOf": [{"type": "integer"}, {"type": "number", "minimum": 0}]},
]

# Schemas that are valid under the base 2020-12 meta-schema but violate the
# strict add-on's oneOf/anyOf type-correspondence rules.
FAILS_STRICT_ONEOF_TYPE = [
    {"type": "object", "oneOf": [{"type": "string"}, {"type": "number"}]},
    {"type": "string", "anyOf": [{"type": "array"}]},
    {"oneOf": [{"type": "string"}, {"type": "number"}]},  # no outer type at all
    {"type": "array", "anyOf": [ { "type": "object" }, { "type": "object" }]}
]


@pytest.mark.parametrize("schema", PASSES_STRICT_ONEOF_TYPE)
def test_passes_strict(schema):
    assert_passes_base(schema)
    assert_passes_strict(schema)


@pytest.mark.parametrize("schema", FAILS_STRICT_ONEOF_TYPE)
def test_fails_strict(schema):
    assert_passes_base(schema)
    assert_fails_strict(schema)
