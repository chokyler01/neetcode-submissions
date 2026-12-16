class Solution:
    def isPalindrome(self, s: str) -> bool:
        # 1. Filter for alphanumeric AND convert to lowercase
        cleaned_text = "".join(filter(str.isalnum, s)).lower()
        
        # 2. Compare the cleaned text directly to its reverse
        return cleaned_text == cleaned_text[::-1]