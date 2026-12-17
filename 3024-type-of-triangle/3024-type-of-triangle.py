class Solution:
    def triangleType(self, nums: List[int]) -> str:
        nums.sort()
        if nums[0]+nums[1]<=nums[2]: return 'none'
        l = ['equilateral', 'scalene', 'isosceles']
        if len(set(nums))==1: return l[0]
        elif len(set(nums))==2: return l[2]
        return l[1]