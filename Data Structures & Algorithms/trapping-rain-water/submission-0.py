class Solution:
    def trap(self, height: List[int]) -> int:
        n=len(height)

        lmax=[0]*n
        rmax=[0]*n
        water=0

        lmax[0]=height[0]
        rmax[n-1]=height[n-1]

        for i in range(1,n):
            l=height[i]
            lmax[i]=max(lmax[i-1],l)

        for i in range(n-2,-1,-1):
            r=height[i]
            rmax[i]=max(rmax[i+1],r)

        for i in range(n):
            water+=min(rmax[i],lmax[i])-height[i]


        return water




                