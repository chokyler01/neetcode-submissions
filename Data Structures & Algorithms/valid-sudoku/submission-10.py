class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows = defaultdict(set)
        cols = defaultdict(set)
        sqrs = defaultdict(set)

        for y in range(len(board)):
            for x in range (len(board[y])):
                if board[y][x] in rows[y] and board[y][x] != ".":
                    return False
                else:
                    rows[y].add(board[y][x])

                if board[y][x] in cols[x] and board[y][x] != ".":
                    return False
                else:
                    cols[x].add(board[y][x])

                if board[y][x] in sqrs[(x//3,y//3)] and board[y][x] != ".":
                    return False
                else:
                    sqrs[(x//3,y//3)].add(board[y][x])

        return True