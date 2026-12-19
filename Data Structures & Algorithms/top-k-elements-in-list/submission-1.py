class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq={}
        topk=[[]for i in range(len(nums)+1)]
        for i in nums:
            freq[i]=1+freq.get(i,0)
        for num,count in freq.items():
                topk[count].append(num)
        result=[]
        for i in range(len(topk)-1,0,-1):
            for count in topk[i]:
                result.append(count)
                if len(result)==k:
                    return result
