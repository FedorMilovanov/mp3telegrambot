from __future__ import annotations

from pathlib import Path

import pytest
from packaging.version import Version

from tools.check_requirements_lock import POLICY, direct_requirements, locked_requirements, validate_lock


def _write(path: Path, content: str) -> None:
    path.write_text(content, encoding="utf-8")


def test_repository_lock_covers_all_direct_requirements() -> None:
    result = validate_lock()
    assert result["policy"] == POLICY
    direct_count = result["direct_count"]
    locked_count = result["locked_count"]
    assert isinstance(direct_count, int)
    assert isinstance(locked_count, int)
    assert direct_count > 0
    assert locked_count >= direct_count


def test_missing_direct_package_fails(tmp_path: Path) -> None:
    direct = tmp_path / "requirements.txt"
    lock = tmp_path / "requirements-lock.txt"
    _write(direct, "requests>=2\npython-dotenv>=1\n")
    _write(lock, "requests==2.34.2\n")

    with pytest.raises(RuntimeError, match="python-dotenv"):
        validate_lock(direct_paths=(direct,), lock_path=lock)


def test_non_exact_or_duplicate_lock_entry_fails(tmp_path: Path) -> None:
    direct = tmp_path / "requirements.txt"
    lock = tmp_path / "requirements-lock.txt"
    _write(direct, "requests>=2\n")
    _write(lock, "requests>=2\n")
    with pytest.raises(RuntimeError, match="exact == pin"):
        validate_lock(direct_paths=(direct,), lock_path=lock)

    _write(lock, "requests==2.34.2\nRequests==2.34.2\n")
    with pytest.raises(RuntimeError, match="Duplicate"):
        validate_lock(direct_paths=(direct,), lock_path=lock)


def test_locked_version_must_satisfy_direct_range(tmp_path: Path) -> None:
    direct = tmp_path / "requirements.txt"
    lock = tmp_path / "requirements-lock.txt"
    _write(direct, "requests>=3\n")
    _write(lock, "requests==2.34.2\n")

    with pytest.raises(RuntimeError, match="violate"):
        validate_lock(direct_paths=(direct,), lock_path=lock)


def test_filelock_security_floor_is_declared_for_runtime() -> None:
    declared = direct_requirements((Path("requirements.txt"),))
    assert "filelock" in declared, "the security floor must not depend on upstream transitive ranges"
    specifier = declared["filelock"].specifier
    assert not specifier.contains("4.2.5")
    assert not specifier.contains("4.2.12")
    assert specifier.contains("4.3.0")
    assert specifier.contains("4.3.1")
    assert not specifier.contains("5.0.0")


def test_filelock_lock_pin_is_at_or_above_first_patched_release() -> None:
    locked = locked_requirements(Path("requirements-lock.txt"))
    pin = next(iter(locked["filelock"].specifier)).version
    assert Version(pin) >= Version("4.3.0"), f"filelock {pin} is affected by the published lock advisories"
    assert Version(pin) < Version("5.0.0"), "virtualenv currently requires filelock<5"
