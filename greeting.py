def greet(name: str) -> str:
    if not name.strip():
        return "Hello!"
    return f"Hello, {name}!"
