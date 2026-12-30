class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        minHeap = []
        for point in points:
            heapq.heappush(minHeap, [point[0]**2 + point[1]**2, point[0], point[1]])

        ans = []

        for i in range(k):
            shortest = heapq.heappop(minHeap)
            point = [shortest[1], shortest[2]]
            ans.append(point)

        return ans
        