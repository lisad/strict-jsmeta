import pytest
from custom_assertions import assert_fails_strict, assert_passes_strict, assert_passes_base

# Schemas that are valid under the base 2020-12 meta-schema and also satisfy
# the strict add-on's enum/type-correspondence rules.
PASSES_STRICT_ENUM_TYPE = [
    {"type": "string", "enum": ["a", "b"]},
    {"type": "integer", "enum": [1, 2, 3]},
    {"type": "number", "enum": [1, 2.5]},
    {"type": ["string", "integer"], "enum": ["a", 1]},
    {"type": "boolean", "enum": [True, False]},
    {"type": "null", "enum": [None]},
    {"type": "object", "enum": [{"a": 1}]},
    {"type": "array", "enum": [[1, 2]]},
]

# Schemas that are valid under the base 2020-12 meta-schema but violate the
# strict add-on's enum/type-correspondence rules.
FAILS_STRICT_ENUM_TYPE = [
    {"type": "string", "enum": [80, 443]},
    {"type": "string", "enum": [ [], {} ]},
    {"type": "string", "enum": [True]},
    {"type": "integer", "enum": ["1"]},
    {"type": "object", "enum": [[1, 2]]},
    {"type": "array", "enum": [{"a": 1}]},
    {"type": "boolean", "enum": [None]},
    {"type": "null", "enum": [False]},
    {"type": ["string", "integer"], "enum": ["a", True]},
    {"enum": ["a", "b"]},  # "type" is required whenever enum values need a type to correspond to
]


@pytest.mark.parametrize("schema", PASSES_STRICT_ENUM_TYPE)
def test_passes_strict(schema):
    assert_passes_base(schema)
    assert_passes_strict(schema)


@pytest.mark.parametrize("schema", FAILS_STRICT_ENUM_TYPE)
def test_fails_strict(schema):
    assert_passes_base(schema)
    assert_fails_strict(schema)
