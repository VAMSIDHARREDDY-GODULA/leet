class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        c = Counter(arr)
        for i in c:
            if c[i]==1:
                if k==1: return i
                k -= 1
        return ''