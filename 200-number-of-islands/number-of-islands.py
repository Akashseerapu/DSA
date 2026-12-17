class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        row = len(grid)
        col = len(grid[0])
        count = 0
        def fill( i , j):
            if i < 0 or i >= row or j < 0 or j >= col:
                return
            if grid[i][j] != '1':
                return
            grid[i][j] = '0'

            fill( i-1,j)
            fill( i+1,j)
            fill( i,j+1)
            fill( i,j-1)
        k1 = 0
        k2= 0     
        for k1 in range(row):
            for k2 in range(col): 
                if grid[k1][k2] == '1':
                    count += 1
                    fill(k1,k2)
        return count