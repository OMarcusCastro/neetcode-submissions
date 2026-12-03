class Solution:
    def islandPerimeter(self, grid: List[List[int]]) -> int:
        ROWS = len(grid)
        COLS= len(grid[0])
        def dfs(grid,r,c,visits):

            if r<0 or c<0 or r>= ROWS or c>= COLS or grid[r][c]==0:
                return 1
            if (r,c) in visits:
                return 0

            currP = 0
            neighbors=[[0,1],[0,-1],[1,0],[-1,0]]
            visits.add((r,c))
            for nr,nc in neighbors:
                currP+=dfs(grid,r+nr,c+nc,visits)
            return  currP


        for i in range(ROWS):
            for j in range(COLS):
                if grid[i][j]:
                    return dfs(grid,i, j,set())
        return 0