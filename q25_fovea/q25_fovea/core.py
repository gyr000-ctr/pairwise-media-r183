"""注视点分块优先级（初始未实现，仅标准库）。"""


class Fovea:
    """注视点分块优先级"""

    def __init__(self, cols, rows, budget, falloff=1.0):
        """构造"""
        raise NotImplementedError

    def weights(self, gx, gy):
        """分块权重表"""
        raise NotImplementedError

    def select(self, gx, gy):
        """取前 K 块"""
        raise NotImplementedError

    def coverage(self, gx, gy, selected):
        """权重覆盖率"""
        raise NotImplementedError

    def plan(self, gazes, max_swap=1):
        """限步轨迹"""
        raise NotImplementedError
