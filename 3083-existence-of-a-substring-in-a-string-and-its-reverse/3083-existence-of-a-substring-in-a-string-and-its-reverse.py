class Solution:
    def isSubstringPresent(self, s: str) -> bool:
        z = s[::-1]
        for i in range(len(s)-1):
            if s[i]+s[i+1] in z: return 1==1
        return 1==2