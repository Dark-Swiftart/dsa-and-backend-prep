class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        d={}
        for i in strs:
            l=len(i)
            if(l not in d):
                d[l]=[]
            d[l].append(i)
        strs=d.values()
        ans=[]
        for i in strs:
            f={}
            for word in i:
                count=[0]*26
                for j in word:
                    count[ord(j)-ord('a')]+=1
                key=tuple(count)
                if key not in f:
                    f[key]=[word]
                else:
                    f[key].append(word)
            ans.extend(f.values())
        return ans
    '''class Solution: # same but compact
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res = defaultdict(list)
        for s in strs:
            count = [0] * 26
            for c in s:
                count[ord(c) - ord('a')] += 1
            res[tuple(count)].append(s)'''
        return list(res.values())'''
