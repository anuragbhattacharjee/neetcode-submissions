class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows = defaultdict(set)
        columns = defaultdict(set)
        boxes = defaultdict(set)

        for row in range(9):
            for column in range(9):
                digit = board[row][column]

                if digit == ".":
                    continue
                
                box = (row // 3, column // 3)

                if digit in rows[row] or digit in columns[column] or digit in boxes[box]:
                    return False

                rows[row].add(digit)
                columns[column].add(digit)

                boxes[box].add(digit)
        
        return True