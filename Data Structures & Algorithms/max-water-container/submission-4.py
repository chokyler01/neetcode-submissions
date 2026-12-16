class Solution:
    def maxArea(self, heights: List[int]) -> int:
        left, right = 0, len(heights)-1
        maxVol = 0

        while (left < right):
            minHeight = min(heights[left], heights[right])
            currVol = (right - left) * minHeight
            if currVol > maxVol:
                maxVol = currVol
            
            if minHeight == heights[left]:
                left += 1
            elif minHeight == heights[right]:
                right -= 1

        return maxVol