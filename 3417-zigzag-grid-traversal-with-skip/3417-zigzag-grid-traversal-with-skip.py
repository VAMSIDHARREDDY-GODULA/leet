class Solution:
    def zigzagTraversal(self, g: List[List[int]]) -> List[int]:
        c = []
        for i, j in enumerate(g):
            c.extend(j[::-1] if i%2 else j)
        return c[::2]