class Solution:
    def secondHighest(self, s: str) -> int:
        a = b = -1
        for i in '9876543210':
            if i in s:
                a, b = b, int(i)
            if a!=-1: return b
        return a