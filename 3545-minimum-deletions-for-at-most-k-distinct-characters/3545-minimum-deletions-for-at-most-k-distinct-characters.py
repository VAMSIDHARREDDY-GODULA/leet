class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        d = []
        for i in set(s):
            d.append(s.count(i))
        d.sort()
        return sum(d[:-k])