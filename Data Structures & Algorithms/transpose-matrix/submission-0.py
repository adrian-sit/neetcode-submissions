class Solution:
    def transpose(self, matrix: List[List[int]]) -> List[List[int]]:
        ROWS, COLS = len(matrix), len(matrix[0])
        newmatrix = [[0 for _ in range(ROWS)] for _ in range(COLS)]
        for r in range(COLS):
            for c in range(ROWS):
                newmatrix[r][c] = matrix[c][r]

        return newmatrix
