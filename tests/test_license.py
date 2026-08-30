def test_license_is_mit():
    content = open("LICENSE").read()
    assert "MIT License" in content
    assert "2026" in content
