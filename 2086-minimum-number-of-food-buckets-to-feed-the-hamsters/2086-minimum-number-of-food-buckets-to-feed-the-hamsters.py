class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        s = hamsters
        if s == "H" or "HHH" in s or s.startswith("HH") or s.endswith("HH"):
            return -1
        return s.count("H") - s.count("H.H")