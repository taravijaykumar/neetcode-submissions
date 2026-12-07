class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows = defaultdict(set)
        cols = defaultdict(set)
        boxs = defaultdict(set)

        for r in range(9):
            for c in range(9):
                num = board[r][c]
                if num == ".":
                    continue
                b = r//3 * 3 + c//3 
                if num in rows[r] or num in cols[c] or num in boxs[b]:
                    return False
                rows[r].add(num)                
                cols[c].add(num)                
                boxs[b].add(num)
        
        return True