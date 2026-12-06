"""带迟滞的码率选档（初始未实现，仅标准库）。"""


class AbrLadder:
    """带迟滞的码率选档"""

    def __init__(self, rungs_kbps, alpha=0.5, up_margin=1.3, need_buffer_ms=5000):
        """构造"""
        raise NotImplementedError

    def rungs(self):
        """档位列表"""
        raise NotImplementedError

    def observe(self, kbps):
        """喂带宽样本"""
        raise NotImplementedError

    def pick(self, buffer_ms):
        """选当前档"""
        raise NotImplementedError

    def stats(self):
        """统计"""
        raise NotImplementedError

    def allocate(self, total_kbps, weights):
        """多路带宽分摊"""
        raise NotImplementedError
