from collections import deque
class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        queue = deque()
        rows,cols=len(grid),len(grid[0])
        
        fresh=0
        for i in range(rows):
            for j in range(cols):
                if grid[i][j]==2:
                    queue.append((i,j))
                elif grid[i][j]==1:
                    fresh+=1

        level=0
        directions=[(0,1),(0,-1),(1,0),(-1,0)]

        while queue and fresh > 0:
            for _ in range(len(queue)):
                curr_x,curr_y = queue.popleft()

                for x,y in directions:
                    new_x,new_y = curr_x+x,curr_y+y

                    if new_x >= 0 and new_x < rows and new_y >= 0 and new_y < cols:
                        if grid[new_x][new_y]==1:
                            grid[new_x][new_y]=2
                            fresh-=1
                            queue.append((new_x,new_y))
            level +=1
        
        return level if fresh == 0 else -1