class Solution:
    def numberOfPoints(self, nums: List[List[int]]) -> int:
        x = []
        for i, j in nums:
            x.extend(range(i,j+1))
        return len(set(x))