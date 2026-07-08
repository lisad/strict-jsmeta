
# NOTE

This directory is intended for longer test schemas.  One-liners can be included
in the test files that include a bunch of examples in arrays that get tested 
against the base and strict validation.

Add a schema to this directory for it to be automatically picked up by the pytest suite,
and assumed that it should pass base validation but fail strict validation.
