class Solution:
    def solve(self, board: List[List[str]]) -> None:
        #1x1,2x2
        rows,cols=len(board),len(board[0])
        q = deque()
        visits = set()
        if rows ==1:
            return 
        for i in range(cols):
            if board[0][i] =="O":
                q.append((0,i))
                visits.add((0,i))
            if board[rows-1][i] =="O":
                q.append((rows-1,i))
                visits.add((rows-1,i))
        if rows>2:
            for i in range(1,rows-1):
                if board[i][0] =="O":
                    q.append((i,0))
                    visits.add((i,0))
                if board[i][cols-1] =="O":
                    q.append((i,cols-1))
                    visits.add((i,cols-1))
        neighbors = [[0,1],[0,-1],[1,0],[-1,0]]
        while q:
            for i in range(len(q)):
                r,c = q.popleft()

                for nr,nc in neighbors:
                    new_row,new_col = r+nr,c+nc
                    if min(new_row,new_col)<0 or new_row>=rows or new_col>=cols or (new_row,new_col) in visits or board[new_row][new_col]=="X":
                        continue
                    visits.add((new_row,new_col))
                    q.append((new_row,new_col))
        
        for i in range(1,rows-1):
            for j in range(1,cols-1):
                if board[i][j] == "O" and (i,j) not in visits:
                    board[i][j] = "X"
                

                    
                
