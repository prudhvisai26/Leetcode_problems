# 48. Rotate Image
# Difficulty: Medium
# Pattern: Matrix Manipulation - Transpose + Reverse

# ---------------------------------------------------------
# 1. BRUTE FORCE APPROACH - ADDITIONAL MATRIX
# ---------------------------------------------------------
# 1. Create a new matrix of size n x n.
# 2. Traverse every element of the original matrix.
# 3. Calculate its new position after rotating 90° clockwise.
# 4. Store each element at its corresponding new position.
# 5. Copy the rotated matrix back into the original matrix.
#
# Rotation Formula:
#
# rotated[j][n - 1 - i] = matrix[i][j]
#
# Time Complexity: O(n²)
# Space Complexity: O(n²) - Additional matrix.
#
# Bottleneck:
# We require an additional matrix to store rotated elements.
# The problem requires modifying the original matrix in-place.

# ---------------------------------------------------------
# 2. OPTIMAL APPROACH - TRANSPOSE + REVERSE
# ---------------------------------------------------------
# 1. Find the size of the square matrix.
# 2. Traverse only the lower triangular portion of the matrix.
# 3. Swap matrix[i][j] with matrix[j][i] to transpose it.
# 4. Reverse every row of the transposed matrix.
# 5. The original matrix is now rotated 90° clockwise.
#
# Mathematical Intuition:
#
# Step 1: Transpose
#
# (i, j) -> (j, i)
#
# Step 2: Reverse Each Row
#
# (j, i) -> (j, n - 1 - i)
#
# Final Transformation:
#
# (i, j) -> (j, n - 1 - i)
#
# This is exactly the formula for a 90° clockwise rotation.
#
# Why range(i)?
#
# We only traverse elements below the main diagonal.
#
# For every position:
# matrix[i][j] is swapped with matrix[j][i].
#
# If we traverse the entire matrix, every pair will be
# swapped twice, restoring the original matrix.
#
# Main Diagonal:
# i == j
#
# Lower Triangle:
# i > j
#
# Upper Triangle:
# i < j
#
# Time Complexity:
#
# Transpose        -> O(n²)
# Reverse Each Row -> O(n²)
#
# Total            -> O(n²) + O(n²) = O(n²)
#
# Space Complexity: O(1)
# All operations are performed in-place.

# ---------------------------------------------------------
# 3. DRY RUN
# ---------------------------------------------------------
# matrix = [
#     [1, 2, 3],
#     [4, 5, 6],
#     [7, 8, 9]
# ]
#
# n = 3
#
# ---------------- STEP 1: TRANSPOSE ----------------
#
# i = 0
# j in range(0)
#
# No elements to swap.
#
# i = 1
# j = 0
#
# Swap matrix[1][0] and matrix[0][1]
# Swap 4 and 2
#
# [
#     [1, 4, 3],
#     [2, 5, 6],
#     [7, 8, 9]
# ]
#
# i = 2
# j = 0
#
# Swap matrix[2][0] and matrix[0][2]
# Swap 7 and 3
#
# [
#     [1, 4, 7],
#     [2, 5, 6],
#     [3, 8, 9]
# ]
#
# i = 2
# j = 1
#
# Swap matrix[2][1] and matrix[1][2]
# Swap 8 and 6
#
# [
#     [1, 4, 7],
#     [2, 5, 8],
#     [3, 6, 9]
# ]
#
# Transpose Completed.
#
# ---------------- STEP 2: REVERSE ROWS ----------------
#
# Row 0:
# [1, 4, 7] -> [7, 4, 1]
#
# Row 1:
# [2, 5, 8] -> [8, 5, 2]
#
# Row 2:
# [3, 6, 9] -> [9, 6, 3]
#
# Final Matrix:
#
# [
#     [7, 4, 1],
#     [8, 5, 2],
#     [9, 6, 3]
# ]
#
# Original matrix is modified in-place.
#
# ---------------- EDGE CASE 1 ----------------
#
# Single Element Matrix:
#
# matrix = [[5]]
#
# No transpose swaps required.
# Reversing a single element keeps it unchanged.
#
# Output: [[5]]
#
# ---------------- EDGE CASE 2 ----------------
#
# matrix = [
#     [1, 2],
#     [3, 4]
# ]
#
# After Transpose:
#
# [
#     [1, 3],
#     [2, 4]
# ]
#
# After Reversing Each Row:
#
# [
#     [3, 1],
#     [4, 2]
# ]

# ---------------------------------------------------------
# 4. KEY TAKEAWAYS
# ---------------------------------------------------------
# - Transpose converts rows into columns.
# - Reverse each row after transposing for clockwise rotation.
# - Traverse only one triangular portion of the matrix.
# - Diagonal elements remain unchanged during transpose.
# - Use Python tuple unpacking for in-place swapping.
# - Use reverse() to reverse each row in-place.
# - Avoid slicing [::-1] when constant auxiliary space
#   is required because slicing creates a new list.
# - No return statement is required.
# - This transpose implementation assumes a square matrix.
#
# Important Matrix Rotation Formulas:
#
# Transpose:
# (i, j) -> (j, i)
#
# 90° Clockwise:
# (i, j) -> (j, n - 1 - i)
#
# 90° Anticlockwise:
# (i, j) -> (n - 1 - j, i)
#
# 180° Rotation:
# (i, j) -> (n - 1 - i, n - 1 - j)
#
# Horizontal Flip (Left to Right):
# (i, j) -> (i, n - 1 - j)
#
# Vertical Flip (Top to Bottom):
# (i, j) -> (n - 1 - i, j)
#
# Rotation Techniques:
#
# 90° Clockwise:
# Transpose + Reverse Each Row
#
# 90° Anticlockwise:
# Transpose + Reverse Order of Rows
#
# 180° Rotation:
# Reverse Each Row + Reverse Order of Rows
#
# Main Diagonal:
# i == j
#
# Secondary Diagonal:
# i + j == n - 1
#
# Lower Triangle:
# j in range(i)
#
# Upper Triangle:
# j in range(i + 1, n)
#
# Memory Trick:
#
# CLOCKWISE     -> TRANSPOSE + REVERSE EACH ROW
# ANTICLOCKWISE -> TRANSPOSE + REVERSE ROW ORDER

# ---------------------------------------------------------
# 5. IMPLEMENTATION
# ---------------------------------------------------------

class Solution:
    def rotate(self, matrix: list[list[int]]) -> None:
        n = len(matrix)

        # Transpose the matrix
        for i in range(n):
            for j in range(i):
                matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]

        # Reverse each row in-place
        for row in matrix:
            row.reverse()