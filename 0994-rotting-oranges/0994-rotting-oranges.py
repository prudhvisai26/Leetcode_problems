# ============================================================
# 994. Rotting Oranges
# Difficulty: Medium
# Pattern: Graph + Multi-Source BFS + Level Order Traversal
# ============================================================

# 1. BRUTE FORCE APPROACH - MATRIX SIMULATION
# ------------------------------------------------------------
# 1. Traverse the entire matrix to identify rotten oranges.
# 2. Check all four neighbors of every rotten orange.
# 3. Store newly infected oranges separately to prevent
#    spreading multiple times within the same minute.
# 4. Update the matrix and increment minutes after each round.
# 5. Repeat until no more oranges can become rotten.
#
# Time Complexity: O((M * N)²) worst case
# Space Complexity: O(M * N)
#
# Bottleneck:
# Repeatedly scanning the entire matrix for every minute.


# 2. OPTIMAL APPROACH - MULTI-SOURCE BFS
# ------------------------------------------------------------
# 1. Traverse the matrix and insert all initially rotten
#    oranges into the queue while counting fresh oranges.
# 2. Perform BFS while the queue is non-empty and fresh
#    oranges remain.
# 3. Capture the queue size to process one minute at a time.
# 4. Explore all four neighbors, immediately mark fresh
#    oranges as rotten and decrement the fresh count.
# 5. Increment minutes after processing each BFS level and
#    return -1 if any fresh oranges remain.
#
# Important Conditions:
#
# grid[r][c] == 0 -> Empty cell
# grid[r][c] == 1 -> Fresh orange
# grid[r][c] == 2 -> Rotten orange
#
# Four Directions:
# Up    -> (-1, 0)
# Down  -> (1, 0)
# Left  -> (0, -1)
# Right -> (0, 1)
#
# Neighbor Coordinates:
# nr = row + dr
# nc = col + dc
#
# Boundary Check:
# 0 <= nr < rows and 0 <= nc < cols
#
# BFS Condition:
# while queue and fresh > 0
#
# Time Complexity: O(M * N)
# Initial matrix traversal -> O(M * N)
# BFS traversal            -> O(M * N)
#
# Space Complexity: O(M * N)
# Queue may contain all cells in the worst case.
# No separate visited array is required.
#
# M = Number of rows
# N = Number of columns


# 3. DRY RUN
# ------------------------------------------------------------
# Example 1:
#
# Input:
# grid = [
#     [2,1,1],
#     [1,1,0],
#     [0,1,1]
# ]
#
# Initially:
# queue = [(0,0)]
# fresh = 6
# minutes = 0
#
# ------------------------------------------------------------
# Minute 1:
#
# size = 1
#
# Pop (0,0)
#     Up    -> (-1,0) Out of bounds
#     Down  -> (1,0)  Fresh -> Rotten
#     Left  -> (0,-1) Out of bounds
#     Right -> (0,1)  Fresh -> Rotten
#
# queue = [(1,0),(0,1)]
# fresh = 4
# minutes = 1
#
# Grid:
# [
#     [2,2,1],
#     [2,1,0],
#     [0,1,1]
# ]
#
# ------------------------------------------------------------
# Minute 2:
#
# size = 2
#
# Pop (1,0)
#     Infect (1,1)
#
# Pop (0,1)
#     Infect (0,2)
#     (1,1) is already rotten, so skip it.
#
# queue = [(1,1),(0,2)]
# fresh = 2
# minutes = 2
#
# Grid:
# [
#     [2,2,2],
#     [2,2,0],
#     [0,1,1]
# ]
#
# ------------------------------------------------------------
# Minute 3:
#
# size = 2
#
# Pop (1,1)
#     Infect (2,1)
#
# Pop (0,2)
#     No fresh neighbors.
#
# queue = [(2,1)]
# fresh = 1
# minutes = 3
#
# Grid:
# [
#     [2,2,2],
#     [2,2,0],
#     [0,2,1]
# ]
#
# ------------------------------------------------------------
# Minute 4:
#
# size = 1
#
# Pop (2,1)
#     Infect (2,2)
#
# queue = [(2,2)]
# fresh = 0
# minutes = 4
#
# Grid:
# [
#     [2,2,2],
#     [2,2,0],
#     [0,2,2]
# ]
#
# fresh == 0 -> Terminate BFS
#
# Output: 4
#
# ------------------------------------------------------------
# Complete Dry Run Table:
#
# Minute | Size | Newly Rotten    | Fresh Remaining
# -------|------|-----------------|----------------
#   0    |  -   | (0,0) initially |       6
#   1    |  1   | (1,0),(0,1)     |       4
#   2    |  2   | (1,1),(0,2)     |       2
#   3    |  2   | (2,1)           |       1
#   4    |  1   | (2,2)           |       0
#
# ------------------------------------------------------------
# Example 2: Multiple Starting Points
#
# Input:
# [
#     [2,1,1],
#     [1,1,1],
#     [1,1,2]
# ]
#
# Initially:
# queue = [(0,0),(2,2)]
# fresh = 7
#
# Minute 1:
# (0,0) -> Infect (1,0),(0,1)
# (2,2) -> Infect (1,2),(2,1)
#
# fresh = 3
#
# [
#     [2,2,1],
#     [2,1,2],
#     [1,2,2]
# ]
#
# Minute 2:
# Infect (2,0),(1,1),(0,2)
#
# fresh = 0
#
# [
#     [2,2,2],
#     [2,2,2],
#     [2,2,2]
# ]
#
# Output: 2


# 4. EDGE CASES
# ------------------------------------------------------------
# No Fresh Oranges:
# [[0,2]] -> 0
#
# Only Empty Cells:
# [[0,0],[0,0]] -> 0
#
# No Rotten Oranges:
# [[1,1],[1,1]] -> -1
#
# Single Fresh Orange:
# [[1]] -> -1
#
# Single Rotten Orange:
# [[2]] -> 0
#
# Unreachable Fresh Orange:
# [[2,1,1],
#  [0,1,1],
#  [1,0,1]] -> -1
#
# Multiple Rotten Oranges:
# [[2,1,1],
#  [1,1,1],
#  [1,1,2]] -> 2
#
# Single Row:
# [[2,1,1,1]] -> 3
#
# Shared Fresh Neighbor:
# [[2,1,2]] -> 1


# 5. KEY TAKEAWAYS
# ------------------------------------------------------------
# - Minimum time with equal movement cost -> BFS.
# - Multiple starting points -> Multi-Source BFS.
# - Collect all starting points before beginning BFS.
# - Capture queue size to ensure simultaneous spreading.
# - One BFS level represents one minute.
# - Mark oranges rotten when inserting into the queue.
# - Immediate marking prevents duplicate processing.
# - Decrement fresh count exactly once per infected orange.
# - Stop BFS when no fresh oranges remain.
# - Remaining fresh oranges indicate unreachable cells.
#
# Memory Trick:
# Initial Traversal -> Collect sources and count fresh cells.
# While Loop        -> Controls minutes.
# First For Loop    -> Processes current minute's oranges.
# Second For Loop   -> Explores four neighbors.
#
# Pattern Connection:
# LC 102 -> BFS level represents tree depth.
# LC 200 -> Mark cells visited using the original matrix.
# LC 994 -> BFS level represents elapsed time.


# 6. OPTIMAL IMPLEMENTATION
# ------------------------------------------------------------

from collections import deque

class Solution:
    def orangesRotting(self, grid: list[list[int]]) -> int:
        rows, cols = len(grid), len(grid[0])
        fresh, minutes = 0, 0

        directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
        queue = deque()

        # Collect all starting points and count fresh oranges
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 2:
                    queue.append((r, c))
                elif grid[r][c] == 1:
                    fresh += 1

        while queue and fresh > 0:
            size = len(queue)

            # Process one minute at a time
            for _ in range(size):
                row, col = queue.popleft()

                for dr, dc in directions:
                    nr = row + dr
                    nc = col + dc

                    if (0 <= nr < rows and
                        0 <= nc < cols and
                        grid[nr][nc] == 1):

                        # Mark immediately to prevent duplicate infection
                        grid[nr][nc] = 2
                        fresh -= 1
                        queue.append((nr, nc))

            minutes += 1

        return minutes if fresh == 0 else -1