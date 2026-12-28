class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        #Bitmask solution
        rows = [0] * 9
        columns = [0] * 9
        squares = [0] * 9

        for r in range(9):
            for c in range(9):
                if board[r][c] == ".":
                    continue
                    
                val = int(board[r][c]) - 1
                mask = 1 << val

                if (mask & rows[r]) or (mask & columns[c]) or (mask & squares[(r // 3)*3 + c//3]):
                    return False
                rows[r] |= mask
                columns[c] |= mask
                squares[(r // 3)*3 + c//3] |= mask
        
        return True

