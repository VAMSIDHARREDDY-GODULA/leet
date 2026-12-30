class Solution:
    def hasSpecialSubstring(self, s: str, k: int) -> bool:
        c = 1
        for i in range(len(s)-1):
            if s[i]==s[i+1]:
                c += 1
            else:
                if c==k: return 1==1
                c = 1
        return c==k