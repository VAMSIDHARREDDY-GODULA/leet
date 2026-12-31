class Solution:
    def findCenter(self, e: list[list[int]]) -> int:
        return e[0][0] if e[0][0] in e[1] else e[0][1]