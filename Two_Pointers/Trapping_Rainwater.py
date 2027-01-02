class Solution:
    def trap(self, height: List[int]) -> int:
        #O(n) TC & SC
        l=len(height)
        if l<=2:
            return 0
        s, p=[0]*l, []
        for i in range(l):
            if(i==0):
                p.append(0)
            else:
                p.append(max(p[i-1],height[i-1]))
                #s.append(max(height[i+1:]))
        for i in range(l-1,0,-1):
            if(i==l-1):
                s[i]=0
            else:
                s[i]=(max(s[i+1],height[i+1]))
        p.append(max(p))
        s[0]=max(s)
        #return type(p)
        ans=[]
        left=0
        right=l-1
        sum=0
        for j in range(l):
            if(j==0 or j==l-1):
                ans.insert(j,0)
            else:
                ans.insert(j,max(0,min(s[j],p[j])-height[j]))
            sum+=ans[j]
        return sum

'''TC : O(n), SC : O(n)
l=len(height)
        if(l<=2):
            return 0
        sum=0
        left, right= 0, l-1
        lm, rm= 0, 0
        while(left<right):
            lm=max(lm,height[left])
            rm=max(rm,height[right])
            if(height[left]<height[right]):
                sum+=max(0,min(lm,rm)-height[left])
                left+=1
            else:
                sum+=max(0,min(lm,rm)-height[right])
                right-=1
        return sum
'''

