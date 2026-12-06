import math
import time

import pytest

import q25_fovea as pkg


def bad(fn):
    try:
        fn()
    except ValueError:
        return True
    return False


GRID2 = lambda: pkg.Fovea(2, 2, 4)
GRID4 = lambda: pkg.Fovea(4, 4, 3)


CASES = [
    ("权重表长度", lambda: len(GRID4().weights(0.5, 0.5)) == 16),
    ("块中心权重为一", lambda: GRID2().weights(0.25, 0.25)[0] == 1.0),
    ("对称布局按索引", lambda: GRID2().select(0.5, 0.5) == [0, 1, 2, 3]),
    ("张数上限", lambda: len(GRID4().select(0.1, 0.9)) == 3),
    ("按权重降序", lambda: (lambda w, s: [w[i] for i in s] == sorted((w[i] for i in s), reverse=True))(GRID4().weights(0.1, 0.9), GRID4().select(0.1, 0.9))),
    ("轨迹长度", lambda: len(GRID4().plan([(0.1, 0.1), (0.9, 0.9), (0.5, 0.5)])) == 3),
    ("轨迹限步", lambda: (lambda p: all(len(set(p[i]) ^ set(p[i + 1])) <= 4 for i in range(len(p) - 1)))(GRID4().plan([(0.0, 0.0), (1.0, 1.0), (1.0, 0.0), (0.0, 1.0)], 2))),
    ("轨迹收敛", lambda: (lambda p: sorted(p[-1]) == sorted(GRID4().select(0.9, 0.9)))(pkg.Fovea(4, 4, 3).plan([(0.1, 0.1)] + [(0.9, 0.9)] * 6, 1))),
    ("轨迹非法", lambda: bad(lambda: GRID4().plan([])) and bad(lambda: GRID4().plan([(0.5, 0.5)], -1))),
    ("无重复索引", lambda: len(set(GRID4().select(0.5, 0.2))) == len(GRID4().select(0.5, 0.2))),
    ("预算越界", lambda: bad(lambda: pkg.Fovea(2, 2, 0)) and bad(lambda: pkg.Fovea(2, 2, 5))),
    ("块数非法", lambda: bad(lambda: pkg.Fovea(0, 2, 1)) and bad(lambda: pkg.Fovea(2, 2, 1, 0))),
    ("注视点越界", lambda: bad(lambda: GRID4().weights(-0.1, 0.5)) and bad(lambda: GRID4().weights(0.5, 1.2))),
    ("全选覆盖率", lambda: GRID2().coverage(0.5, 0.5, [0, 1, 2, 3]) == 1.0),
    ("中心覆盖率", lambda: (lambda c: 0.0 < c < 1.0)(GRID4().coverage(0.5, 0.5, [5]))),]


@pytest.mark.parametrize("name,check", CASES, ids=[c[0] for c in CASES])
def test_spec(name, check):
    assert check() is True
