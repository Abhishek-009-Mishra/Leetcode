class Solution:
    def appealSum(self, s: str) -> int:
        n=len(s)
        # first idea 
        # its monotonic stack 
        # but we have to see every subset with the eye of an element

        # idea of building to things left and right
        # first left occurance of everything
        seen={}
        left=[-1 for _ in range(n)]
        for i in range(n):
            if s[i] in seen:
                left[i]=seen[s[i]]
            seen[s[i]]=i
        # right side we extend as much as possible doesnt matters

        right=[n-i for i in range(n)]

        ans=0
        for i in range(n):
            if left[i]==-1:
                ans+=(i+1)*(right[i])
            else:
                ans+=(i-left[i])*right[i]
            
        return ans
        


        