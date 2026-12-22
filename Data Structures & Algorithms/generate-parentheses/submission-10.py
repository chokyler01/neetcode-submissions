class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        ans = []
        pairs = []

        # 1. Open First if open count is less than to n
        # 2. Close if close count is less than open count
        # 3. return if close count == n (after appending pairs.copy() to ans)

        def backtrack (openC: int, closeC: int):
            if closeC == n:
                subset = "".join(pairs)
                ans.append(subset)
                return

            if openC < n:
                pairs.append("(")
                backtrack(openC+1, closeC)
                pairs.pop()

            if closeC < openC:
                pairs.append(")")
                backtrack(openC, closeC+1)
                pairs.pop()

        backtrack(0,0)
        return ans

