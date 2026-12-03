class Solution:
    def isCircularSentence(self, s: str) -> bool:
        if s[0]!=s[-1]: return 1==2
        s = s.split(' ')
        for i in range(1,len(s)):
            if s[i-1][-1]!=s[i][0]: return 1==2
        return 1==1