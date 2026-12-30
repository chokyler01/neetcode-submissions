class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        maxHeap = [-x for x in stones]
        heapq.heapify(maxHeap)

        while len(maxHeap) > 1:
            A = -heapq.heappop(maxHeap)
            B = -heapq.heappop(maxHeap)
            if B < A:
                heapq.heappush(maxHeap, B-A)
            
        if maxHeap:
            return -maxHeap[0]
        else:
            return 0
