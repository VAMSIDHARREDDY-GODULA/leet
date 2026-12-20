class Solution:
    def isValid(self, word: str) -> bool:
        s = 'aeiouAEIOU'
        v, c, l = 0, 0, 0
        for i in word:
            if i.isalpha():
                if i in s: v+=1
                else: c+=1
            elif not i.isdigit(): return 1==2
            l += 1
        return c>0 and v>0 and l>2