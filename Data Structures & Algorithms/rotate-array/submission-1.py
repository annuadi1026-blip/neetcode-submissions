class Solution:
    def rotate(self, nums: List[int], k: int) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        def pall(nums,st,end):

            while st<end:
                nums[st],nums[end]=nums[end],nums[st]
                st+=1
                end-=1

        n=len(nums)

        if k>n:
            k=k%n
        
        pall(nums,0,n-1)
        pall(nums,0,k-1)
        pall(nums,k,n-1)
        