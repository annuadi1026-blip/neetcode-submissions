class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        n=len(nums)

        if not nums:
            return nums

        max_value=max(nums)
        min_val=min(nums)
        buckets=[[] for _ in range((max_value-min_val)//10 + 1)]

        for i in nums:
            index=(i-min_val)//10

            buckets[index].append(i)

        for bucket in buckets:
            bucket.sort()

        
        result = []

        for bucket in buckets:
            result.extend(bucket)
        
        return result


    

        
        