class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        # 1. recurse 2n times while keeping track of open and close seperatley
        # 2. create two different call stacks (one will add open and the other will close)
        #    a. open case needs condition openP <= n
        #    b. close case needs condition closeP <= openP
        # 3. when loop ends (base case where i == 2n), add the subset to ans and return

        ans = []

        def p(i: int, pairs: str, oP: int, cP: int):
            if i == 2*n:
                ans.append(pairs)
                return

            if oP < n:
                p(i+1, pairs + "(", oP+1, cP)
            
            if cP < oP:
                p(i+1, pairs + ")", oP, cP+1)

        p(0, "", 0, 0)
        return ans

