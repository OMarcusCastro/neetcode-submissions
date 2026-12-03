class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        #maxvalue , curr value
        # edge
        visit = set()
        rows,cols = len(grid),len(grid[0])
        def getArea(grid,r,c,visit):

            neighbors = [[1,0],[-1,0],[0,1],[0,-1]]
            area =1
            visit.add((r,c))
            for nr,nc in neighbors:
                curr_r,curr_c= r+nr,c+nc
                if min(curr_r,curr_c)<0 or curr_r>=rows or curr_c>= cols or (curr_r,curr_c) in visit or grid[curr_r][curr_c]==0:
                    continue
                area+=getArea(grid,curr_r,curr_c,visit)
            return area

        maxArea =0
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j]==1 and (i,j) not in visit:
                    maxArea = max(maxArea,getArea(grid,i,j,visit))
        return maxArea
                

                
            