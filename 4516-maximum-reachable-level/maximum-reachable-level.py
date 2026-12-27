class Solution:
    def maxLevel(self, x: int, fr: int, sr: int, t: int) -> int:
        while t>0:
            if x<70:
                if t>=fr:
                    t=t-fr
                    x=x+1
                else:
                    t=t-fr
            else:
                if t>=sr:
                    t=t-sr
                    x=x+1
                else:
                    t=t-sr
        return x if x<=100 else 100