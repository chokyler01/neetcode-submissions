import math
class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        left = 1
        right = max(piles)
        totalTime = 0
        ans = -1

        while left <= right:
            mid = (right + left)//2
            totalTime = 0

            for x in piles:
                totalTime += math.ceil(x/mid)
            
            if totalTime < h:
                right = mid - 1
            elif totalTime > h:
                left = mid + 1
            else:
                ans = mid
                right = mid -1
        
        if totalTime < h:
            return mid
        elif totalTime > h:
            return mid + 1
        else: 
            return ans