import collections
class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        mp=collections.defaultdict(set)
        for old,new in mappings:
            mp[old].add(new)
        m,n=len(s),len(sub)
        for i in range(m-n+1):
            found=True
            for j in range(n):
                c1=sub[j]
                c2=s[i+j]
                if c1!=c2 and c2 not in mp[c1]:
                    found=False
                    break
            if found:
                return True
        return False