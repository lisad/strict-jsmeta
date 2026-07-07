import pytest
from custom_assertions import assert_fails_strict, assert_passes_strict, assert_passes_base

# Schemas that are valid under the base 2020-12 meta-schema and also satisfy
# the strict add-on's type-correspondence rules.
PASSES_STRICT_TYPE = [
    {"type": "string"},
    True,
    False,
    {"type": "array", "contains": {"type": "string"}},
    {"type": ["array", "null"], "contains": {"type": "string"}},
    {"type": "object", "properties": {"a": {"type": "string"}}},
    {"type": "integer", "minimum": 0},
    {"type": "string", "minLength": 1},
    {"type": "array", "unevaluatedItems": False},
    {"type": "string", "contentEncoding": "base64"},
    {"type": "string", "format": "email"},
    {"not": {"type": "string"}},
]

# Schemas that are valid under the base 2020-12 meta-schema but violate the
# strict add-on's type-correspondence rules.
FAILS_STRICT_DUE_TO_TYPE = [
    {"contains": {"type": "string"}},
    {"type": "string", "contains": {"type": "string"}},
    {"properties": {"a": {"type": "string"}}},
    {"minimum": 0},
    {"minLength": 1},
    {"unevaluatedItems": False},
    {"contentEncoding": "base64"},
    {"format": "email"},
    {"type": "object", "properties": {"bad": {"contains": {"type": "string"}}}},
]


@pytest.mark.parametrize("schema", PASSES_STRICT_TYPE)
def test_passes_strict(schema):
    assert_passes_base(schema)
    assert_passes_strict(schema)


@pytest.mark.parametrize("schema", FAILS_STRICT_DUE_TO_TYPE)
def test_fails_strict(schema):
    assert_passes_base(schema)
    assert_fails_strict(schema)
