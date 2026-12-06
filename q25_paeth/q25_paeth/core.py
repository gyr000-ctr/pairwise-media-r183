"""PNG 行滤波预测器（初始未实现，仅标准库）。"""


def paeth(a, b, c):
    """Paeth 预测值"""
    raise NotImplementedError


def filter(row, prev, ftype):
    """行滤波"""
    raise NotImplementedError


def unfilter(raw, prev, ftype):
    """行还原"""
    raise NotImplementedError


def best(row, prev):
    """选最优滤波"""
    raise NotImplementedError


def encode_image(rows):
    """整幅整流"""
    raise NotImplementedError


def decode_image(types, rows):
    """按类型序列还原"""
    raise NotImplementedError
