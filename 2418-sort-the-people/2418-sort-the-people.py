class Solution:
    def sortPeople(self, names: list[str], heights: list[int]) -> list[str]:
        x = sorted(zip(heights,names),key=lambda z:z[0],reverse=True)
        return [i[1] for i in x]