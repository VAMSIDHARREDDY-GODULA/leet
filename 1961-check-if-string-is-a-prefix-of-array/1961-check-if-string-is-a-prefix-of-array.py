class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        b = ''
        for i in words:
            if i not in s or len(b)==len(s): return b==s
            b += i
        return b==s