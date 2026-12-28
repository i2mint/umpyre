"""The Python files of a project, and what to say of one that cannot be read."""

import os
import subprocess
import warnings
from pathlib import Path

# Seconds to wait for ``git ls-files``
_GIT_TIMEOUT_S = 60

# Folders a walk skips when git cannot say which files are the project's
_NOT_PROJECT_DIRS = frozenset(
    """
    .eggs .git .nox .tox .venv __pypackages__ node_modules site-packages venv
    """.split()
)
# ... and these, unless they are packages
_BUILD_DIRS = frozenset({"build", "dist"})


def python_files(root: Path) -> list[Path]:
    """The project's ``.py`` files under ``root``: those git tracks (so not a
    ``.venv`` or build output in the checkout, nor the files of a submodule, which is
    another project). Without git, outside a work tree, or under a folder git tracks
    nothing in, every ``.py`` file found by a walk that skips environments and build
    output."""
    try:
        listed = subprocess.run(
            ["git", "-C", str(root), "ls-files", "-z", "--", "*.py"],
            capture_output=True,
            check=True,
            timeout=_GIT_TIMEOUT_S,
            env={**os.environ, "LC_ALL": "C"},  # its errors in English
        )
    except (OSError, subprocess.SubprocessError) as error:
        stderr = getattr(error, "stderr", None) or b""
        if b"not a git" not in stderr.lower():
            # git itself failed (missing, dubious ownership...): say so
            warnings.warn(
                f"Could not list the files git tracks under {root} ({error!r}); "
                f"walking the folder instead."
            )
        return _walked_python_files(root)
    names = (os.fsdecode(name) for name in listed.stdout.split(b"\0") if name)
    paths = [root / name for name in names if (root / name).is_file()]
    return paths or _walked_python_files(root)


def _walked_python_files(root: Path) -> list[Path]:
    found = []
    for folder, subfolders, names in os.walk(root):
        folder = Path(folder)
        # Dropped from this list, a folder is not entered
        subfolders[:] = [
            name for name in subfolders if _is_of_the_project(folder / name)
        ]
        found += (folder / name for name in names if name.endswith(".py"))
    return sorted(found)


def _is_of_the_project(folder: Path) -> bool:
    # os.path.isfile and not Path.is_file, which may raise for a folder that is closed
    if folder.name in _BUILD_DIRS:
        return os.path.isfile(folder / "__init__.py")
    is_environment = os.path.isfile(folder / "pyvenv.cfg")
    return folder.name not in _NOT_PROJECT_DIRS and not is_environment


def file_error(path: Path, root: Path, error: object) -> str:
    """What went wrong with the file at ``path``, which is named from ``root``: errors are
    kept with the metrics, where the folders of the machine have no place.

    >>> root = Path("/home/me/project")
    >>> path = root / "pkg" / "a.py"
    >>> file_error(path, root, f"cannot read {str(path)!r}")
    "pkg/a.py: cannot read 'pkg/a.py'"
    """
    name = path.relative_to(root).as_posix()
    message = str(error)
    as_repr = repr(str(path))[1:-1]  # doubles the backslashes of a Windows path
    for written in (as_repr, str(path)):
        message = message.replace(written, name)
    return f"{name}: {message}"
