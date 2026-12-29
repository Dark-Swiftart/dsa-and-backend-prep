class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        '''my approach: Sorting dictionary keys by their values in \(O(N \log N)\)
        d={}
        for i in nums:
            d[i]=d.get(i,0)+1
        ans=sorted(d, key=d.get, reverse=True)
        return ans[:k]
        #return d'''
        #using bucket sort -
        d={}
        for i in nums:
            d[i]=d.get(i,0)+1
        freq=[[] for i in range(len(nums)+1)]
        for i,j in d.items():
            freq[j].append(i)
        res=[]
        for i in range(len(freq)-1,0,-1):
            for j in freq[i]:
                res.append(j)
        return res[:k]
