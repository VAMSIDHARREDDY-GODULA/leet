class Solution:
    def categorizeBox(self, l: int, w: int, h: int, m: int) -> str:
        d = 10000
        v = l*w*h
        if l>=d or w>=d or h>=d or v>=(10**9):
            return 'Both' if m>=100 else 'Bulky'
        else:
            return 'Heavy' if m>=100 else 'Neither'