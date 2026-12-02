import pytest

from rag_assistant.text import normalize_whitespace


@pytest.mark.parametrize(
    ("raw", "expected"),
    [
        ("  Madde   1\n\nAmaç  ", "Madde 1 Amaç"),
        ("tek\tsatır", "tek satır"),
        ("", ""),
        ("Öğrenci şartları", "Öğrenci şartları"),
    ],
)
def test_normalize_whitespace(raw: str, expected: str) -> None:
    assert normalize_whitespace(raw) == expected
