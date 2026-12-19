class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows, cols = len(board), len(board[0])
        rowmap = defaultdict(set) # row # : value
        colmap = defaultdict(set) # col # : value
        matrixmap = defaultdict(set) # matrix position : value

        for r in range(rows):
            for c in range(cols):
                if board[r][c] != '.':
                    if board[r][c] in rowmap[r] or board[r][c] in colmap[c] or board[r][c] in matrixmap[r // 3, c // 3]:
                        return False
                    else:
                        rowmap[r].add(board[r][c])
                        colmap[c].add(board[r][c])
                        matrixmap[r // 3, c // 3].add(board[r][c])

        return True  
                