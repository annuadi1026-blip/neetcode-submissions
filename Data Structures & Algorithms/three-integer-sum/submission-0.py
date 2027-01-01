class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()

        s=set()

        for i in range(len(nums)-2):

            st=i+1
            end=len(nums)-1

            while st<end:
                sum1=nums[i]+nums[st]+nums[end]

                if sum1==0:
                    s.add((nums[i],nums[st],nums[end]))
                    st+=1
                    end-=1

                elif sum1>0:
                    end-=1
                elif sum1<0:
                    st+=1
            
        return list(s)
