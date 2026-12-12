class Solution:
    def isValidSuda(self, board: List[List[str]]) -> bool:
        # Single pass check for rows, columns, and 3x3 boxes
        rows = [set() for _ in range(9)]
        cols = [set() for _ in range(9)]
        boxes = [set() for _ in range(9)]
        
        for i in range(9):
            for j in range(9):
                val = board[i][j]
                if val == '.':
                    continue
                box_id = (i // 3) * 3 + (j // 3)
                if val in rows[i] or val in cols[j] or val in boxes[box_id]:
                    return False
                rows[i].add(val)
                cols[j].add(val)
                boxes[box_id].add(val)
        return True