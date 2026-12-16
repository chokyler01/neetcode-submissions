class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False
        
        # Arrays to store character frequencies (a-z)
        s1_count = [0] * 26
        window_count = [0] * 26
        
        # Populate frequencies for s1 and the first window of s2
        for i in range(len(s1)):
            s1_count[ord(s1[i]) - ord('a')] += 1
            window_count[ord(s2[i]) - ord('a')] += 1
            
        # Check if the first window is a match
        if s1_count == window_count:
            return True
            
        # Slide the window across the rest of s2
        for i in range(len(s1), len(s2)):
            # Add the new character entering the window
            window_count[ord(s2[i]) - ord('a')] += 1
            
            # Remove the old character left behind by the window
            window_count[ord(s2[i - len(s1)]) - ord('a')] -= 1
            
            # If the frequency maps match, a permutation is found
            if s1_count == window_count:
                return True
                
        return False