class Solution:
    def findMirrorException(self, nums: list[int]) -> int:
        si = set(nums)
        for a in si:
            rev = int(str(a)[::-1])
            if rev not in si:
                return a
        return -1
        