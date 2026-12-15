import math
class Solution:
    def longestGoodSubsequence(self, nums: list[int]) -> int:
        prime={2,3,5,7,11, 13, 17, 19, 23, 29,31, 37, 41, 43, 47, 53, 59, 61, 67, 71,73, 79, 83, 89, 97}
        n=len(nums)
        dp=[1]*(n)
        for i in range(n):
            for j in range(i):
                if (i-j) in prime:
                    dp[i]=max(dp[i],dp[j]+1)
        return max(dp)