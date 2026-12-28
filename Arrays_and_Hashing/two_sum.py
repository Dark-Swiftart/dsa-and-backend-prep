class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen={}
        for i in range(len(nums)):
            f=target-nums[i]
            if f in seen:
                return [seen[f],i]
            seen[nums[i]]=i
        
