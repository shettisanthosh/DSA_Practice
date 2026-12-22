from collections import Counter
class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        freq=Counter(s)
        val=sorted(freq.values())
        ans=0
        remove=len(val)-k
        for i in range(remove):
            ans+=val[i]
        return ans