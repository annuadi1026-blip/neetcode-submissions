class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        st=0
        i=0
        en=len(nums)-1

        while i<=en:
            if nums[i]==0:
                nums[i],nums[st]=nums[st],nums[i]
                i+=1
                st+=1

            elif nums[i]==1:
                i+=1
            else:
                nums[i],nums[en]=nums[en],nums[i]
                en-=1


