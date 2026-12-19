class Solution:
    def sumOfTheDigitsOfHarshadNumber(self, x: int) -> int:
        n, t = x, 0
        while n:
            t += n%10
            n //= 10
        return -1 if x%t else t        