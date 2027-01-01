class Solution:
    def fourSum(self, nums: List[int], target: int) -> List[List[int]]:
        nums.sort()
        n = len(nums)
        ans = []

        for i in range(n-3):

            if i > 0 and nums[i] == nums[i-1]:
                continue

            for j in range(i+1, n-2):

                if j > i+1 and nums[j] == nums[j-1]:
                    continue

                st = j+1
                end = n-1

                while st < end:

                    sum1 = nums[i] + nums[j] + nums[st] + nums[end]

                    if sum1 == target:

                        ans.append([nums[i], nums[j], nums[st], nums[end]])

                        st += 1
                        end -= 1

                        while st < end and nums[st] == nums[st-1]:
                            st += 1

                        while st < end and nums[end] == nums[end+1]:
                            end -= 1

                    elif sum1 > target:
                        end -= 1

                    else:
                        st += 1

        return ans