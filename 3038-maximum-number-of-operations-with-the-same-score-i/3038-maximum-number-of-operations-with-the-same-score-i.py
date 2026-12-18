class Solution:
    def maxOperations(self, nums: List[int]) -> int:
        t, x = nums[0]+nums[1], 1
        for i in range(3,len(nums),2):
            if nums[i]+nums[i-1]==t: x+=1
            else: break
        return x