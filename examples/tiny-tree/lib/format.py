"""String helpers with no external side effects."""


def normalize(value: str) -> str:
    """Return value stripped and lowercased."""
    return value.strip().lower()
