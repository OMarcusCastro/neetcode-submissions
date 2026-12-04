class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        #all 0 -> 0
        #all 2 -> 0
        #all 1 -> -1
        fresh_set = set()
        rotten_set = set()
        q = deque()
        visits = set()
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j]==1:
                    fresh_set.add((i,j))
                if grid[i][j]==2:
                    q.append((i,j))
                    visits.add((i,j))
        if len(fresh_set)==0:
            # if len(rotten_set)==0:
            #     return 0
            return 0

          

        minutes =-1
        neighbors = [[1,0],[-1,0],[0,1],[0,-1]]
        while q:
            minutes +=1
            for i in range(len(q)):
                
                r,c = q.popleft()
                for nr,nc in neighbors:
                    next_row,next_col = r+nr,c+nc

                    if min(next_row,next_col)<0 or next_row>=len(grid) or next_col>=len(grid[0]) or (next_row,next_col) in visits or grid[next_row][next_col]==0:
                        continue
                   
                    q.append((next_row,next_col))
                    visits.add((next_row,next_col))
                    fresh_set.remove((next_row,next_col))
            

        if len(fresh_set)>0:
            return -1
        return minutes

        
                

