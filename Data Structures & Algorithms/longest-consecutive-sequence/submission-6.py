class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        mp = {}
        for i in nums:
            mp[i] = True

        for i in nums:
            if i-1 in mp:
                mp[i] = False

        res = 0
        for i in mp:
            if mp.get(i):
                res = max(res,self.findl(mp,i))
        return  res

    def findl(self,hm,key):
        ans = 0
        while key in hm:
            key += 1
            ans += 1
        return ans