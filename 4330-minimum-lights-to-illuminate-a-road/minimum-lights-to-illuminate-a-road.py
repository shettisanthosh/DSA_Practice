class Solution:
    def minLights(self, lights: list[int]) -> int:
        n=len(lights)
        diff=[0]*(n)
        #now we have to implement difference array technique
        for i in range(n):
            if lights[i]>0:
                l=max(0,i-lights[i])
                r=min(n-1,i+lights[i])
                diff[l]+=1
                if r+1<n:
                    diff[r+1]-=1
        prefix=0 #it it is 1 we need bulb else light is visiting at that point
        count=0 #calculate min bulbs 
        for i in range(n):
            prefix+=diff[i]
            if prefix==0:
                count+=1
                prefix+=1
                rnge=min(n-1,i+2)
                if rnge+1<n:
                    diff[rnge+1]-=1
        return count    