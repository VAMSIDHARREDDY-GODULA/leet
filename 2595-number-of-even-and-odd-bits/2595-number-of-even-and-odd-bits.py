class Solution:
    def evenOddBit(self, n: int) -> list[int]:
        e = o = 0
        x = bin(n)[2:]
        for j,i in enumerate(x[::-1]):
            if  int(i):
                if j%2: o+=1
                else: e+=1
        return [e,o]