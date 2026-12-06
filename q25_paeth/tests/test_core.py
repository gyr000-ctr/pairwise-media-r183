import math
import time

import pytest

import q25_paeth as pkg


def bad(fn):
    try:
        fn()
    except ValueError:
        return True
    return False


ROW = [10, 20, 30, 40]
PREV = [1, 5, 9, 13]


def score(row, prev, f):
    return sum(min(v, 256 - v) for v in pkg.filter(row, prev, f))


CASES = [
    ("预测值取左", lambda: pkg.paeth(1, 2, 3) == 1),
    ("预测值取左上", lambda: pkg.paeth(10, 2, 5) == 5),
    ("不滤波", lambda: pkg.filter(ROW, PREV, 0) == ROW),
    ("左差分", lambda: pkg.filter([10, 20, 30], None, 1) == [10, 10, 10]),
    ("上差分", lambda: pkg.filter([10, 20], [1, 5], 2) == [9, 15]),
    ("平均差分", lambda: pkg.filter([10, 20], [0, 4], 3) == [10, 13]),
    ("Paeth 差分", lambda: pkg.filter([10, 20], [1, 5], 4) == [(10 - pkg.paeth(0, 1, 0)) & 0xFF, (20 - pkg.paeth(10, 5, 1)) & 0xFF]),
    ("环绕 256", lambda: pkg.filter([0], [5], 2) == [251]),
    ("还原往返", lambda: all(pkg.unfilter(pkg.filter(ROW, PREV, f), PREV, f) == ROW for f in range(5))),
    ("非法滤波类型", lambda: bad(lambda: pkg.filter(ROW, PREV, 5)) and bad(lambda: pkg.unfilter(ROW, PREV, -1))),
    ("字节越界", lambda: bad(lambda: pkg.filter([256], None, 0)) and bad(lambda: pkg.filter([-1], None, 0))),
    ("选最优滤波", lambda: pkg.best(ROW, PREV)[0] == min(range(5), key=lambda f: score(ROW, PREV, f)) and pkg.best([0, 0, 0], [0, 0, 0]) == (0, 0)),
    ("整幅整流往返", lambda: (lambda img: (lambda t, rows: pkg.decode_image(t, rows) == img)(*pkg.encode_image(img)))([[10, 20, 30], [10, 20, 30], [250, 3, 7]])),
    ("整流类型序列", lambda: len(pkg.encode_image([[5, 5], [5, 5]])[0]) == 2 and pkg.encode_image([[0, 0], [0, 0]])[0] == [0, 0]),
    ("整流非法", lambda: bad(lambda: pkg.decode_image([0], [[1, 2], [3, 4]])) and bad(lambda: pkg.decode_image([5], [[1, 2]]))),]


@pytest.mark.parametrize("name,check", CASES, ids=[c[0] for c in CASES])
def test_spec(name, check):
    assert check() is True
