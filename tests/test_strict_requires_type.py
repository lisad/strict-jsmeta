import pytest
from custom_assertions import assert_fails_strict, assert_passes_strict, assert_passes_base

# The strict meta-schema requires that keywords that imply a type ("minimum", "minLength",
# "uniqueItems" and so on) go alongside a "type" value that corresponds.  This prevents
# mismatches (pairing "integer" with the string limit "minLength") and also prevents
# some keywords from being added at the wrong layer by accident. 

# Schemas that are valid under the base 2020-12 meta-schema and also satisfy
# the strict meta-schema's type-correspondence rules.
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
    {"type": "array", "uniqueItems": True},
    {"type": "object", "additionalProperties": {"type": "string", "maxLength": 10 } }
]

# Schemas that are valid under the base 2020-12 meta-schema but violate the
# strict meta-schema's type-correspondence rules.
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
    {"uniqueItems": True},
    {"type": "string", "uniqueItems": True},
    {"type": "array", "items": {"type": "string", "uniqueItems": True}},
    {"type": "array", "items": {"type": "object", "uniqueItems": True, "properties": { } } },
    {"type": "object", "additionalProperties": {"type": "string"} ,"propertyNames": { "maxLength": 10 } },
    {"type": "object", "additionalProperties": {"type": "string","propertyNames": {  } } },
    {"type": "array", "items": {"type": "object", "minItems": 1} },
    {"type": "array", "items": { "type": "string" }, "minLength": 1},
    {"type": "object", "additionalProperties": {"type": "string", "minProperties": 1} },
    {"type": "array", "additionalProperties": False, "items": { } },
    {"type": "array", "anyOf": [{ "type": "object" }, { "type": "object" } ] }
]


@pytest.mark.parametrize("schema", PASSES_STRICT_TYPE)
def test_passes_strict(schema):
    assert_passes_base(schema)
    assert_passes_strict(schema)


@pytest.mark.parametrize("schema", FAILS_STRICT_DUE_TO_TYPE)
def test_fails_strict(schema):
    assert_passes_base(schema)
    assert_fails_strict(schema)
