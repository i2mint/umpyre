"""The Python files of a project, and what to say of one that cannot be read."""

import os
import subprocess
import warnings
from pathlib import Path

# Seconds to wait for ``git ls-files``
_GIT_TIMEOUT_S = 60

# Folders a walk skips when git cannot say which files are the project's
_NOT_PROJECT_DIRS = frozenset(
    {".venv", "venv", "site-packages", "node_modules", "build", "dist", ".git", ".tox"}
)


def python_files(root: Path) -> list[Path]:
    """The project's ``.py`` files under ``root``: those git tracks (so not a
    ``.venv`` or build output in the checkout). Without git, outside a work tree, or
    under a folder git tracks nothing in, every ``.py`` file found by a walk that
    skips environments and build output."""
    try:
        listed = subprocess.run(
            ["git", "-C", str(root), "ls-files", "-z", "--", "*.py"],
            capture_output=True,
            check=True,
            timeout=_GIT_TIMEOUT_S,
        )
    except (OSError, subprocess.SubprocessError) as error:
        if not isinstance(error, subprocess.CalledProcessError) or b"not a git" not in (
            error.stderr or b""
        ):  # git itself failed (missing, dubious ownership...): say so
            warnings.warn(
                f"Could not list the files git tracks under {root} ({error!r}); "
                f"walking the folder instead."
            )
        return _walked_python_files(root)
    names = (os.fsdecode(name) for name in listed.stdout.split(b"\0") if name)
    paths = [root / name for name in names if (root / name).is_file()]
    return paths or _walked_python_files(root)


def _walked_python_files(root: Path) -> list[Path]:
    return sorted(
        path
        for path in root.rglob("*.py")
        if not _NOT_PROJECT_DIRS.intersection(path.relative_to(root).parts[:-1])
    )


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
