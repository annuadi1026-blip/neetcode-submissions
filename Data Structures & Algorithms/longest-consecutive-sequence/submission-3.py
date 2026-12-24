class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        s=set(nums)
        max_cnt=0
        if len(nums)==0:
            return 0
    
        for i in s:
            if i-1 not in s:
                cnt=1
                while i+cnt in s:
                    cnt+=1
                
                max_cnt=max(max_cnt,cnt)
        return max_cnt
            

        