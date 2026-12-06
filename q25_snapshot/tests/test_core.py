import math
import time

import pytest

import q25_snapshot as pkg


def bad(fn):
    try:
        fn()
    except ValueError:
        return True
    return False


def one():
    s = pkg.SnapshotInterp()
    s.push(1.0, (5.0, 5.0))
    return s


def two():
    s = pkg.SnapshotInterp()
    s.push(0.0, (0.0, 0.0))
    s.push(1.0, (10.0, 10.0))
    return s


def cleared():
    s = two()
    s.clear()
    return s


def perf():
    s = pkg.SnapshotInterp(0.05)
    t0 = time.perf_counter()
    for i in range(100000):
        s.push(i * 0.01, (float(i), 0.0))
        s.sample(i * 0.01 - 0.005)
    return (time.perf_counter() - t0) < 0.6


CASES = [
    ("单样本恒定", lambda: one().sample(0.0) == (5.0, 5.0) and one().sample(9.9) == (5.0, 5.0)),
    ("命中样本点", lambda: two().sample(1.0) == (10.0, 10.0)),
    ("中点插值", lambda: two().sample(0.5) == (5.0, 5.0)),
    ("早于首样本", lambda: two().sample(-3.0) == (0.0, 0.0)),
    ("短距离外推", lambda: two().sample(1.05) == (10.5, 10.5)),
    ("外推钳住", lambda: two().sample(9.0) == (11.0, 11.0)),
    ("零外推", lambda: (lambda s: (s.push(0.0, (0.0,)), s.push(1.0, (1.0,)), s.sample(2.0)))(pkg.SnapshotInterp(0.0))[2] == (1.0,)),
    ("清空", lambda: cleared().size() == 0 and bad(lambda: cleared().sample(0.5))),
    ("乱序到达", lambda: (lambda s: (s.push(1.0, (10.0,)), s.push(0.0, (0.0,)), s.sample(0.5)))(pkg.SnapshotInterp())[2] == (5.0,)),
    ("重复时间", lambda: bad(lambda: two().push(1.0, (1.0,)))),
    ("批量查询", lambda: (lambda s: (s.sample_many([0.5, 1.0]), s.size()))(two()) == ([(5.0, 5.0), (10.0, 10.0)], 2)),
    ("维度变化", lambda: bad(lambda: two().push(2.0, (1.0, 2.0, 3.0)))),
    ("非法参数", lambda: bad(lambda: pkg.SnapshotInterp(-0.1)) and bad(lambda: pkg.SnapshotInterp(float("inf")))),
    ("裁剪", lambda: (lambda s: (s.prune(1), s.size(), s.sample(0.0)))(two()) == (1, 1, (10.0, 10.0)) and bad(lambda: two().prune(-1))),
    ("二十万次性能", lambda: perf()),]


@pytest.mark.parametrize("name,check", CASES, ids=[c[0] for c in CASES])
def test_spec(name, check):
    assert check() is True
