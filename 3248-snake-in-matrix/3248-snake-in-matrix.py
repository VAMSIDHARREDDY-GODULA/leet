class Solution:
    def finalPositionOfSnake(self, n: int, commands: List[str]) -> int:
        i = 0
        d = {'D':n, 'U':-n, 'R':1, 'L':-1}
        for k in commands:
            i+=d[k[0]]
        return i