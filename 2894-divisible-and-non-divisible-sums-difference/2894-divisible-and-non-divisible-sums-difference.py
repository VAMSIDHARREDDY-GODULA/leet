class Solution:
    def differenceOfSums(self, n: int, m: int) -> int:
        t = (n*(n+1))//2
        c = n//m
        b = m*c*(c+1)//2
        return t-b-b