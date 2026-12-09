class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        m,n=len(s),len(sub)
        mp={}
        for mapping in mappings:
            char1=mapping[0]
            char2=mapping[1]
            if char1 not in mp:
                mp[char1]=set()
            mp[char1].add(char2)
        for i in range(m-n+1):
            found=True
            for j in range(n):
                c1=sub[j]
                c2=s[i+j]
                if c1!=c2 and c2 not in mp.get(c1,set()):
                    found=False
                    break
            if found:
                return True
        return False