class Solution:
    def satisfiesConditions(self, g: List[List[int]]) -> bool:
        for j in range(len(g[0])-1):
            if g[0][j]==g[0][j+1]: return 1==2
        for i in g[1:]:
            if i!=g[0]: return 1==2
        return 1==1