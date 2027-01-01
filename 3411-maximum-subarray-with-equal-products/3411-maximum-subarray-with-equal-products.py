class Solution:
    def maxLength(self, a: List[int]) -> int:
        return max(j-i for i,j in combinations(range(len(a)+1),2) 
            if prod(q:=a[i:j])==lcm(*q)*gcd(*q))