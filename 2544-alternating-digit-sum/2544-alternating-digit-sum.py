class Solution:
    def alternateDigitSum(self, n: int) -> int:
        s = str(n)
        a = 0
        for i, j in enumerate(s):
            a = a-int(j) if i%2 else a+int(j)
        return a