class Solution:
    

    def islandPerimeter(self, grid: List[List[int]]) -> int:
        def calCurrPerimeter(grid,r,c):
            if grid[r][c]==0:
                return 0
            total = 0
            if r==0 or grid[r-1][c]==0:
                total +=1
            if c==0 or grid[r][c-1]==0:
                total+=1
            if r==len(grid)-1 or grid[r+1][c]==0:
                total+=1
            if c==len(grid[0])-1 or grid[r][c+1]==0:
                total+=1

            return total
        ans =0
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                ans+= (calCurrPerimeter(grid,i,j))
        
        return ans