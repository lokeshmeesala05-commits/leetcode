from collections import Counter

class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        counts = Counter(bulbs)
        res = [bulb for bulb, count in counts.items() if count % 2 != 0]
        res.sort()
        return res
