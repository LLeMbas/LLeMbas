"""Root writes its records where only root can write (`deploy/update.sh`).

The update helper runs as root. It used to keep which unit and vhost
templates were applied in `$PREFIX`, a directory the service account owns:
the account could put a link where a stamp was, and root's `tee` would write
through it wherever it pointed."""

from __future__ import annotations

import re
import shutil
import subprocess
from pathlib import Path

import pytest

DEPLOY = Path(__file__).resolve().parents[1] / "deploy"


def test_root_never_writes_into_the_service_accounts_directory():
    script = (DEPLOY / "update.sh").read_text()
    assert not re.search(r'tee "?\$PREFIX', script)
    assert 'STAMP="$STATE_DIR/unit-applied"' in script
    assert 'VHOST_STAMP="$STATE_DIR/vhost-applied"' in script
    assert "STATE_DIR=/var/lib/lembas-update" in script
    assert 'install -d -m 0755 -o root -g root "$STATE_DIR"' in script


def test_an_old_stamp_is_carried_over_only_as_a_plain_file_holding_a_hash():
    script = (DEPLOY / "update.sh").read_text()
    loop = script[script.index("for name in unit-applied vhost-applied"):]
    loop = loop[: loop.index("done") + 4]
    assert '! -L "$old"' in loop and '-f "$old"' in loop
    assert "[0-9a-f]\\{64\\}" in loop
    assert "rm " not in loop  # the old file is left alone


def test_the_installer_writes_the_stamps_in_the_same_place():
    script = (DEPLOY / "install.sh").read_text()
    assert "tee /var/lib/lembas-update/unit-applied" in script
    assert "tee /var/lib/lembas-update/vhost-applied" in script
    assert ".unit-applied" not in script and ".vhost-applied" not in script


@pytest.mark.skipif(not shutil.which("shellcheck"), reason="no shellcheck here")
def test_shellcheck_is_clean():
    result = subprocess.run(
        ["shellcheck", str(DEPLOY / "update.sh"), str(DEPLOY / "install.sh")],
        capture_output=True, text=True, check=False,
    )
    assert result.returncode == 0, result.stdout
