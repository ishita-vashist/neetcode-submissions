class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        
        #Check rows
        for row in board:
            seen_row = set()
            for i in row:
                if i != ".":
                    if i in seen_row:
                        return False
                    seen_row.add(i)
        
        #Check columns:
        for column in range(9):
            seen_column = set()
            for row in range(9):
                cur = board[row][column]
                if cur != ".":
                    if cur in seen_column:
                        return False
                    seen_column.add(cur)
        
        #Check boxes
        for l in range(3):
            for k in range(3):
                seen_box = set()
                for box_row in range(3):
                    for box_column in range(3):
                        cur = board[3*k+box_row][3*l+box_column]
                        if cur != ".":
                            if cur in seen_box:
                                return False
                            seen_box.add(cur)
        
        return True



            
