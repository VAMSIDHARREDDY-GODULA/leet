class Solution:
    def smallestNumber(self, n: int, k: int) -> int:
        while True:
            t = 1
            for i in str(n): t*=int(i)
            if not t%k: return n
            n += 1