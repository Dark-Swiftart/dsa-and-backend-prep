class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if(len(s)!=len(t)):
            return False
        d1, d2={}, {}
        for i in range(len(s)):
            d1[s[i]]=d1.get(s[i],0)+1
            d2[t[i]]=d2.get(t[i],0)+1
        return (d1==d2)
''' the one I liked
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        count = [0] * 26
        for i in range(len(s)):
            count[ord(s[i]) - ord('a')] += 1
            count[ord(t[i]) - ord('a')] -= 1

        for val in count:
            if val != 0:
                return False
        return True'''
