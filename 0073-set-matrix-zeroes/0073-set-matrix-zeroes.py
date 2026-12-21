class Solution:
    def setZeroes(self, matrix: list[list[int]]) -> None:
        """
        Do not return anything, modify matrix in-place instead.
        """


        rows = set()
        columns = set()
        for r in range(len(matrix)):
            for c in range(len(matrix[r])):
                if matrix[r][c] == 0:
                    if r not in rows:
                        for i in range(len(matrix[r])):
                            if matrix[r][i] != 0:
                                matrix[r][i] = float('inf')
                        rows.add(r)
                    if c not in columns:
                        for i in range(len(matrix)):
                            if matrix[i][c] != 0:
                                matrix[i][c] = float('inf')
                        columns.add(c)
        for r in range(len(matrix)):
            for c in range(len(matrix[r])):
                if matrix[r][c] == float('inf'):
                    matrix[r][c] = 0
                
 











        # for r in range(len(matrix)):
        #     for c in range(len(matrix[r])):
        #         if matrix[r][c] == 0:
        #             for cell in range(len(matrix[r])):
        #                 if matrix[r][cell] != 0:
        #                     matrix[r][cell] = float('inf')
        #             for row in range(len(matrix)):
        #                 if matrix[row][c]!=0:
        #                     matrix[row][c] = float('inf')

        # for r in range(len(matrix)):
        #     for c in range(len(matrix[r])):
        #             if matrix[r][c] == float('inf'):
        #                 matrix[r][c] = 0
            



        