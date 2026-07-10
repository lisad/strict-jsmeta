import pytest
from custom_assertions import assert_fails_strict, assert_passes_strict, assert_passes_base

# Schemas that are valid under the base 2020-12 meta-schema and also satisfy
# the strict add-on's default/examples type-correspondence rules.
PASSES_STRICT_METADATA_TYPE = [
    {"type": "string", "default": "a"},
    {"type": "integer", "default": 1},
    {"type": "number", "default": 2.5},
    {"type": ["string", "integer"], "default": 1},
    {"type": "boolean", "default": True},
    {"type": "null", "default": None},
    {"type": "object", "default": {"a": 1}},
    {"type": "array", "default": [1, 2]},
    {"type": "string", "examples": ["a", "b"]},
    {"type": "integer", "examples": [1, 2, 3]},
    {"type": "number", "examples": [1, 2.5]},
    {"type": ["string", "integer"], "examples": ["a", 1]},
    {"type": "boolean", "examples": [True, False]},
    {"type": "null", "examples": [None]},
    {"type": "object", "examples": [{"a": 1}]},
    {"type": "array", "examples": [[1, 2]]},
    {"type": "string"},  # no default/examples at all is unaffected by these rules
]

# Schemas that are valid under the base 2020-12 meta-schema but violate the
# strict add-on's default/examples type-correspondence rules.
FAILS_STRICT_METADATA_TYPE = [
    {"type": "object", "default": None},
    {"type": "string", "default": 80},
    {"type": "string", "default": True},
    {"type": "integer", "default": "1"},
    {"type": "object", "default": [1, 2]},
    {"type": "array", "default": {"a": 1}},
    {"type": "boolean", "default": None},
    {"type": "null", "default": False},
    {"type": ["string", "integer"], "default": True},
    {"default": "a"},  # "type" is required whenever a default value needs a type to correspond to
    {"type": "integer", "examples": ["27017"]},
    {"type": "string", "examples": [80, 443]},
    {"type": "string", "examples": [[], {}]},
    {"type": "string", "examples": [True]},
    {"type": "integer", "examples": ["1"]},
    {"type": "object", "examples": [[1, 2]]},
    {"type": "array", "examples": [{"a": 1}]},
    {"type": "boolean", "examples": [None]},
    {"type": "null", "examples": [False]},
    {"type": ["string", "integer"], "examples": ["a", True]},
    {"examples": ["a", "b"]},  # "type" is required whenever examples need a type to correspond to
]


@pytest.mark.parametrize("schema", PASSES_STRICT_METADATA_TYPE)
def test_passes_strict(schema):
    assert_passes_base(schema)
    assert_passes_strict(schema)


@pytest.mark.parametrize("schema", FAILS_STRICT_METADATA_TYPE)
def test_fails_strict(schema):
    assert_passes_base(schema)
    assert_fails_strict(schema)
