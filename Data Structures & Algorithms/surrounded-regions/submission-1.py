class Solution:
    def solve(self, board: List[List[str]]) -> None:
        rows,cols = len(board),len(board[0])
        stack=[]
        visited=set()

        for i in range(rows):
            for j in range(cols):
                if board[i][j]=='O' and (i == 0  or j == 0 or i == rows-1 or j == cols-1):
                    visited.add((i,j))
                    stack.append((i,j))
        

        directions=[(1,0),(-1,0),(0,1),(0,-1)]

        while stack:
            curr_x,curr_y=stack.pop()

            for x,y in directions:
                new_x,new_y=curr_x+x,curr_y+y

                if new_x >= 0 and new_x < rows and new_y >= 0 and new_y < cols:
                    if (new_x,new_y) not in visited and board[new_x][new_y]=='O':
                        visited.add((new_x,new_y))
                        stack.append((new_x,new_y))

        for i in range(rows):
            for j in range(cols):
                if board[i][j] == 'O' and (i,j) not in visited:
                    board[i][j]='X'