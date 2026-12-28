"""What the averages count, and what the errors of a file say."""

import pytest

from umpyre.collectors.umpyre_collector import UmpyreCollector
from umpyre.collectors.wily_collector import WilyCollector

CLASS_AND_FUNCTION = '''
def branchy(x):
    if x > 0:
        return 1
    elif x < 0:
        return -1
    return 0


class Greeter:
    """Two methods, of complexity 1 and 3."""

    def hello(self):
        return "hello"

    def choose(self, x):
        return x and (self.hello() if x > 1 else x)
'''


def _project(root, **files):
    (root / "pkg").mkdir()
    for name, content in files.items():
        (root / "pkg" / f"{name}.py").write_bytes(
            content if isinstance(content, bytes) else content.encode()
        )
    return str(root)


def test_cyclomatic_avg_counts_each_method_once_and_no_class(tmp_path):
    pytest.importorskip("radon")
    metrics = WilyCollector(_project(tmp_path, m=CLASS_AND_FUNCTION)).collect()
    assert metrics["cyclomatic_avg"] == pytest.approx((3 + 1 + 3) / 3)


def test_a_file_of_classes_without_methods_has_no_complexity_to_average(tmp_path):
    pytest.importorskip("radon")
    root = _project(tmp_path, m="class Empty:\n    x = 1\n")
    metrics = WilyCollector(root).collect()
    assert (metrics["cyclomatic_avg"], metrics["files_analyzed"]) == (0.0, 1)


@pytest.mark.parametrize(
    "code",
    [
        CLASS_AND_FUNCTION,
        "",
        "# a\nx = 1\n",
        # 100 * comments / lines and comments / lines * 100 differ here, in the last digit
        "# a\ndef f(a, b):\n    return a + b\n" + "x = 1 + 2\n" * 10,
    ],
)
def test_the_maintainability_index_is_that_of_radon(tmp_path, code):
    mi_visit = pytest.importorskip("radon.metrics").mi_visit
    metrics = WilyCollector(_project(tmp_path, m=code)).collect()
    assert metrics["maintainability_index"] == mi_visit(code, multi=True)


UNREADABLE = {
    "cookie": b"# -*- coding: no-such-codec -*-\n",
    "syntax": b"def f(:\n",
    "latin": b"x = '\xe9'\n",
}


@pytest.mark.parametrize("collector", [WilyCollector, UmpyreCollector])
def test_errors_name_files_from_the_root_of_the_project(tmp_path, collector):
    if collector is WilyCollector:
        pytest.importorskip("radon")
    metrics = collector(_project(tmp_path, **UNREADABLE)).collect()
    assert metrics["total_errors"] == len(metrics["errors"]) >= 2
    for error in metrics["errors"]:
        assert error.startswith("pkg/"), error
        assert str(tmp_path) not in error and repr(str(tmp_path))[1:-1] not in error
