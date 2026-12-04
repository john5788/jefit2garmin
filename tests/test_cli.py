"""Where jefit2garmin looks for config.toml when --config isn't given. Offline."""
import sys
from pathlib import Path

import pytest

from jefit2garmin.cli import default_config_file


def test_from_source_uses_the_current_folder(monkeypatch):
    monkeypatch.delattr(sys, "frozen", raising=False)
    assert default_config_file() == Path("userdata/config.toml")


def test_binary_uses_its_own_folder(monkeypatch, tmp_path):
    binary = tmp_path / "apps" / "jefit2garmin"
    binary.parent.mkdir()
    binary.touch()
    link = tmp_path / "jefit2garmin-link"
    try:
        link.symlink_to(binary)
    except OSError:  # Windows allows symlinks only in Developer Mode or as administrator
        pytest.skip("can't create a symlink here")
    monkeypatch.setattr(sys, "frozen", True, raising=False)
    monkeypatch.setattr(sys, "executable", str(link))
    assert default_config_file() == tmp_path / "apps" / "userdata" / "config.toml"
