class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        #For this question I am thinking of:
        # 1. Create a digitsMap with the number as key and a list with the letter charcters as items as the values
        # 2. Recurse through the digits string using backtracking according to the digitsMap
        # 3. So the index 0 would go in getting the first letter, the letter would then map to th elist in digitsMap, doing backtracking(i+1), where i is the index of the digits string, for all letters in the list of what came from digitsMap.
        # 4. the backtracking will stop when i reaches the length of digits and the subsets will be added to a final list called ans
        
        if len(digits) == 0:
            return []

        digitsMap = {
        "2": "abc",
        "3": "def",
        "4": "ghi",
        "5": "jkl",
        "6": "mno",
        "7": "pqrs",
        "8": "tuv",
        "9": "wxyz"
        }

        ans = []
        subset = []

        def backtracking(i: int):
            if i == len(digits):
                ans.append("".join(subset))
                return
            for char in digitsMap[digits[i]]:
                subset.append(char)
                backtracking(i+1)
                subset.pop()

        backtracking(0)
        return ans

