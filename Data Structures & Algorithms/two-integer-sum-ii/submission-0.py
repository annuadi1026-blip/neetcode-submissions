class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        st=0
        en=len(nums)-1

        while st<en:
            sum1=nums[st]+nums[en]

            if sum1==target:
                return [st+1,en+1]
            
            elif sum1>target:
                en-=1
            
            elif sum1<target:
                st+=1

        


        