class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq={}
        result=None

        for i in nums:
            if i in freq:
                freq[i]+=1
            else:
                freq[i]=1
        
        result=sorted(freq,key=lambda x:freq[x],reverse=True)

        return result[:k]
    