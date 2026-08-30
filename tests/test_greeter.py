from src.greeter import greet, farewell, scream


def test_greet_basic():
    assert greet("World") == "Hello, World!"


def test_farewell_basic():
    assert farewell("World") == "Goodbye, World!"


def test_scream_basic():
    assert scream("World") == "HELLO, WORLD!"
