class Solution:
    def replaceDigits(self, s: str) -> str:
        s = list(s)
        for i, j in enumerate(s):
            if j.isdigit():
                s[i] = chr(ord(s[i-1])+int(j))
        return ''.join(s)