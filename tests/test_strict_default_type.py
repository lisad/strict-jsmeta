import pytest
from custom_assertions import assert_fails_strict, assert_passes_strict, assert_passes_base

# Schemas that are valid under the base 2020-12 meta-schema and also satisfy
# the strict add-on's default/type-correspondence rules.
PASSES_STRICT_DEFAULT_TYPE = [
    {"type": "string", "default": "a"},
    {"type": "integer", "default": 1},
    {"type": "number", "default": 2.5},
    {"type": ["string", "integer"], "default": 1},
    {"type": "boolean", "default": True},
    {"type": "null", "default": None},
    {"type": "object", "default": {"a": 1}},
    {"type": "array", "default": [1, 2]},
    {"type": "string"},  # no default at all is unaffected by this rule
]

# Schemas that are valid under the base 2020-12 meta-schema but violate the
# strict add-on's default/type-correspondence rules.
FAILS_STRICT_DEFAULT_TYPE = [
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
]


@pytest.mark.parametrize("schema", PASSES_STRICT_DEFAULT_TYPE)
def test_passes_strict(schema):
    assert_passes_base(schema)
    assert_passes_strict(schema)


@pytest.mark.parametrize("schema", FAILS_STRICT_DEFAULT_TYPE)
def test_fails_strict(schema):
    assert_passes_base(schema)
    assert_fails_strict(schema)
