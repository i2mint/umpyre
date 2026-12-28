# umpyre.collectors.python_files

The Python files of a project, and what to say of one that cannot be read.

### Functions

| [`file_error`](#umpyre.collectors.python_files.file_error)(path, root, error)   | What went wrong with the file at `path`, which is named from `root`: errors are kept with the metrics, where the folders of the machine have no place.               |
|----------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| [`python_files`](#umpyre.collectors.python_files.python_files)(root)              | The project's `.py` files under `root`: those git tracks (so not a `.venv` or build output in the checkout, nor the files of a submodule, which is another project). |

### umpyre.collectors.python_files.file_error(path, root, error)

What went wrong with the file at `path`, which is named from `root`: errors are
kept with the metrics, where the folders of the machine have no place.

```pycon
>>> root = Path("/home/me/project")
>>> path = root / "pkg" / "a.py"
>>> file_error(path, root, f"cannot read {str(path)!r}")
"pkg/a.py: cannot read 'pkg/a.py'"
```

* **Return type:**
  [`str`](https://docs.python.org/3/builtins/stdtypes.html#str)

### umpyre.collectors.python_files.python_files(root)

The project’s `.py` files under `root`: those git tracks (so not a
`.venv` or build output in the checkout, nor the files of a submodule, which is
another project). Without git, outside a work tree, or under a folder git tracks
nothing in, every `.py` file found by a walk that skips environments and build
output.

* **Return type:**
  [`list`](https://docs.python.org/3/builtins/stdtypes.html#list)[[`Path`](https://docs.python.org/3/library/pathlib.html#pathlib.Path)]
