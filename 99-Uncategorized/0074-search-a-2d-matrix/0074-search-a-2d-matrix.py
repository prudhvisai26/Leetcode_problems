# ============================================================
# 74. Search a 2D Matrix
# Difficulty: Medium
# Pattern: Binary Search | Virtual 1D Array
# ============================================================


# ------------------------------------------------------------
# 1. BRUTE FORCE APPROACH
# ------------------------------------------------------------
#
# Approach:
# 1. Calculate the number of rows and columns.
# 2. Traverse each row using an outer loop.
# 3. Traverse each column using an inner loop.
# 4. Return True if the target is found.
# 5. Return False if the target does not exist.
#
# Time Complexity: O(m * n)
# Space Complexity: O(1)
#
# Where:
# m = Number of rows
# n = Number of columns
#
# Bottleneck:
# We traverse every element without utilizing the
# sorted property of the matrix.


# ------------------------------------------------------------
# 2. OPTIMAL APPROACH - BINARY SEARCH ON VIRTUAL 1D ARRAY
# ------------------------------------------------------------
#
# Intuition:
# The matrix satisfies two important properties:
#
# 1. Each row is sorted in non-decreasing order.
# 2. The first element of each row is greater than
#    the last element of the previous row.
#
# Therefore, we can logically treat the entire matrix
# as a single sorted 1D array.
#
# Example:
#
# Matrix:
# [
#     [1,  3,  5,  7],
#     [10, 11, 16, 20],
#     [23, 30, 34, 60]
# ]
#
# Virtual 1D Array:
# [1, 3, 5, 7, 10, 11, 16, 20, 23, 30, 34, 60]
#
# We can perform a normal binary search without
# physically converting the matrix into a 1D array.
#
# Approach:
# 1. Calculate the number of rows and columns.
# 2. Initialize left = 0 and right = rows * cols - 1.
# 3. Calculate the middle index using binary search.
# 4. Convert the middle index into its corresponding
#    row and column indices.
# 5. Compare the matrix element with the target and
#    eliminate half of the search space.
#
# ------------------------------------------------------------
# IMPORTANT FORMULAS - 1D TO 2D CONVERSION
# ------------------------------------------------------------
#
# Total Elements = rows * cols
#
# Row Index    = mid // cols
# Column Index = mid % cols
#
# Current Element = matrix[mid // cols][mid % cols]
#
# ------------------------------------------------------------
# REVERSE FORMULA - 2D TO 1D CONVERSION
# ------------------------------------------------------------
#
# Index = rowIndex * cols + colIndex
#
# ------------------------------------------------------------
# WHY DO THESE FORMULAS WORK?
# ------------------------------------------------------------
#
# Integer Division (//):
# Determines how many complete rows exist before
# the current index.
#
# Modulo (%):
# Determines the remaining offset within the current row.
#
# Example:
#
# mid = 6
# cols = 4
#
# Row Index    = 6 // 4 = 1
# Column Index = 6 % 4  = 2
#
# matrix[1][2] = 16
#
# ------------------------------------------------------------
# INDEX MAPPING
# ------------------------------------------------------------
#
# Matrix:
#
# [ 1,  3,  5,  7]
# [10, 11, 16, 20]
# [23, 30, 34, 60]
#
# Corresponding 1D Indices:
#
# [ 0,  1,  2,  3]
# [ 4,  5,  6,  7]
# [ 8,  9, 10, 11]
#
# ------------------------------------------------------------
# Index | Index // 4 | Index % 4 | Matrix Position | Value
# ------------------------------------------------------------
#   0   |     0      |     0     | matrix[0][0]    |   1
#   1   |     0      |     1     | matrix[0][1]    |   3
#   2   |     0      |     2     | matrix[0][2]    |   5
#   3   |     0      |     3     | matrix[0][3]    |   7
#   4   |     1      |     0     | matrix[1][0]    |  10
#   5   |     1      |     1     | matrix[1][1]    |  11
#   6   |     1      |     2     | matrix[1][2]    |  16
#   7   |     1      |     3     | matrix[1][3]    |  20
#   8   |     2      |     0     | matrix[2][0]    |  23
#   9   |     2      |     1     | matrix[2][1]    |  30
#  10   |     2      |     2     | matrix[2][2]    |  34
#  11   |     2      |     3     | matrix[2][3]    |  60
# ------------------------------------------------------------
#
# Why use the number of columns instead of rows?
#
# Each complete row contains exactly cols elements.
# Therefore, dividing by cols determines the row,
# and taking modulo cols determines the column.
#
# Why use right = rows * cols - 1?
#
# The virtual array contains rows * cols elements.
# Since indexing starts from zero, the last valid
# index is rows * cols - 1.
#
# Why use left <= right?
#
# We are searching for an exact target using an
# inclusive search interval.
#
# Why avoid physically flattening the matrix?
#
# Flattening requires O(m * n) additional time and space.
# Virtual indexing allows direct access in O(1) time.
#
# Time Complexity: O(log(m * n))
#
# Total search space = m * n
#
# Each iteration eliminates half of the search space.
#
# O(log(m * n)) = O(log m + log n)
#
# Space Complexity: O(1)
#
# Only a constant number of variables are maintained.


# ------------------------------------------------------------
# 3. DRY RUN
# ------------------------------------------------------------
#
# EXAMPLE 1 - TARGET EXISTS
#
# matrix = [
#     [1,  3,  5,  7],
#     [10, 11, 16, 20],
#     [23, 30, 34, 60]
# ]
#
# target = 3
#
# rows = 3
# cols = 4
#
# left = 0
# right = 3 * 4 - 1 = 11
#
# ------------------------------------------------------------
# Left | Right | Mid | Row | Col | Value | Action
# ------------------------------------------------------------
#  0   |  11   |  5  |  1  |  1  |  11   | right = 4
#  0   |   4   |  2  |  0  |  2  |   5   | right = 1
#  0   |   1   |  0  |  0  |  0  |   1   | left = 1
#  1   |   1   |  1  |  0  |  1  |   3   | Return True
# ------------------------------------------------------------
#
# Iteration 1:
#
# mid = (0 + 11) // 2 = 5
#
# row = 5 // 4 = 1
# col = 5 % 4 = 1
#
# matrix[1][1] = 11
#
# 11 > 3
# Search towards the left.
# right = mid - 1 = 4
#
#
# Iteration 2:
#
# mid = (0 + 4) // 2 = 2
#
# row = 2 // 4 = 0
# col = 2 % 4 = 2
#
# matrix[0][2] = 5
#
# 5 > 3
# right = mid - 1 = 1
#
#
# Iteration 3:
#
# mid = (0 + 1) // 2 = 0
#
# row = 0 // 4 = 0
# col = 0 % 4 = 0
#
# matrix[0][0] = 1
#
# 1 < 3
# left = mid + 1 = 1
#
#
# Iteration 4:
#
# mid = (1 + 1) // 2 = 1
#
# row = 1 // 4 = 0
# col = 1 % 4 = 1
#
# matrix[0][1] = 3
#
# Target found.
#
# Final Output = True
#
#
# ------------------------------------------------------------
# EXAMPLE 2 - TARGET DOES NOT EXIST
# ------------------------------------------------------------
#
# target = 13
#
# ------------------------------------------------------------
# Left | Right | Mid | Row | Col | Value | Action
# ------------------------------------------------------------
#  0   |  11   |  5  |  1  |  1  |  11   | left = 6
#  6   |  11   |  8  |  2  |  0  |  23   | right = 7
#  6   |   7   |  6  |  1  |  2  |  16   | right = 5
# ------------------------------------------------------------
#
# left = 6
# right = 5
#
# Search space exhausted.
#
# Final Output = False


# ------------------------------------------------------------
# 4. EDGE CASES
# ------------------------------------------------------------
#
# Single element present:
# matrix = [[5]], target = 5
# Output = True
#
# Single element absent:
# matrix = [[5]], target = 3
# Output = False
#
# Single row:
# matrix = [[1, 3, 5, 7]], target = 5
# Output = True
#
# Single column:
# matrix = [[1], [3], [5], [7]], target = 3
# Output = True
#
# Target at the first position:
# matrix = [[1, 2], [3, 4]], target = 1
# Output = True
#
# Target at the last position:
# matrix = [[1, 2], [3, 4]], target = 4
# Output = True
#
# Target smaller than the minimum:
# matrix = [[1, 2], [3, 4]], target = 0
# Output = False
#
# Target greater than the maximum:
# matrix = [[1, 2], [3, 4]], target = 10
# Output = False
#
# Target between two rows:
# matrix = [[1, 3, 5], [10, 12, 15]], target = 7
# Output = False
#
# Negative numbers:
# matrix = [[-10, -5], [-2, 3]], target = -5
# Output = True


# ------------------------------------------------------------
# 5. KEY TAKEAWAYS
# ------------------------------------------------------------
#
# Pattern Recognition:
# - Sorted 2D matrix.
# - Every row is sorted.
# - First element of the next row is greater than
#   the last element of the previous row.
# - Matrix can be logically represented as a sorted array.
# - O(log(m * n)) time complexity requirement.
#
# Important Formulas:
#
# Total Elements = rows * cols
#
# Search Boundaries:
# left = 0
# right = rows * cols - 1
#
# 1D to 2D Conversion:
# row = index // cols
# col = index % cols
#
# 2D to 1D Conversion:
# index = row * cols + col
#
# Access Matrix Element:
# matrix[mid // cols][mid % cols]
#
# Python Alternative:
# row, col = divmod(mid, cols)
#
# Common Mistakes:
# - Using rows instead of cols during index conversion.
# - Initializing right = rows * cols.
# - Physically flattening the matrix.
# - Using left < right for an exact-match search
#   without checking the final candidate.
# - Comparing mid directly with the target.
# - Assuming every row-wise and column-wise sorted matrix
#   supports virtual 1D binary search.
#
# Memory Trick:
#
# Sorted Matrix -> Virtual Sorted Array
#
# Division (//) -> Row
# Modulo (%)    -> Column
#
# 1D to 2D -> Divide and Modulo
# 2D to 1D -> Multiply and Add
#
# Remember:
# Both conversion operations use the number of columns.


# ------------------------------------------------------------
# 6. OPTIMAL IMPLEMENTATION
# ------------------------------------------------------------

class Solution:
    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:
        rows, cols = len(matrix), len(matrix[0])

        # Treat the matrix as a virtual sorted 1D array.
        left, right = 0, rows * cols - 1

        while left <= right:
            mid = (left + right) // 2

            # Convert the virtual index into matrix coordinates.
            num = matrix[mid // cols][mid % cols]

            if num == target:
                return True
            elif num < target:
                left = mid + 1
            else:
                right = mid - 1

        return False