import pytest

from tools.check_file_size import LIMIT, read_exceptions, too_long


def test_flags_long_files_that_are_not_exceptions() -> None:
    files = {"app/a.py": LIMIT + 1, "app/b.py": LIMIT, "app/c.py": LIMIT + 50}
    assert too_long(files, {"app/c.py": "generated"}) == ["app/a.py"]


def test_reads_exceptions_with_reason() -> None:
    text = "# comment\n\napp/big.py  # generated from the knowledge base\n"
    assert read_exceptions(text) == {"app/big.py": "generated from the knowledge base"}


def test_rejects_exception_without_reason() -> None:
    with pytest.raises(ValueError):
        read_exceptions("app/big.py\n")
