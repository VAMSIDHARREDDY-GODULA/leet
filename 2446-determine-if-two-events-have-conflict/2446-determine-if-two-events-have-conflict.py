class Solution:
    def haveConflict(self, e1: list[str], e2: list[str]) -> bool:
        x1, y1 = int(e1[0][:2])*60+int(e1[0][3:]), int(e1[1][:2])*60+int(e1[1][3:])
        x2, y2 = int(e2[0][:2])*60+int(e2[0][3:]), int(e2[1][:2])*60+int(e2[1][3:])
        return x1<=x2<=y1 or x2<=x1<=y2