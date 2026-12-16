class Solution:
    def findPeaks(self, m: List[int]) -> List[int]:
        b = []
        for i in range(1,len(m)-1):
            if m[i-1]<m[i]>m[i+1]: b.append(i)
        return b