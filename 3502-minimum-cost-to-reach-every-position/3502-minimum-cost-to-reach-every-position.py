class Solution:
    def minCosts(self, c: List[int]) -> List[int]:
        if min(c)==c[0]: return [c[0]]*len(c)
        i = 1
        while i<len(c):
            if c[i]>c[i-1]: c[i]=c[i-1]
            i += 1
        return c