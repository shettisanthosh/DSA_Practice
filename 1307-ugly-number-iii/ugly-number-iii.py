import math
class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        def counts(z):
            return z//a + z//b + z//c - z//(math.lcm(a,b)) - z//(math.lcm(b,c)) - z//(math.lcm(a,c)) + z//(math.lcm(a,b,c))
        l=1
        r=min(a,b,c)*n
        while l<=r:
            mid=(l+r)//2
            if counts(mid)<n:
                l=mid+1
            else:
                r=mid-1
        return l
    