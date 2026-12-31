class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        count = {}

        for n in nums:
            count[n] = 1 + count.get(n, 0)

        heap = []

        for n, cnt in count.items():
            heapq.heappush(heap, (cnt, n))
            if len(heap) > k:
                heapq.heappop(heap)
        
        return [n for (_, n) in heap]
