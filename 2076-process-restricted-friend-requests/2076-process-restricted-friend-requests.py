class Solution:
    def friendRequests(self, n: int, restrictions: list[list[int]], requests: list[list[int]]) -> list[bool]:
        class dsu:
            def __init__(self,n,restrictions):
                self.parent=[i for i in range(n)]
                self.size=[1 for _ in range(n)]
                self.restrictions=restrictions
            
            def find(self,u):
                if self.parent[u]==u:
                    return u
                self.parent[u]=self.find(self.parent[u])
                return self.parent[u]
            
            def union(self,u,v):
                pu=self.find(u)
                pv=self.find(v)
                
                for a,b in self.restrictions:
                    pa=self.find(a)
                    pb=self.find(b)
                    if (pa==pu and pb==pv) or (pa==pv and pb==pu):
                        return False

                if pu==pv:
                    return True
                
                if self.size[pu]>=self.size[pv]:
                    self.parent[pv]=pu
                    self.size[pu]+=self.size[pv]
                else:
                    self.parent[pu]=pv
                    self.size[pv]+=self.size[pu]
                
                return True
            
        curr=dsu(n,restrictions)
        ans=[]
        for u,v in requests:
            ans.append(curr.union(u,v))
        
        return ans
            
            

        