import subprocess, sys
def test_cli_runs_help():
    out = subprocess.run([sys.executable, "-m", "src.cli", "--help"], capture_output=True)
    assert out.returncode == 0
