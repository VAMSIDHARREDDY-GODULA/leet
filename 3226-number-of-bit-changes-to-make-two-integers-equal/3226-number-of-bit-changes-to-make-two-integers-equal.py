class Solution:
    def minChanges(self, n: int, k: int) -> int:
        if n==k: return 0
        if n<k: return -1
        x, y = bin(n)[2:][::-1], bin(k)[2:][::-1]
        l = t = 0
        m = max(len(x),len(y))
        print(x,y)
        for i,j in zip(x,y):
            if i!=j:
                if j=='1': return -1
                t+=1
            l += 1
        n = 0
        if len(x)==m and '0' in x[l:]: n=x[l:].count('0')
        if len(y)==m and '0' in y[l:]: n=y[l:].count('0')
        return t+(m-n-l)