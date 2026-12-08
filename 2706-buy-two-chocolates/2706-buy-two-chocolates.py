class Solution:
    def buyChoco(self, p: List[int], m: int) -> int:
        p.sort()
        return m if m<p[0]+p[1] else m-p[0]-p[1]