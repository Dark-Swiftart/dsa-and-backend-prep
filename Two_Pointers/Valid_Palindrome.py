class Solution:
    def isPalindrome(self, s: str) -> bool:
        s1=s.upper()
        a=[]
        for i in range(len(s1)):
            if(s1[i].isalpha() or s1[i].isdigit()):
                a.append(s1[i])
        #return a
        left=0
        right=len(a)-1
        while(left<right):
            if(a[left]!=a[right]):
                return False
            left+=1
            right-=1
        return True
