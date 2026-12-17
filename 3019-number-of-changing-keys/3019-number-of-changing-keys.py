class Solution:
    def countKeyChanges(self, s: str) -> int:
        c = 0
        for i,j in enumerate(s[1:]):
            if s[i].lower()!=j.lower(): c+=1
        return c