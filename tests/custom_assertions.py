from validators import strict_validator, base_validator

def assert_fails_strict(schema):
  assert not strict_validator().is_valid(schema), (
    f"expected schema to fail strict validation, but it passed: {schema!r}"
  )


def assert_passes_strict(schema):
  """Asserts a schema is valid under the strict meta-schema. Uses .validate()
  instead of .is_valid() so a failure raises jsonschema's own ValidationError,
  with its message/schema path/instance path, instead of a bare False."""

  strict_validator().validate(schema)


def assert_passes_base(schema):
  base_validator().validate(schema)