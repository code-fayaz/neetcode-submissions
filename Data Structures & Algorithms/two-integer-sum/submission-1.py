class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        history_map={}
        for i,n in enumerate(nums):
            diff=target-n
            if diff in history_map:
                return [history_map[diff],i]
            history_map[n]=i
        return []
        