class Solution:
    def countValidStrings(self, n: int, k: int) -> int:
        m=10**9+7
        return pow(26,k,m)*pow(25,n-k,m) % m