class Solution:
    def vowelStrings(self, w: list[str], left: int, right: int) -> int:
        z = 'aeiou'
        return sum(1 for i in range(left, right+1) if w[i][0] in z and w[i][-1] in z)