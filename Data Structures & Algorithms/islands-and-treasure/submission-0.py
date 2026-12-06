from collections import deque
class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        visited=set()
        rows,cols=len(grid),len(grid[0])

        queue=deque([(i,j) for i in range(rows) for j in range(cols) if grid[i][j]==0])

        levels=1
        directions=[(1,0),(-1,0),(0,1),(0,-1)]

        while queue:

            for _ in range(len(queue)):
                curr_x,curr_y=queue.popleft()

                for x,y in directions:
                    new_x,new_y=curr_x+x,curr_y+y
                
                    if new_x >= 0 and new_x < rows:
                        if new_y >= 0 and new_y < cols:

                            if grid[new_x][new_y] == 2147483647:
                                grid[new_x][new_y]=levels
                                queue.append((new_x,new_y))

            levels+=1