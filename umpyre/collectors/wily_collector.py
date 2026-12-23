"""Collector for complexity metrics (cyclomatic complexity, maintainability index).

Named after wily, whose metrics these are; they are computed with radon (the library
wily itself uses) on the project's current files, so nothing checks out old commits.
"""

import os
import tokenize
from pathlib import Path
from statistics import mean
from typing import Optional

from umpyre.collectors.base import MetricCollector, registry
from umpyre.collectors.umpyre_collector import _python_files


class WilyCollector(MetricCollector):
    """
    Collect complexity metrics of the project's Python files with radon.

    Tracks:
    - Cyclomatic complexity (average over functions, methods and classes)
    - Maintainability index (average over files)
    - Total lines of code
    - Files analyzed

    Needs radon (``pip install radon``); without it, the metrics carry an error.

    Example:
        >>> # This requires wily to be installed and a git repo
        >>> # Skip in doctest as it requires git setup
        >>> True  # doctest: +SKIP
        >>> # (That was before radon: now neither wily nor git is needed)
        >>> WilyCollector(repo_path='.').max_revisions
        5
    """

    def __init__(
        self,
        repo_path: Optional[str] = None,
        max_revisions: int = 5,
        operators: Optional[list[str]] = None,
    ):
        """
        Initialize collector.

        Args:
            repo_path: Path to the project (defaults to current directory)
            max_revisions: Kept for configuration compatibility; the metrics are
                those of the current files, so it is not used.
            operators: Kept for configuration compatibility (defaults to
                ['cyclomatic', 'maintainability']); both metrics are always computed.
        """
        super().__init__()
        self.repo_path = repo_path or os.getcwd()
        self.max_revisions = max_revisions
        self.operators = operators or ["cyclomatic", "maintainability"]

    def collect(self) -> dict:
        """
        Collect complexity metrics of the project's current Python files.

        Returns:
            Dictionary with:
            - cyclomatic_avg: Average cyclomatic complexity
            - maintainability_index: Maintainability index score
            - total_loc: Total lines of code
            - files_analyzed: Number of files analyzed
        """
        try:
            from radon.complexity import cc_visit
            from radon.metrics import mi_visit
            from radon.raw import analyze
        except ImportError:
            return self._empty_metrics(error="radon not installed (pip install radon)")

        complexities, maintainabilities, loc, files, errors = [], [], 0, 0, []
        for path in _python_files(Path(self.repo_path)):
            try:
                with tokenize.open(path) as file:  # honours a BOM or coding cookie
                    code = file.read()
                blocks = cc_visit(code)
                maintainability = mi_visit(code, multi=True)
                lines = analyze(code).loc
            except Exception as error:  # a file radon cannot parse
                errors.append(f"{path.name}: {error}")
                continue
            complexities.extend(block.complexity for block in blocks)
            maintainabilities.append(maintainability)
            loc += lines
            files += 1

        metrics = {
            "cyclomatic_avg": float(mean(complexities)) if complexities else 0.0,
            "maintainability_index": (
                float(mean(maintainabilities)) if maintainabilities else 0.0
            ),
            "total_loc": loc,
            "files_analyzed": files,
        }
        if errors:  # as UmpyreCollector reports them
            metrics["errors"] = errors[:10]
            metrics["total_errors"] = len(errors)
        return metrics

    @staticmethod
    def _empty_metrics(error: Optional[str] = None) -> dict:
        """Return empty metrics."""
        metrics = {
            "cyclomatic_avg": 0.0,
            "maintainability_index": 0.0,
            "total_loc": 0,
            "files_analyzed": 0,
        }
        if error:
            metrics["error"] = error
        return metrics


# Register collector
registry.register("wily", WilyCollector)
