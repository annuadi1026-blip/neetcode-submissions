class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        n=len(nums)
        freq={}

        for i in range(n):
            pre_sum=target-nums[i]

            if pre_sum in freq:
                return [freq[pre_sum],i]
            else:
                freq[nums[i]]=i

        
