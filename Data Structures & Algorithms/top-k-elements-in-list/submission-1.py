class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freqs = [[] for _ in range(len(nums)+1)]

        counts = defaultdict(int)
        for n in nums:
            counts[n] += 1
        
        for n in counts:
            freqs[counts[n]].append(n)
        
        res = []
        
        for i in range(len(freqs)-1, 0, -1):
            cur = freqs[i]
            for n in cur:
                res.append(n)
                if len(res) == k:
                    return res
        

