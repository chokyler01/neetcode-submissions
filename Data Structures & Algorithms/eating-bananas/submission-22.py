import math
class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        left = 1
        right = max(piles)
        ans = right

        while left <= right:
            mid = (right + left)//2
            totalTime = 0

            for x in piles:
                totalTime += math.ceil(x/mid)
            
            if totalTime <= h:
                ans = mid
                right = mid - 1
            else:
                left = mid + 1
            
        return ans