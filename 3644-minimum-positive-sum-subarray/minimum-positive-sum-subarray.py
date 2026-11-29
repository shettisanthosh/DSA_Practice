class Solution:
    def minimumSumSubarray(self, nums: List[int], l: int, r: int) -> int:
        ans=float('inf')
        for i in range(len(nums)):
            for j in range(i,len(nums)):
                sub=nums[i:j+1]
                size=len(sub)
                if l<=size<=r:
                    total=sum(sub)
                    if total>0:
                        ans=min(ans,total)
        return ans if ans!=float('inf') else -1