class Solution:
    def numberOfEmployeesWhoMetTarget(self, h: List[int], t: int) -> int:
        return sum(1 for i in h if i>=t)