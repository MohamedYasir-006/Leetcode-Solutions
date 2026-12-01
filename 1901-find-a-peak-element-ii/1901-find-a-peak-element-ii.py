class Solution:
    def findPeakGrid(self, mat: list[list[int]]) -> list[int]:
        m = len(mat)
        n = len(mat[0])

        for i in range(m):
            for j in range(n):
                if (i == 0 or mat[i][j] > mat[i-1][j]) and \
                   (i == m-1 or mat[i][j] > mat[i+1][j]) and \
                   (j == 0 or mat[i][j] > mat[i][j-1]) and \
                   (j == n-1 or mat[i][j] > mat[i][j+1]):
                    return [i, j]