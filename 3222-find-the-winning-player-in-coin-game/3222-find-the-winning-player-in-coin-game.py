class Solution:
    def winningPlayer(self, x: int, y: int) -> str:
        i = 1
        while x>0 and y>3:
            x -= 1
            y -= 4
            i = 0 if i else 1
        return 'Bob' if i else 'Alice'