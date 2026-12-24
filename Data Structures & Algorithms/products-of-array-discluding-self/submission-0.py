class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefix_multi=[1]*len(nums)
        mul=1
        nel=1

        for i in range(len(nums)):
            
            prefix_multi[i]=mul
            mul*=nums[i]
        

        for j in range(len(nums)-1,-1,-1):
            prefix_multi[j]*=nel
            nel*=nums[j]

        return prefix_multi
            

        