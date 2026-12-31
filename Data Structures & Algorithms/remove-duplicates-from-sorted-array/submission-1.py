class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        
        i=0
        n=len(nums)-1
        j=i+1

        while j<=n:
            if nums[i]==nums[j]:
                j+=1
            elif nums[i]<nums[j]:
                nums[i+1]=nums[j]
                i+=1

        return i+1