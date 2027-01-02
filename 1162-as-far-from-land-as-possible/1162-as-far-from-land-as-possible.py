from collections import deque

# LeetCode 1162 - As Far from Land as Possible
# Pattern: Multi-Source BFS
#
# 1. BRUTE FORCE - BFS FROM EACH WATER CELL
# Run a separate BFS from every water cell. Stop each search when
# it first reaches land, then take the largest of those distances.
# Time: O(n^4) | Auxiliary space: O(n^2) for an n x n grid.
# The searches can repeatedly visit the same cells.
#
# 2. OPTIMAL APPROACH - MULTI-SOURCE BFS
# Put all land cells in the queue at distance 0.
# Expand one level at a time in the four cardinal directions.
# The first time BFS reaches a water cell, it has found that
# cell's shortest distance to any land cell.
# Mark water cells when enqueuing them to avoid duplicate visits.
# The last level processed gives the maximum distance.
# Time: O(n^2) | Auxiliary space: O(n^2) for the queue.
# This implementation modifies the input grid in place.
#
# 3. DRY RUN
# grid = [[1,0,1], [0,0,0], [1,0,1]]
#
# Layer processed       | Cells                        | dist after increment
# ----------------------|------------------------------|---------------------
# Land, distance 0      | (0,0), (0,2), (2,0), (2,2)   | 1
# Water, distance 1     | (1,0), (0,1), (1,2), (2,1)   | 2
# Water, distance 2     | (1,1)                        | 3
#
# Return dist - 1 = 2 because the land layer counts as distance 0.
#
# 4. EDGE CASES
# All water: [[0,0],[0,0]] -> -1
# All land:  [[1,1],[1,1]] -> -1
# One land:  [[1,0],[0,0]] -> 2
#
# 5. KEY TAKEAWAYS
# Nearest of multiple starting points -> Start BFS from all of them.
# As in LC 994, take the queue size before processing each layer.
# LC 1162 asks for the largest distance found across the water cells.
#
# 6. IMPLEMENTATION

class Solution:
    def maxDistance(self, grid: list[list[int]]) -> int:
        rows, cols = len(grid), len(grid[0])
        queue = deque()
        directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

        for row in range(rows):
            for col in range(cols):
                if grid[row][col] == 1:
                    queue.append((row, col))

        if not queue or len(queue) == rows * cols:
            return -1

        dist = 0

        while queue:
            layer_size = len(queue)
            dist += 1

            for _ in range(layer_size):
                row, col = queue.popleft()

                for dr, dc in directions:
                    nr, nc = row + dr, col + dc

                    if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 0:
                        # Mark on enqueue so each water cell is added once.
                        grid[nr][nc] = 1
                        queue.append((nr, nc))

        return dist - 1