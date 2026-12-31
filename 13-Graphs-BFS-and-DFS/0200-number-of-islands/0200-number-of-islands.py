# ============================================================
# 200. Number of Islands
# Difficulty: Medium
# Pattern: Graph + DFS + Connected Components + Flood Fill
# ============================================================

# 1. BRUTE FORCE APPROACH - DFS + VISITED ARRAY
# ------------------------------------------------------------
# 1. Initialize a visited matrix of size M x N with False.
# 2. Traverse every cell using two nested loops.
# 3. Whenever an unvisited land cell is encountered,
#    increment the island count.
# 4. Perform DFS in all four directions and mark every
#    connected land cell as visited.
# 5. Return the total number of connected components.
#
# Time Complexity: O(M * N)
# Space Complexity: O(M * N)
#
# Visited Matrix: O(M * N)
# Recursion Stack: O(M * N) worst case
#
# Bottleneck:
# Additional memory required to maintain the visited matrix.


# 2. OPTIMAL APPROACH - IN-PLACE DFS
# ------------------------------------------------------------
# 1. Initialize rows, columns and island count.
# 2. Traverse the entire matrix using nested loops.
# 3. Whenever a land cell "1" is encountered, increment
#    the count and initiate DFS.
# 4. Convert the current land cell into water "0" before
#    recursively exploring all four directions.
# 5. Return the final island count.
#
# Important Conditions:
#
# Boundary Check:
# 0 <= row < rows and 0 <= col < cols
#
# Water / Already Visited:
# grid[row][col] == "0"
#
# Mark Visited:
# grid[row][col] = "0"
#
# Four Directions:
# Up    -> (row - 1, col)
# Down  -> (row + 1, col)
# Left  -> (row, col - 1)
# Right -> (row, col + 1)
#
# Time Complexity: O(M * N)
# Every cell is scanned, and each land cell is marked once.
#
# Space Complexity: O(M * N) worst case
# Visited Matrix: O(1) additional space
# Recursion Stack: O(M * N)
#
# M = Number of rows
# N = Number of columns


# 3. DRY RUN
# ------------------------------------------------------------
# Input:
#
# grid = [
#     ["1","1","0","0","0"],
#     ["1","1","0","0","0"],
#     ["0","0","1","0","0"],
#     ["0","0","0","1","1"]
# ]
#
# Initially:
# rows = 4
# cols = 5
# count = 0
#
# ------------------------------------------------------------
# Step 1: Encounter grid[0][0] == "1"
#
# count = 1
#
# Recursive Call Flow:
#
# dfs(0,0)
#     Mark (0,0) as "0"
#
#     dfs(-1,0) -> Out of bounds
#
#     dfs(1,0)
#         Mark (1,0) as "0"
#
#         dfs(0,0)  -> Already visited
#         dfs(2,0)  -> Water
#         dfs(1,-1) -> Out of bounds
#
#         dfs(1,1)
#             Mark (1,1) as "0"
#
#             dfs(0,1)
#                 Mark (0,1) as "0"
#                 All neighbors invalid or visited
#                 Return
#
#             dfs(2,1) -> Water
#             dfs(1,0) -> Already visited
#             dfs(1,2) -> Water
#             Return
#
#         Return
#
#     dfs(0,-1) -> Out of bounds
#     dfs(0,1)  -> Already visited
#     Return
#
# Grid after first DFS:
#
# [
#     ["0","0","0","0","0"],
#     ["0","0","0","0","0"],
#     ["0","0","1","0","0"],
#     ["0","0","0","1","1"]
# ]
#
# ------------------------------------------------------------
# Step 2: Encounter grid[2][2] == "1"
#
# count = 2
#
# dfs(2,2)
#     Mark (2,2) as "0"
#     All four neighbors are water.
#     Return
#
# Grid after second DFS:
#
# [
#     ["0","0","0","0","0"],
#     ["0","0","0","0","0"],
#     ["0","0","0","0","0"],
#     ["0","0","0","1","1"]
# ]
#
# ------------------------------------------------------------
# Step 3: Encounter grid[3][3] == "1"
#
# count = 3
#
# dfs(3,3)
#     Mark (3,3) as "0"
#     dfs(3,4)
#         Mark (3,4) as "0"
#         Return
#     Return
#
# Final Grid:
#
# [
#     ["0","0","0","0","0"],
#     ["0","0","0","0","0"],
#     ["0","0","0","0","0"],
#     ["0","0","0","0","0"]
# ]
#
# DFS Start | Connected Land Cells          | Count
# ----------|-------------------------------|-------
# (0,0)     | (0,0), (1,0), (1,1), (0,1)   | 1
# (2,2)     | (2,2)                         | 2
# (3,3)     | (3,3), (3,4)                  | 3
#
# Output: 3


# 4. EDGE CASES
# ------------------------------------------------------------
# Single Land Cell:
# [["1"]] -> 1
#
# Single Water Cell:
# [["0"]] -> 0
#
# All Water:
# [["0","0"],
#  ["0","0"]] -> 0
#
# All Land:
# [["1","1"],
#  ["1","1"]] -> 1
#
# Diagonally Connected Land:
# [["1","0"],
#  ["0","1"]] -> 2
#
# Single Row:
# [["1","0","1","1","0","1"]] -> 3
#
# Single Column:
# [["1"],
#  ["0"],
#  ["1"]] -> 2


# 5. KEY TAKEAWAYS
# ------------------------------------------------------------
# - Matrix problems can be represented as implicit graphs.
# - Every land cell represents a vertex.
# - Adjacent land cells represent connected vertices.
# - Every island represents a connected component.
# - Increment count only when discovering a new island.
# - Mark visited BEFORE exploring neighboring cells.
# - Modify the original grid to eliminate the visited matrix.
# - Explore only four directions because diagonals are invalid.
# - Grid values are strings "1" and "0".
# - DFS does not need to return a calculated value.
#
# Memory Trick:
# Outer Loop -> Discover a new island.
# Count      -> Record the island.
# DFS        -> Explore the entire island.
# Mark "0"   -> Prevent revisiting.
#
# Pattern Identification:
# Count separate groups -> Connected Components.
# Explore connected cells -> DFS / BFS.
# Convert connected cells -> Flood Fill.


# 6. OPTIMAL IMPLEMENTATION
# ------------------------------------------------------------

class Solution:
    def numIslands(self, grid: list[list[str]]) -> int:
        rows, cols = len(grid), len(grid[0])
        count = 0

        def dfs(row, col):
            if not (0 <= row < rows and 0 <= col < cols):
                return

            if grid[row][col] == "0":
                return

            # Mark visited before exploring neighbors
            grid[row][col] = "0"

            dfs(row - 1, col)
            dfs(row + 1, col)
            dfs(row, col - 1)
            dfs(row, col + 1)

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == "1":
                    count += 1
                    dfs(r, c)

        return count