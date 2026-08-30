def greet(name: str) -> str:
    """Return a friendly greeting for name."""
    return f"Hello, {name}!"


def farewell(name: str) -> str:
    """Return a friendly farewell for name."""
    return f"Goodbye, {name}!"


def scream(name: str) -> str:
    """Return the greeting for name in all uppercase."""
    return greet(name).upper()
