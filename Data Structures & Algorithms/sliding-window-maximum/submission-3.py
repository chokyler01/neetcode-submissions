import collections
from typing import List

class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        res = []
        q = collections.deque()  # Stores indices
        
        for r in range(len(nums)):
            # 1. Remove elements from the left if they fall out of the window
            if q and q[0] < r - k + 1:
                q.popleft()
                
            # 2. Remove smaller elements from the right of the queue
            # because they can never be the maximum if nums[r] is larger
            while q and nums[q[-1]] < nums[r]:
                q.pop()
                
            # 3. Add the current element's index to the queue
            q.append(r)
            
            # 4. Once our window reaches size k, record the maximum
            if r >= k - 1:
                res.append(nums[q[0]])
                
        return res