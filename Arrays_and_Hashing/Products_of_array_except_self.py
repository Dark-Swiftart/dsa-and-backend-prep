class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        pref=[1]*len(nums)
        suf=[1]*len(nums)
        res=[0]*len(nums)
        for i in range(len(nums)):
            j=len(nums)-1
            if i!=0:
                pref[i]=pref[i-1]*nums[i-1]
            else:
                pref[i]=1
            j=j-i
            if(j!=(len(nums)-1)):
                suf[j]=suf[j+1]*nums[j+1]
            else:
                suf[j]=1
        for k in range(len(nums)):
            res[k]=pref[k]*suf[k]
        return res

  # a simple approach would be to use division
'''class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prod, zero_cnt = 1, 0
        for num in nums:
            if num:
                prod *= num
            else:
                zero_cnt +=  1
        if zero_cnt > 1: return [0] * len(nums)

        res = [0] * len(nums)
        for i, c in enumerate(nums):
            if zero_cnt: res[i] = 0 if c else prod
            else: res[i] = prod // c
        return res'''
