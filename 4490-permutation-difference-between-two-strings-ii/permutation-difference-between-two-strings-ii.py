class Solution:
    def findPermutationDifference(self, s: str, t: str) -> int:
        pos=[[] for _ in range(26)]
        for i in range(len(s)):
            pos[ord(s[i])-ord('a')].append(i)
        count=[0]*26
        ans=0
        for i in range(len(t)):
            ch=ord(t[i])-ord('a')
            j=pos[ch][count[ch]]
            count[ch]+=1
            ans+=abs(i-j)
        return ans