class Solution:
    def convertTemperature(self, c: float) -> list[float]:
        a = c+273.15
        b = c*1.8+32
        return [a,b]