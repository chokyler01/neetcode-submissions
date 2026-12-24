class Solution:
    def partition(self, s: str) -> List[List[str]]:
        # 1. You only loop through once of each string with two options and no going back unlike traditional backtracking.
        #
        # The first part is adding the letter into partitions or add it to a local word called check.
        # if you added the letter into partitions, you can just go to the next word.
        # if you added it to check, then there should be a check at the start of the function where
        # it tests for check to be a palindrome. If it is, there should be one option to add it to partitions and move on.
        # if it isn't, just move onto the next index with a word added to check.
        # if check is empty, again there should be a option to add it to partitions or check and so on until base case

        ans = []
        partitions = []

        def backtrack(ind: int, check: str):
            firstHalf = ""
            secondHalf = ""

            for i in range(len(check)//2):
                firstHalf += check[i]

            for i in range(len(check)-1, (len(check)-1)//2, -1):
                secondHalf += check[i]

            if firstHalf == secondHalf and ind == len(s)-1:
                partitions.append(check)
                ans.append(partitions.copy()) 
                partitions.pop()
                return
            elif firstHalf != secondHalf and ind == len(s)-1:
                return
            elif firstHalf == secondHalf:
                partitions.append(check)
                backtrack(ind+1, s[ind+1])
                partitions.pop()
                backtrack(ind+1, check + s[ind+1])

            else:
                backtrack(ind+1, check + s[ind+1])

        backtrack(0, s[0])
        return ans
