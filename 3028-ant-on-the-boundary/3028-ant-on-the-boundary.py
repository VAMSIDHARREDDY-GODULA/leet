class Solution:
    def returnToBoundaryCount(self, nums: List[int]) -> int:
        n = p = 0
        for i in nums:
            n += i
            if n==0: p+=1
        return p