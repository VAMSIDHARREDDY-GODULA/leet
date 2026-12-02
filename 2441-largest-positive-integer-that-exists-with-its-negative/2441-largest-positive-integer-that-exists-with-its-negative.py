class Solution:
    def findMaxK(self, nums: list[int]) -> int:
        nums.sort()
        for i in nums:
            if i>0: break
            elif abs(i) in nums: return abs(i) 
        return -1