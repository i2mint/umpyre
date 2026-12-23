"""The code counts look at the project's own files: those git tracks, excludes
matched inside the repo."""

import shutil
import subprocess

import pytest

from umpyre.collectors.umpyre_collector import UmpyreCollector

pytestmark = pytest.mark.skipif(shutil.which("git") is None, reason="needs git")


def _repo(root):
    (root / "pkg").mkdir(parents=True)
    (root / "pkg" / "a.py").write_text("def f():\n    return 1\n")
    (root / "tests").mkdir()
    (root / "tests" / "test_a.py").write_text("def test_f():\n    pass\n")
    venv = root / ".venv" / "lib" / "site-packages" / "lib_x"
    venv.mkdir(parents=True)
    (venv / "x.py").write_text("def g():\n    pass\n\ndef h():\n    pass\n")
    subprocess.run(["git", "init", "-q", str(root)], check=True)
    subprocess.run(["git", "-C", str(root), "add", "pkg", "tests"], check=True)
    return root


def test_untracked_files_such_as_a_venv_are_not_counted(tmp_path):
    root = _repo(tmp_path / "repo")
    metrics = UmpyreCollector(root_path=str(root), exclude_dirs=[]).collect()
    assert metrics["files_analyzed"] == 2  # pkg/a.py and tests/test_a.py
    assert metrics["num_functions"] == 2


def test_excludes_match_inside_the_repo_not_above_it(tmp_path):
    root = _repo(tmp_path / "tests" / "repo")  # the repo sits under a 'tests' folder
    metrics = UmpyreCollector(root_path=str(root), exclude_dirs=["tests"]).collect()
    assert metrics["files_analyzed"] == 1  # pkg/a.py; its own tests/ is excluded
