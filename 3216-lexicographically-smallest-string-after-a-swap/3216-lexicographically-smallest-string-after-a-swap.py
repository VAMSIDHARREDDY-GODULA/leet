class Solution:
    def getSmallestString(self, s: str) -> str:
        i = 0
        s = list(s)
        while i<len(s)-1:
            if s[i]>s[i+1] and int(s[i])%2==int(s[i+1])%2:
                s[i], s[i+1] = s[i+1], s[i]
                break
            i += 1
        return ''.join(s)