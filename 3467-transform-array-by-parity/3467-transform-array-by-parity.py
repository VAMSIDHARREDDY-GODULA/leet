class Solution:
    def transformArray(self, nums: List[int]) -> List[int]:
        n = len(nums)
        l = [0]*n
        for i in nums:
            if i%2: 
                l[n-1] = 1
                n -= 1
        return l