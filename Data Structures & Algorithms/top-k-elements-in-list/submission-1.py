class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq={}
        result=None

        for i in nums:
            if i in freq:
                freq[i]+=1
            else:
                freq[i]=1
        
        buckets =[[] for i in range(len(nums)+1)]

        for num,count in freq.items():
            buckets[count].append(num)
        
        
        result=[]
        for i in range(len(buckets)-1,0,-1):
            for num in buckets[i]:
                result.append(num)

                if len(result)==k:
                    return result
                
        return result

