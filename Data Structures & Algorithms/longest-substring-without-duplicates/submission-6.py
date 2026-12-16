class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        char_set = set()
        left = 0
        longest = 0
        
        for right in range(len(s)):
            # If the character is already in the set, 
            # shrink the window from the left until it's gone
            while s[right] in char_set:
                char_set.remove(s[left])
                left += 1
            
            # Now it's safe to add the current character
            char_set.add(s[right])
            
            # The current valid window size is (right - left + 1)
            longest = max(longest, right - left + 1)
            
        return longest