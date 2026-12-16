"""Return a greeting for a non-empty name."""


def greet(name: str) -> str:
    """Return a greeting.

    name must be a non-empty string. An empty name raises ValueError.
    """
    if not name:
        raise ValueError("name is empty")
    return f"Hello, {name}"
