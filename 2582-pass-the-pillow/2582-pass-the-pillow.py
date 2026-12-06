class Solution:
    def passThePillow(self, n: int, time: int) -> int:
        t = list(range(1,n+1))+list(range(n-1,0,-1))
        while len(t)-1<time:
            t += t[1:]
        return t[time]