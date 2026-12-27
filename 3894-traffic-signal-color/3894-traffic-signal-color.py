class Solution:
    def trafficSignal(self, t: int) -> str:
        return 'Green' if not t else 'Orange' if t==30 else 'Red' if 30<t<91 else 'Invalid'