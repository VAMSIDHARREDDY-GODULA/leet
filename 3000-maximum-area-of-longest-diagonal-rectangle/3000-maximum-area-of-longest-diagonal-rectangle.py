class Solution:
    def areaOfMaxDiagonal(self, d: List[List[int]]) -> int:
        x = y = 0
        for i,j in d:
            t = sqrt(i*i+j*j)
            if t>x:
                x = t
                y = i*j
            elif t==x: y=max(y, i*j)
        return y