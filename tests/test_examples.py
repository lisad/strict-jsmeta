"""Each file in examples/fails-strict/ is a schema that is technically legal
(passes the base 2020-12 meta-schema) but demonstrates a bad idea the strict
meta-schema is designed to catch. Read the file's "$comment" for the why.

Drop a new *.json file in that directory to add another example -- no new
test code needed, it's picked up here automatically.
"""

from pathlib import Path

import pytest
from custom_assertions import assert_fails_strict, assert_passes_base
from validators import load_strict_json

EXAMPLES_DIR = Path(__file__).parent.parent / "examples" / "fails-strict"


def _example_files() -> list[Path]:
    return sorted(EXAMPLES_DIR.glob("*.json"))


@pytest.mark.parametrize("example_path", _example_files(), ids=lambda p: p.stem)
def test_example_passes_base_but_fails_strict(example_path):
    schema = load_strict_json(example_path.read_text())

    assert_passes_base(schema)
    assert_fails_strict(schema)
