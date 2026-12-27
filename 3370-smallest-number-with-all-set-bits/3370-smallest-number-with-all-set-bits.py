class Solution:
    def smallestNumber(self, n: int) -> int:
        x = len(bin(n)[2:])
        return int('1'*x,2)