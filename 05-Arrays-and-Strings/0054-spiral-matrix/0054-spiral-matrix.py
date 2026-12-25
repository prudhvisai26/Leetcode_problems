# 54. Spiral Matrix
# Difficulty: Medium
# Pattern: Matrix Traversal + Boundary Shrinking

# ---------------------------------------------------------
# 1. BRUTE FORCE APPROACH - VISITED MATRIX
# ---------------------------------------------------------
# 1. Create a visited matrix of the same dimensions.
# 2. Start traversal from the top-left corner.
# 3. Maintain four directions: Right, Down, Left and Up.
# 4. Whenever the next cell is outside the matrix or already
#    visited, change direction clockwise.
# 5. Continue until all elements have been visited.
#
# Time Complexity: O(m * n)
# Space Complexity: O(m * n) - Additional visited matrix.
#
# Bottleneck:
# We require an additional matrix to track visited cells.
# Instead, we can maintain four boundaries to identify
# the remaining unvisited portion of the matrix.

# ---------------------------------------------------------
# 2. OPTIMAL APPROACH - FOUR BOUNDARY TECHNIQUE
# ---------------------------------------------------------
# 1. Initialize four boundaries: top, bottom, left and right.
# 2. Traverse the top row from left to right and shrink top.
# 3. Traverse the right column from top to bottom and shrink right.
# 4. If rows remain, traverse the bottom row from right to left
#    and shrink bottom.
# 5. If columns remain, traverse the left column from bottom
#    to top and shrink left.
#
# Repeat until the boundaries cross each other.
#
# Core Intuition:
#
# Instead of marking individual cells as visited,
# eliminate an entire row or column after traversing it.
#
# Boundary Initialization:
#
# top = 0
# bottom = rows - 1
# left = 0
# right = cols - 1
#
# Traversal Order:
#
# Direction       Fixed Position    Boundary Update
# ------------------------------------------------
# Left to Right   Top Row           top += 1
# Top to Bottom   Right Column      right -= 1
# Right to Left   Bottom Row        bottom -= 1
# Bottom to Top   Left Column       left += 1
#
# Outer Loop Condition:
#
# left <= right and top <= bottom
#
# Time Complexity: O(m * n)
# Every element is visited exactly once.
#
# Auxiliary Space Complexity: O(1)
# Only four boundaries and loop variables are maintained.
#
# Output Space Complexity: O(m * n)
# Required to store the spiral traversal result.

# ---------------------------------------------------------
# 3. DRY RUN
# ---------------------------------------------------------
# matrix = [
#     [ 1,  2,  3,  4],
#     [ 5,  6,  7,  8],
#     [ 9, 10, 11, 12],
#     [13, 14, 15, 16]
# ]
#
# Initially:
# top = 0
# bottom = 3
# left = 0
# right = 3
# result = []
#
# ---------------- FIRST LAYER ----------------
#
# Step 1: Left to Right (Top Row)
#
# Elements: [1, 2, 3, 4]
# top += 1
# top = 1
#
# result = [1, 2, 3, 4]
#
# Step 2: Top to Bottom (Right Column)
#
# Elements: [8, 12, 16]
# right -= 1
# right = 2
#
# result = [1, 2, 3, 4, 8, 12, 16]
#
# Step 3: Right to Left (Bottom Row)
#
# Condition: top <= bottom -> 1 <= 3 -> True
# Elements: [15, 14, 13]
# bottom -= 1
# bottom = 2
#
# result = [1, 2, 3, 4, 8, 12, 16, 15, 14, 13]
#
# Step 4: Bottom to Top (Left Column)
#
# Condition: left <= right -> 0 <= 2 -> True
# Elements: [9, 5]
# left += 1
# left = 1
#
# Remaining Matrix:
#
# [
#     [ 6,  7],
#     [10, 11]
# ]
#
# Current Boundaries:
# top = 1, bottom = 2
# left = 1, right = 2
#
# ---------------- SECOND LAYER ----------------
#
# Step 1: Left to Right
# Elements: [6, 7]
# top = 2
#
# Step 2: Top to Bottom
# Elements: [11]
# right = 1
#
# Step 3: Right to Left
# Elements: [10]
# bottom = 1
#
# Step 4: Bottom to Top
# No remaining rows to traverse.
#
# Now top > bottom, so terminate the loop.
#
# Final Output:
# [1, 2, 3, 4, 8, 12, 16, 15, 14, 13, 9, 5, 6, 7, 11, 10]
#
# ---------------- EDGE CASE 1 ----------------
#
# Single Row:
#
# matrix = [[1, 2, 3, 4]]
#
# After traversing the top row:
# top = 1
# bottom = 0
#
# top <= bottom -> False
#
# Skip bottom row traversal to avoid duplicate elements.
#
# Output: [1, 2, 3, 4]
#
# ---------------- EDGE CASE 2 ----------------
#
# Single Column:
#
# matrix = [
#     [1],
#     [2],
#     [3],
#     [4]
# ]
#
# Top Row: [1]
# Right Column: [2, 3, 4]
#
# After shrinking the right boundary:
# left = 0
# right = -1
#
# left <= right -> False
#
# Skip left column traversal to avoid duplicate elements.
#
# Output: [1, 2, 3, 4]

# ---------------------------------------------------------
# 4. KEY TAKEAWAYS
# ---------------------------------------------------------
# - Use four boundaries for layer-by-layer matrix traversal.
# - No additional visited matrix is required.
# - Shrink each boundary immediately after traversal.
# - Use <= instead of < to include the remaining center cell.
# - Check top <= bottom before traversing the bottom row.
# - Check left <= right before traversing the left column.
# - Additional checks prevent duplicate traversal.
# - Works for both square and rectangular matrices.
# - Every element is visited exactly once.
# - Nested loops do not automatically imply O(n³).
#
# Matrix Indexing:
#
# matrix[row][col]
#
# Horizontal Traversal:
# Keep row fixed and change column.
#
# Vertical Traversal:
# Keep column fixed and change row.
#
# Python Range Revision:
#
# Forward traversal including right:
# range(left, right + 1)
#
# Forward traversal including bottom:
# range(top, bottom + 1)
#
# Reverse traversal including left:
# range(right, left - 1, -1)
#
# Reverse traversal including top:
# range(bottom, top - 1, -1)
#
# Pattern Recognition:
#
# Spiral Traversal       -> Four Boundaries
# Layer-by-Layer Matrix  -> Boundary Shrinking
# Rotate Matrix          -> Transpose + Reverse
# Connected Matrix Cells -> BFS / DFS
# Diagonal Traversal     -> Row and Column Relationships
#
# Memory Trick:
#
# RIGHT -> DOWN -> LEFT -> UP
#
# TOP++ -> RIGHT-- -> BOTTOM-- -> LEFT++

# ---------------------------------------------------------
# 5. IMPLEMENTATION
# ---------------------------------------------------------

class Solution:
    def spiralOrder(self, matrix: list[list[int]]) -> list[int]:
        rows, cols = len(matrix), len(matrix[0])

        top, bottom = 0, rows - 1
        left, right = 0, cols - 1

        result = []

        while top <= bottom and left <= right:

            # Traverse top row from left to right
            for col in range(left, right + 1):
                result.append(matrix[top][col])
            top += 1

            # Traverse right column from top to bottom
            for row in range(top, bottom + 1):
                result.append(matrix[row][right])
            right -= 1

            # Traverse bottom row from right to left
            if top <= bottom:
                for col in range(right, left - 1, -1):
                    result.append(matrix[bottom][col])
                bottom -= 1

            # Traverse left column from bottom to top
            if left <= right:
                for row in range(bottom, top - 1, -1):
                    result.append(matrix[row][left])
                left += 1

        return result