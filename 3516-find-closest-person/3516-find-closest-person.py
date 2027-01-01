class Solution:
    def findClosest(self, x: int, y: int, z: int) -> int:
        l1 = abs(z-x)
        l2 = abs(z-y)
        return 1 if l1<l2 else 2 if l1!=l2 else 0