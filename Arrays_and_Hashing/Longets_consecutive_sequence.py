class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums=set(nums)
        d={}
        for i in nums:
            if(i-1) not in nums:
                d[i]=1
        for j in d.keys():
            k=j
            while(j in nums):
                if(j+1) in nums:
                    d[k]=d[k]+1
                j=j+1
        if(d):
            ans=max(d.values())
        else:
            ans=0
        return ans
''' # alternate:
class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numSet = set(nums)
        longest = 0

        for num in numSet:
            if (num - 1) not in numSet:
                length = 1
                while (num + length) in numSet:
                    length += 1
                longest = max(length, longest)
        return longest'''
