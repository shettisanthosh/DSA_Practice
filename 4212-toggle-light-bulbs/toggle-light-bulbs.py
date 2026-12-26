from collections import Counter
class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        freq=Counter(bulbs)
        l=[]
        for key in sorted(freq.keys()):
            if freq[key]%2!=0:
                l.append(key)
        return l