from src.greeter import greet, farewell


def test_greet_basic():
    assert greet("World") == "Hello, World!"


def test_farewell_basic():
    assert farewell("World") == "Goodbye, World!"
