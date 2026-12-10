class Solution:
    def accountBalanceAfterPurchase(self, p: int) -> int:
        x = p%10
        x = 10-x if 4<x else -x
        p += x
        return 100-p