
# Strict meta-schema for JSON Schemas.

The standard meta-schema for JSON Schemas is useful although it is not strict.  However,
if a schema author wants to apply more strict validation to their schema, in order to 
close a number of common holes or fix a number of common oversights, a strict meta-schema
could also be useful.  Making a JSON schema correspond to the strict meta-schema will
probably make it longer, so less concise and readable when documentation is the point
of the schema rather than strict validation.

We're inspired by [this paper](https://www.cri.minesparis.psl.eu/classement/doc/A-794.pdf?utm_source=awesome-jsonschema).  The authors surveyed tens of thousands of schema
documents and found many assumed types and type mismatches, along with other presumed
errors.

Some principles for 'strict': 

* Type should usually be stated, not inferred.
* When a type is stated, the other keywords operating in scope should not be inconsistent.

