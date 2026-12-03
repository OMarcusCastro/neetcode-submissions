class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        rows,cols = len(grid),len(grid[0])
        visits = set()

        def dfs(r,c,visits):
            neighbors = [[0,1],[0,-1],[1,0],[-1,0]]

            visits.add((r,c))

            for nr,nc in neighbors:
                curr_row = r+nr
                curr_col = c+nc


                if curr_col>=cols \
                    or curr_row>=rows \
                    or curr_col<0 \
                    or curr_row<0 or (curr_row,curr_col) in visits or grid[curr_row][curr_col]=="0":
                    continue

                dfs(curr_row,curr_col,visits)

            return 1

        

        total=0
        for i in range(rows):
            for j in range(cols):
                if grid[i][j]=="1" and (i,j) not in visits:

                    dfs(i,j,visits)
                    total+=1

        return total
            


