try:
    from pybloom_live import ScalableBloomFilter
except Exception:
    ScalableBloomFilter = None

class Deduper:
    def __init__(self):
        if ScalableBloomFilter is not None:
            self.bloom = ScalableBloomFilter(mode=ScalableBloomFilter.SMALL_SET_GROWTH)
        else:
            self.bloom = set()
    def seen(self, tid: str) -> bool:
        if isinstance(self.bloom, set):
            if tid in self.bloom:
                return True
            self.bloom.add(tid)
            return False
        else:
            if tid in self.bloom:
                return True
            self.bloom.add(tid)
            return False
