from collections import deque
class Solution:
    def maxDistance(self, grid: list[list[int]]) -> int:
        q=deque()
        rows,cols=len(grid),len(grid[0])

        for r in range(rows):
            for c in range(cols):
                if grid[r][c]==1:
                    q.append((r,c))

        if len(q)==rows*cols:
            return -1
        
        dist=0
        directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
        while q:
            size=len(q)
            dist+=1
            for _ in range(size):
                row,col=q.popleft()
                for dr,dc in directions:
                    nr=row+dr
                    nc=col+dc

                    if (0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 0):
                        grid[nr][nc]=1
                        q.append((nr,nc))
        return dist-1
                