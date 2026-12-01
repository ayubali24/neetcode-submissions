class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        cols = defaultdict(set)
        rows = defaultdict(set)
        cell = defaultdict(set)

        for c in range(9):
            for r in range(9):
                print(cell)
                if board[c][r] == ".":
                    continue
                if board[c][r] in cols[c] or board[c][r] in rows[r] or board[c][r] in cell[(c//3, r//3)]:
                    return False
                else:
                    cols[c].add(board[c][r])
                    rows[r].add(board[c][r])
                    cell[(c//3, r//3)].add(board[c][r])
        
        return True


