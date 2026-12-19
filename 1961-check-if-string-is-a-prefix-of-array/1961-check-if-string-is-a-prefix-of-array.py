class Solution:
    def isPrefixString(self, s: str, a: list[str]) -> bool:
        return s in accumulate(a)