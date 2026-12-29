class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        cnd1=None
        cnt1=0
        cnd2=None
        cnt2=0


        for i in range(len(nums)):
            if cnt1==0 and cnd2!=nums[i]:
                cnd1=nums[i]
                cnt1=1
            elif cnt2==0 and cnd1!=nums[i]:
                cnd2=nums[i]
                cnt2=1
            elif cnd1==nums[i]:
                cnt1+=1
            elif cnd2==nums[i]:
                cnt2+=1
            else:
                cnt1-=1
                cnt2-=1

        cnt1=0
        cnt2=0

        for i in range(len(nums)):
            if nums[i]==cnd1:
                cnt1+=1
            elif nums[i]==cnd2:
                cnt2+=1
        
        me=len(nums)//3

        ans=[]

        if cnt1>me:
            ans.append(cnd1)

        if cnt2>me:
            ans.append(cnd2)

        return ans
        

