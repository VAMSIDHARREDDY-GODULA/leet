class Solution:
    def minimumAverage(self, nums: List[int]) -> float:
        c = float('inf')
        nums.sort()
        print(nums)
        for i in range(len(nums)//2):
            x = (nums[i]+nums[-(i+1)])/2
            if x<c: c=x
        return c