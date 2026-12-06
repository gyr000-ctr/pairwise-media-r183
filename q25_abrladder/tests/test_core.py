import math
import time

import pytest

import q25_abrladder as pkg


def bad(fn):
    try:
        fn()
    except ValueError:
        return True
    return False


def mk(rungs=(500, 1000, 2000)):
    return pkg.AbrLadder(list(rungs))


def warm():
    a = mk()
    a.observe(1000)
    a.pick(5000)
    a.observe(2000)
    return a


def drained():
    return warm().pick(0)


def counters():
    a = warm()
    a.pick(6000)
    a.pick(0)
    s = a.stats()
    return s["upgrades"], s["downgrades"]


def single():
    a = pkg.AbrLadder([800])
    a.observe(100)
    return [a.pick(9000) for _ in range(3)]


def tight():
    a = mk()
    a.observe(1000)
    a.pick(5000)
    a.observe(1500)
    return a.pick(9000)


CASES = [
    ("档位升序", lambda: pkg.AbrLadder([2000, 500, 1000]).rungs() == [500, 1000, 2000]),
    ("档位重复", lambda: bad(lambda: pkg.AbrLadder([500, 500]))),
    ("参数越界", lambda: bad(lambda: pkg.AbrLadder([500, 0])) and bad(lambda: pkg.AbrLadder([500], alpha=0)) and bad(lambda: pkg.AbrLadder([500], up_margin=0.9)) and bad(lambda: pkg.AbrLadder([500], need_buffer_ms=0))),
    ("无样本取最低档", lambda: mk().pick(5000) == 500),
    ("滑动平均", lambda: (lambda a: (a.observe(1000), a.observe(2000), a.stats()["ewma"])[2])(mk()) == 1500.0),
    ("按目标值选档", lambda: warm().pick(6000) == 1000),
    ("缓冲区不足不升档", lambda: warm().pick(4000) == 500),
    ("余量不足不升档", lambda: tight() == 500),
    ("缓冲区见底降档", lambda: drained() == 500),
    ("统计计数", lambda: counters() == (1, 1)),
    ("单档位", lambda: single() == [800, 800, 800]),
    ("按权重分摊", lambda: pkg.AbrLadder([500]).allocate(10, [1, 1, 1]) == [4, 3, 3] and pkg.AbrLadder([500]).allocate(10, [3, 1]) == [7, 3]),
    ("分摊守恒", lambda: all(sum(pkg.AbrLadder([500]).allocate(t, [2, 5, 3])) == t and min(pkg.AbrLadder([500]).allocate(t, [2, 5, 3])) >= 1 for t in (3, 7, 10, 101)) and pkg.AbrLadder([500]).allocate(10, [2, 5, 3]) == pkg.AbrLadder([500]).allocate(10, [2, 5, 3])),
    ("分摊非法", lambda: bad(lambda: pkg.AbrLadder([500]).allocate(2, [1, 1, 1])) and bad(lambda: pkg.AbrLadder([500]).allocate(10, [])) and bad(lambda: pkg.AbrLadder([500]).allocate(10, [1, 0]))),
    ("非法样本", lambda: bad(lambda: mk().observe(0)) and bad(lambda: mk().observe(float("nan"))) and bad(lambda: mk().pick(float("inf")))),]


@pytest.mark.parametrize("name,check", CASES, ids=[c[0] for c in CASES])
def test_spec(name, check):
    assert check() is True
