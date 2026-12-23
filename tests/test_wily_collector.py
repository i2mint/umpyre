"""The complexity collector gives values, computed on the files, without touching git."""

import shutil
import subprocess

import pytest

from umpyre.collectors.wily_collector import WilyCollector

CODE = '''
def simple():
    return 1


def branchy(x):
    if x > 0:
        return 1
    elif x < 0:
        return -1
    return 0
'''


@pytest.fixture
def project(tmp_path, monkeypatch):
    monkeypatch.setenv("GIT_CONFIG_GLOBAL", "/dev/null")
    (tmp_path / "pkg").mkdir()
    (tmp_path / "pkg" / "m.py").write_text(CODE)
    if shutil.which("git"):
        subprocess.run(["git", "init", "-q", str(tmp_path)], check=True)
        subprocess.run(["git", "-C", str(tmp_path), "add", "pkg"], check=True)
    return tmp_path


def test_complexity_values_come_from_the_files(project, monkeypatch):
    pytest.importorskip("radon")
    real_run = subprocess.run

    def no_wily(cmd, *args, **kwargs):  # nothing may check out old commits
        assert "wily" not in cmd[0], cmd
        return real_run(cmd, *args, **kwargs)

    monkeypatch.setattr(subprocess, "run", no_wily)
    metrics = WilyCollector(repo_path=str(project)).collect()
    assert "error" not in metrics, metrics
    assert metrics["files_analyzed"] == 1
    assert metrics["cyclomatic_avg"] == pytest.approx(2.0)  # (1 + 3) / 2
    assert 0 < metrics["maintainability_index"] <= 100
    assert metrics["total_loc"] > 0


def test_without_radon_the_error_says_what_to_install(project, monkeypatch):
    import builtins

    real_import = builtins.__import__

    def no_radon(name, *args, **kwargs):
        if name == "radon" or name.startswith("radon."):
            raise ImportError("no radon")
        return real_import(name, *args, **kwargs)

    monkeypatch.setattr(builtins, "__import__", no_radon)
    metrics = WilyCollector(repo_path=str(project)).collect()
    assert "radon" in metrics["error"]
    assert metrics["files_analyzed"] == 0
