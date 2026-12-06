"""快照插值缓冲（初始未实现，仅标准库）。"""


class SnapshotInterp:
    """快照插值缓冲"""

    def __init__(self, max_extrap=0.1):
        """构造"""
        raise NotImplementedError

    def push(self, t, pos):
        """存入样本"""
        raise NotImplementedError

    def sample(self, t):
        """按时刻采样"""
        raise NotImplementedError

    def sample_many(self, ts):
        """批量采样"""
        raise NotImplementedError

    def size(self):
        """样本数"""
        raise NotImplementedError

    def clear(self):
        """清空"""
        raise NotImplementedError

    def prune(self, keep):
        """保留最近若干"""
        raise NotImplementedError
