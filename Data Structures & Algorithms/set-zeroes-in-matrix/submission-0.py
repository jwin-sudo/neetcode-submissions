class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        zero_rows, zero_cols = set(), set()

        rows = len(matrix)
        columns = len(matrix[0])

        for row in range(rows):
            for col in range(columns):
                if matrix[row][col] == 0:
                    zero_rows.add(row)
                    zero_cols.add(col)

        for r in range(rows):
            for c in range(columns):
                if r in zero_rows or c in zero_cols:
                    matrix[r][c] = 0 
        