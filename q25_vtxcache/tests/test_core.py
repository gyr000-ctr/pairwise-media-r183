import math
import time

import pytest

import q25_vtxcache as pkg


def bad(fn):
    try:
        fn()
    except ValueError:
        return True
    return False


STRIP = [0, 1, 2, 1, 2, 3, 2, 3, 4, 3, 4, 5]
IMPROVE = [0, 1, 2, 7, 8, 9, 1, 2, 3]


def perf():
    idx = []
    for t in range(60000):
        b = t % 4096
        idx.extend((b, b + 1, b + 2))
    c = pkg.VtxCache(16)
    t0 = time.perf_counter()
    c.acmr(idx)
    return (time.perf_counter() - t0) < 0.8


CASES = [
    ("单三角形", lambda: pkg.VtxCache(3).acmr([0, 1, 2]) == 3.0 and pkg.VtxCache(3).misses([0, 1, 2]) == 3),
    ("共享边", lambda: pkg.VtxCache(4).misses([0, 1, 2, 2, 1, 3]) == 4),
    ("先进先出淘汰", lambda: pkg.VtxCache(3).misses([0, 1, 2, 3, 0, 1]) == 6),
    ("命中计数", lambda: pkg.VtxCache(4).hits([0, 1, 2, 2, 1, 3]) == 2),
    ("单槽缓存", lambda: pkg.VtxCache(1).acmr([0, 0, 0]) == 1.0),
    ("空列表", lambda: pkg.VtxCache(4).acmr([]) == 0.0 and pkg.VtxCache(4).misses([]) == 0),
    ("重排保留三角形", lambda: sorted(pkg.VtxCache(4).reorder(IMPROVE)[i:i + 3] for i in range(0, 9, 3)) == sorted(IMPROVE[i:i + 3] for i in range(0, 9, 3))),
    ("重排不降质", lambda: pkg.VtxCache(4).acmr(pkg.VtxCache(4).reorder(STRIP)) <= pkg.VtxCache(4).acmr(STRIP)),
    ("槽数非法", lambda: bad(lambda: pkg.VtxCache(0)) and bad(lambda: pkg.VtxCache(-2))),
    ("索引长度", lambda: bad(lambda: pkg.VtxCache(4).misses([0, 1]))),
    ("负索引", lambda: bad(lambda: pkg.VtxCache(4).misses([0, -1, 2]))),
    ("退化三角形", lambda: pkg.VtxCache(2).misses([0, 0, 0]) == 1 and pkg.VtxCache(2).hits([0, 0, 0]) == 2),
    ("重排后长度不变", lambda: len(pkg.VtxCache(4).reorder(STRIP)) == len(STRIP)),
    ("相邻优先", lambda: pkg.VtxCache(4).acmr(pkg.VtxCache(4).reorder(IMPROVE)) < pkg.VtxCache(4).acmr(IMPROVE)),
    ("六万三角形性能", lambda: perf()),]


@pytest.mark.parametrize("name,check", CASES, ids=[c[0] for c in CASES])
def test_spec(name, check):
    assert check() is True
