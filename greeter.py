def greet(name: str) -> str:
    """Return a friendly greeting for the given name."""
    if not name or not name.strip():
        return "Hello, stranger!"
    return f"Hello, {name.strip()}!"
