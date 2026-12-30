class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        l=[]
        for i in range(len(arr)):
            if arr[i] not in arr[i+1:] and arr[i] not in arr[:i]:
                l.append(arr[i])
        return "" if k>len(l) else l[k-1]