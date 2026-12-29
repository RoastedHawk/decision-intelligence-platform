import pytest
cli = pytest.importorskip("src.cli")
def test_cli_help():
    import subprocess, sys
    out = subprocess.run([sys.executable, "-m", "src.cli", "--help"], capture_output=True)
    assert out.returncode == 0
