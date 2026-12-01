class Solution:
    def findMirrorException(self, nums: list[int]) -> int:
        ans=-1
        for num in nums:
            k=int("".join(reversed(str(num))))
            if k not in nums:
                ans=num
                break
        return ans