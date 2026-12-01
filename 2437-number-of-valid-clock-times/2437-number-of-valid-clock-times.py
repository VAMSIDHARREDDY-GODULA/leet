class Solution:
    def countTime(self, time: str) -> int:
        x = y = 1
        if time[:2]=='??': x=24
        elif time[0]=='?': x=3 if int(time[1])<4 else 2
        elif time[1]=='?': x=10 if int(time[0])<2 else 4
        if time[3:]=='??': y=60
        elif time[3]=='?': y=6
        elif time[4]=='?': y=10
        return x*y