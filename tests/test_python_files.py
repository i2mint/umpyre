"""Which files are the project's: what git tracks, or what a walk finds without git."""

import os
import shutil
import subprocess
import sys
import warnings
from pathlib import Path

import pytest

from umpyre.collectors import python_files as module
from umpyre.collectors.python_files import python_files

needs_git = pytest.mark.skipif(shutil.which("git") is None, reason="needs git")


@pytest.fixture(autouse=True)
def _no_user_git_config(monkeypatch):
    monkeypatch.setenv("GIT_CONFIG_GLOBAL", os.devnull)
    monkeypatch.setenv("GIT_CONFIG_NOSYSTEM", "1")
    for name in ("GIT_DIR", "GIT_WORK_TREE", "GIT_ALLOW_PROTOCOL"):
        monkeypatch.delenv(name, raising=False)


def _write(root, *names):
    for name in names:
        (root / name).parent.mkdir(parents=True, exist_ok=True)
        (root / name).write_text("x = 1\n")


def _found(root):
    return [path.relative_to(root).as_posix() for path in python_files(root)]


def _git(root, *args):
    identity = ["-c", "user.name=a", "-c", "user.email=a@example.com"]
    allow = ["-c", "protocol.file.allow=always", "-c", "commit.gpgsign=false"]
    subprocess.run(
        ["git", "-C", str(root), *identity, *allow, *args],
        check=True,
        capture_output=True,
    )


@pytest.fixture
def outside_git(tmp_path, monkeypatch):
    """A folder in no work tree, wherever the tests run."""
    monkeypatch.setenv("GIT_CEILING_DIRECTORIES", str(tmp_path))
    root = tmp_path / "plain"
    root.mkdir()
    return root


@needs_git
def test_a_folder_outside_git_is_walked_without_a_warning(outside_git):
    _write(outside_git, "pkg/a.py")
    with warnings.catch_warnings():
        warnings.simplefilter("error")
        assert _found(outside_git) == ["pkg/a.py"]


@pytest.mark.parametrize(
    "stderr", [b"fatal: Not a git repository: x", b"FATAL: NOT A GIT REPOSITORY"]
)
def test_the_words_of_an_older_git_are_understood(outside_git, monkeypatch, stderr):
    def run(cmd, **kwargs):
        assert kwargs["env"]["LC_ALL"] == "C"  # git speaks English
        assert kwargs["env"].get("PATH") == os.environ.get("PATH")
        raise subprocess.CalledProcessError(128, cmd, stderr=stderr)

    monkeypatch.setattr(module.subprocess, "run", run)
    with warnings.catch_warnings():
        warnings.simplefilter("error")
        assert _found(outside_git) == []


@pytest.mark.parametrize(
    "error",
    [
        FileNotFoundError("git"),
        subprocess.TimeoutExpired("git", 60),
        subprocess.CalledProcessError(128, "git", stderr=b"fatal: dubious ownership"),
    ],
)
def test_git_that_fails_gives_one_warning_and_a_walk(outside_git, monkeypatch, error):
    _write(outside_git, "pkg/a.py")

    def run(*args, **kwargs):
        raise error

    monkeypatch.setattr(module.subprocess, "run", run)
    with pytest.warns(UserWarning, match="walking the folder") as caught:
        assert _found(outside_git) == ["pkg/a.py"]
    assert len(caught) == 1


def test_the_walk_skips_environments_and_build_output_only(outside_git):
    _write(
        outside_git,
        "setup.py",
        "pkg/a.py",
        "pkg/build/__init__.py",  # a package, whatever its name
        "pkg/build/b.py",
        "pkg/dist/__init__.py",
        "build/lib/pkg/a.py",
        "dist/x.py",
        "my_env/lib/x.py",
        *(
            f"{name}/lib/x.py"
            for name in (".venv", "venv", ".nox", ".tox", ".eggs", "__pypackages__")
        ),
        "node_modules/x/__init__.py",
        "node_modules/x/y.py",
        "a/site-packages/x.py",
    )
    (outside_git / "my_env" / "pyvenv.cfg").write_text("home = /usr/bin\n")
    (outside_git / "pkg" / "folder.py").mkdir()
    assert _found(outside_git) == [
        "pkg/a.py",
        "pkg/build/__init__.py",
        "pkg/build/b.py",
        "pkg/dist/__init__.py",
        "setup.py",
    ]


def test_the_walk_does_not_enter_what_it_skips(outside_git, monkeypatch):
    _write(outside_git, "pkg/a.py", "node_modules/deep/x.py", ".venv/lib/x.py")
    entered, scandir = [], os.scandir

    def record(path):
        entered.append(os.path.basename(str(path)))
        return scandir(path)

    monkeypatch.setattr(os, "scandir", record)
    assert _found(outside_git) == ["pkg/a.py"]
    assert entered and not {"deep", "lib"}.intersection(entered)


@pytest.mark.parametrize("tracked", [False, pytest.param(True, marks=needs_git)])
def test_a_folder_that_is_closed_stops_nothing(outside_git, monkeypatch, tracked):
    _write(outside_git, "pkg/a.py", "closed/x.py", "build/x.py")
    if tracked:
        _git(outside_git, "init", "-q")
        _git(outside_git, "add", ".")

    def refuse(path):  # up to Python 3.13, for a folder that may not be entered
        raise PermissionError(13, "Permission denied", str(path))

    monkeypatch.setattr(Path, "is_file", refuse)
    assert "pkg/a.py" in _found(outside_git)


@pytest.mark.parametrize("name", ["build", ".venv"])
def test_a_folder_asked_for_by_name_is_walked_whatever_its_name(outside_git, name):
    _write(outside_git, f"{name}/a.py")
    assert _found(outside_git / name) == ["a.py"]


@needs_git
@pytest.mark.skipif(sys.platform != "linux", reason="names are text elsewhere")
def test_a_tracked_name_that_is_not_utf8_is_read(tmp_path):
    name = os.fsdecode(b"caf\xe9.py")
    _git(tmp_path, "init", "-q")
    (tmp_path / name).write_text("x = 1\n")
    _git(tmp_path, "add", ".")
    assert python_files(tmp_path) == [tmp_path / name]


@needs_git
def test_the_files_of_a_submodule_are_another_project_s(tmp_path):
    library, project = tmp_path / "library", tmp_path / "project"
    for root, name in ((library, "lib.py"), (project, "a.py")):
        _write(root, name)
        _git(root, "init", "-q")
        _git(root, "add", ".")
        _git(root, "commit", "-q", "-m", "x")
    _git(project, "submodule", "add", "-q", str(library), "vendored")
    assert (project / "vendored" / "lib.py").is_file()
    assert _found(project) == ["a.py"]
