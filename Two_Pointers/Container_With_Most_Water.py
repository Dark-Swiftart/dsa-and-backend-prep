class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l=len(heights)
        left, right = 0, l-1
        ma=0
        while(left<right):
            a=(right-left)*min(heights[left], heights[right])
            ma=max(ma, a)
            if(heights[left]<heights[right]):
                left+=1
            elif(heights[left]>heights[right]):
                right-=1
            else:
                left+=1
                right-=1
        #return ans
        return ma
