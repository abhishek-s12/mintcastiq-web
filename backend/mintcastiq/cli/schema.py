from jsonschema import validate, Draft202012Validator


# Canonical MintCastIQ checklist schema
CHECKLIST_SCHEMA = {
    "type": "array",
    "items": {
        "type": "object",
        "required": ["section", "number", "player", "team", "flags", "raw"],
        "properties": {
            "section": {"type": ["string", "null"]},
            "number": {"type": "integer"},
            "player": {"type": "string"},
            "team": {"type": "string"},
            "flags": {"type": "array", "items": {"type": "string"}},
            "raw": {"type": "string"},
        },
    },
}

# Precompile validator for performance
_validator = Draft202012Validator(CHECKLIST_SCHEMA)

def validate_checklist(data):
    """
    Validate normalized checklist data against the MintCastIQ schema.
    Raises jsonschema.ValidationError on failure.
    """

    errors = sorted(_validator.iter_errors(data), key=lambda e: e.path)

    if errors:
        # Build a readable error message
        messages = []
        for err in errors:
            path = ".".join(str(p) for p in err.path)
            messages.append(f"{path}: {err.message}")

        raise ValidationError(
            "Checklist validation failed:\n" + "\n".join(messages)
        )

    return True
