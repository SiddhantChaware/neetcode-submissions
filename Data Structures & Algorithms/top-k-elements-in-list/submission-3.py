class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        mp = {}
        for i in nums:
            mp[i] = mp.get(i,0)+1

        pq = []
        
        for key in mp:
            heapq.heappush(pq,(-mp[key],key))

        res = []
        for i in range(k):
            freq , num = heapq.heappop(pq)
            res.append(num)
        
        return res