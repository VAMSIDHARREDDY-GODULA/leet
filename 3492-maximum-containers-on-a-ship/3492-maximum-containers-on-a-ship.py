class Solution:
    def maxContainers(self, n: int, w: int, m: int) -> int:
        return min(n*n,m//w)