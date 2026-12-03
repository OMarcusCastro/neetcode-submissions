class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        def bfs(grid,q):
            neighbors = [[1,0],[-1,0],[0,1],[0,-1]]
            distance = 0
            visit = set()
            INF = 2**31-1
            while q:
                         
                for i in range(len(q)):
                    r,c = q.popleft()
                    grid[r][c]=min(distance,grid[r][c])
                    visit.add((r,c))

                    for nr, nc in neighbors:
                        new_r, new_c = r + nr, c + nc

                        if min(new_r,new_c)<0 or new_r>=len(grid) or new_c>=len(grid[0]) or grid[new_r][new_c]<1 or (new_r,new_c) in visit or grid[new_r][new_c]<INF:
                            continue
                        q.append((new_r,new_c))
                        visit.add((new_r,new_c))
                distance+=1

            return grid

        q = deque()
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j]==0: 
                    q.append((i,j))
        bfs(grid,q)

        # return grid
                    

                    


