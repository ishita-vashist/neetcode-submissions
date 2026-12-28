class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows = defaultdict(set)
        columns = defaultdict(set)
        squares = defaultdict(set)

        for r in range(9):
            for c in range(9):
                cur = board[r][c]

                if cur == ".":
                    continue
                
                if cur in rows[r]:
                    return False
                rows[r].add(cur)

                if cur in columns[c]:
                    return False
                columns[c].add(cur)

                sq = (r // 3, c // 3)
                if cur in squares[sq]:
                    return False
                squares[sq].add(cur)
        
        return True


