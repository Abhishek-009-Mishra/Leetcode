class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        # Pairwise and triple intersections of the normal subgroups (ideals) aZ, bZ, cZ
        ab = math.lcm(a, b)
        ac = math.lcm(a, c)
        bc = math.lcm(b, c)
        period = math.lcm(ab, c)  # L = lcm(a, b, c)

        # Inclusion-exclusion count F(x) of ugly numbers in [1, x]
        def count_ugly(x: int) -> int:
            return (
                x // a
                + x // b
                + x // c
                - x // ab
                - x // ac
                - x // bc
                + x // period
            )

        # Number of ugly numbers inside one full period [1, L]
        ugly_per_period = count_ugly(period)

        # Quotient-remainder decomposition: n - 1 = q * K + r
        full_periods, remainder_rank = divmod(n - 1, ugly_per_period)
        target_in_period = remainder_rank + 1

        # Binary search for u_{r+1} = min { m in [1, L] : F(m) >= r + 1 }
        left = 1
        right = min(period, 2_000_000_000)

        while left < right:
            mid = (left + right) // 2
            if count_ugly(mid) >= target_in_period:
                right = mid
            else:
                left = mid + 1

        return full_periods * period + left        