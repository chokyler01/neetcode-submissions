class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        ans = False

        def check(x: int, y: int, i: int):
            nonlocal ans
            if ans or board[x][y] != word[i]:
                return
            if i == len(word) - 1:
                ans = True
                return

            temp = board[x][y]
            board[x][y] = "#"

            if x < len(board) - 1:
                check(x + 1, y, i + 1)
            if x > 0:
                check(x - 1, y, i + 1)
            if y < len(board[0]) - 1:
                check(x, y + 1, i + 1)
            if y > 0:
                check(x, y - 1, i + 1)

            board[x][y] = temp

        for x in range(len(board)):
            for y in range(len(board[x])):
                if board[x][y] == word[0]:
                    check(x, y, 0)
                    if ans:
                        return True
        return ans

