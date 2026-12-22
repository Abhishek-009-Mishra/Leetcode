class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        mp = {}

        for ch in s:
            mp[ch] = mp.get(ch, 0) + 1

        if len(mp) <= k:
            return 0

        freq = sorted(mp.values())

        remove = len(freq) - k
        ans = 0

        for i in range(remove):
            ans += freq[i]

        return ans