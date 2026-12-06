"""顶点缓存命中与重排（初始未实现，仅标准库）。"""


class VtxCache:
    """顶点缓存命中与重排"""

    def __init__(self, size):
        """构造：槽数"""
        raise NotImplementedError

    def misses(self, indices):
        """未命中顶点数"""
        raise NotImplementedError

    def hits(self, indices):
        """命中顶点数"""
        raise NotImplementedError

    def acmr(self, indices):
        """每三角形未命中数"""
        raise NotImplementedError

    def reorder(self, indices):
        """贪心重排"""
        raise NotImplementedError
