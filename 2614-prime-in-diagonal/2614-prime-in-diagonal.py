class Solution:
    def diagonalPrime(self, nums: List[List[int]]) -> int:
        def fun(n):
            if n<2: return 0
            for i in range(2,int(n**0.5)+1):
                if not n%i: return 0
            return 1
        n, b = len(nums), 0
        for i in range(n):
            x = nums[i][i]
            y = nums[i][n-i-1]
            if x>b and fun(x): b=x
            if y>b and fun(y): b=y
        return b