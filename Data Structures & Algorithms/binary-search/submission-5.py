class Solution:
    def search(self, nums: List[int], target: int) -> int:
        # Initialize left and right pointers to the edges of the array
        l, r = 0, len(nums) - 1

        # Keep searching as long as the window is valid
        while l <= r:
            # Find the middle index using floor division
            mid = (l + r) // 2
            
            # If the middle number is too big, discard the right half
            if nums[mid] > target:
                r = mid - 1
            # If the middle number is too small, discard the left half
            elif nums[mid] < target:
                l = mid + 1
            # Otherwise, we found the exact target!
            else:
                return mid
                
        # If the loop finishes and we haven't returned, the target isn't here
        return -1