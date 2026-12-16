class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        seq = set(nums)
        longest = 0
        for x in seq:
            if (x-1) not in seq:
                length = 1

                while (x+length) in seq:
                    length += 1
                
                longest = max(longest, length)
        
        return longest
