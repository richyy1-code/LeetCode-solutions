class Solution:
    def setZeroes(self, matrix: list[list[int]]) -> None:
        """
        Do not return anything, modify matrix in-place instead.
        """
        zero_first_r = False
        zero_first_c = False
        m = len(matrix)
        n = len(matrix[0])
        for row in matrix:
            if row[0] == 0:
                zero_first_c=True
                break
        if 0 in matrix[0]:
            zero_first_r=True
        for r in range(1,m):
            for c in range(1,n):
                if matrix[r][c] == 0:
                    matrix[r][0] = 0
                    matrix[0][c] = 0
        for r in range(1,m):
            if matrix[r][0] == 0:
                for c in range(1,n):
                    matrix[r][c]=0
            else:
                for c in range(1,n):
                    if matrix[0][c] == 0:
                        matrix[r][c]=0
        if zero_first_r:
            for c in range(n):
                matrix[0][c]=0
        if zero_first_c:
            for r in range(m):
                matrix[r][0]=0

            

        # rows = set()
        # columns = set()
        # for r in range(len(matrix)):
        #     for c in range(len(matrix[r])):
        #         if matrix[r][c] == 0:
        #             rows.add(r)
        #             columns.add(c)
        # for r in range(len(matrix)):
        #     if r in rows:
        #         for c in range(len(matrix[r])):
        #             matrix[r][c] = 0
        #     else:
        #         for c in columns:
        #             matrix[r][c] = 0
                
 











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
            



        