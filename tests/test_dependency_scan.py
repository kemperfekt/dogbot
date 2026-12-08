"""The dependency scan fails on a known high or critical vulnerability.

Runs Trivy with the same options as tools/check.sh against a fixture with a
vulnerable package. Skipped where Trivy is not installed; CI installs it.
"""

import shutil
import subprocess
from pathlib import Path

import pytest

from tools.check_dependency_scan import trivy_command

TRIVY = shutil.which("trivy")


@pytest.mark.skipif(TRIVY is None, reason="trivy not installed (tools/install_tools.sh)")
def test_scan_fails_on_known_vulnerability(tmp_path: Path) -> None:
    # jinja2 2.10 has CVE-2019-10906 (high), fixed in 2.10.1.
    (tmp_path / "requirements.txt").write_text("jinja2==2.10\n")
    result = subprocess.run(trivy_command(str(tmp_path)), capture_output=True, text=True)
    assert result.returncode == 1, result.stdout + result.stderr
    assert "CVE-2019-10906" in result.stdout


@pytest.mark.skipif(TRIVY is None, reason="trivy not installed (tools/install_tools.sh)")
def test_scan_passes_without_known_vulnerability(tmp_path: Path) -> None:
    (tmp_path / "requirements.txt").write_text("jinja2==3.1.6\n")
    result = subprocess.run(trivy_command(str(tmp_path)), capture_output=True, text=True)
    assert result.returncode == 0, result.stdout + result.stderr
