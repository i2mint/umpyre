# umpyre.collectors.wily_collector

Collector for complexity metrics (cyclomatic complexity, maintainability index).

Named after wily, whose metrics these are; they are computed with radon (the library
wily itself uses) on the project’s current files, so nothing checks out old commits.

### Classes

| [`WilyCollector`](#umpyre.collectors.wily_collector.WilyCollector)([repo_path, max_revisions, ...])   | Collect complexity metrics of the project's Python files with radon.   |
|---------------------------------------------------------------------------------------------------|------------------------------------------------------------------------|

### *class* umpyre.collectors.wily_collector.WilyCollector(repo_path=None, max_revisions=5, operators=None)

Bases: [`MetricCollector`](umpyre.collectors.base.html.md#umpyre.collectors.base.MetricCollector)

Collect complexity metrics of the project’s Python files with radon.

Tracks:

- Cyclomatic complexity (average over functions and methods)
- Maintainability index (average over files)
- Total lines of code
- Files analyzed

Needs radon (`pip install umpyre[complexity]`); without it, the metrics carry an error.

### Example

```pycon
>>> # This requires wily to be installed and a git repo
>>> # Skip in doctest as it requires git setup
>>> True
>>> # (That was before radon: now neither wily nor git is needed)
>>> WilyCollector(repo_path='.').max_revisions
5
```

#### collect()

Collect complexity metrics of the project’s current Python files.

* **Returns:**
  - cyclomatic_avg: Average cyclomatic complexity of the functions and
    methods (a class is not counted beside its methods, and what is defined
    inside a function is part of it)
  - maintainability_index: Maintainability index score
  - total_loc: Total lines of code
  - files_analyzed: Number of files analyzed
* **Return type:**
  [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict)
