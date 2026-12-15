class Solution:
    def countPairs(self, nums: list[int], d: int) -> int:
        def digit_sum(num):
            total=0
            while num>0:
                total+=num%10
                num//=10
            return total
        freq={}
        ans=0
        n=len(nums)
        for j in range(n):
            i=j-d
            if i>=0:
                s=digit_sum(nums[i])
                freq[s]=freq.get(s,0)+1
            curr=digit_sum(nums[j])
            ans+=freq.get(curr,0)
        return ans