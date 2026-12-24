class Solution:
    def majorityElement(self, nums: List[int]) -> int:

        cnd=nums[0]
        cnt=0

        for i in range(len(nums)):
            if cnt == 0:
                cnd = nums[i]

            if cnd == nums[i]:
                cnt += 1
            else:
                cnt -= 1
        return cnd