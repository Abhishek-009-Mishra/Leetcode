class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: List[List[str]]) -> bool:
        p = {}
        for a, b in mappings:
            p.setdefault(a, set()).add(b)
        n = len(sub)
        for i in range(len(s) - n + 1):
            for j in range(n):
                x, y = sub[j], s[i + j]
                if x != y and y not in p.get(x, ()):
                    break
            else:
                return True
        return False