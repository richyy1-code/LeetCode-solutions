class Solution:
    def setZeroes(self, matrix: list[list[int]]) -> None:
        """
        Do not return anything, modify matrix in-place instead.
        """

        for r in range(len(matrix)):
            for c in range(len(matrix[r])):
                if matrix[r][c] == 0:
                    for cell in range(len(matrix[r])):
                        if matrix[r][cell] != 0:
                            matrix[r][cell] = float('inf')
                    for row in range(len(matrix)):
                        if matrix[row][c]!=0:
                            matrix[row][c] = float('inf')

        for r in range(len(matrix)):
            for c in range(len(matrix[r])):
                    if matrix[r][c] == float('inf'):
                        matrix[r][c] = 0
            



        