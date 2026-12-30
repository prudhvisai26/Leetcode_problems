# ============================================================
# 987. Vertical Order Traversal of a Binary Tree
# Difficulty: Hard
# Pattern: BFS + HashMap + Coordinate Mapping + Sorting
# ============================================================

# 1. BRUTE FORCE APPROACH - REPEATED TREE TRAVERSAL
# ------------------------------------------------------------
# 1. Traverse the tree to find minimum and maximum columns.
# 2. Iterate through every column from minimum to maximum.
# 3. Traverse the entire tree for each column.
# 4. Collect matching nodes as (row, value) tuples.
# 5. Sort the tuples and append their values to the result.
#
# Time Complexity: O(n²) worst case.
# Space Complexity: O(n)
#
# Bottleneck:
# Repeatedly traversing the entire tree for each column.


# 2. OPTIMAL APPROACH - BFS + HASHMAP + SORTING
# ------------------------------------------------------------
# 1. Initialize a queue with (root, 0, 0).
# 2. Maintain a dictionary with column as the key and
#    a list of (row, node.val) tuples as the value.
# 3. Perform BFS and update coordinates for both children.
# 4. Sort dictionary keys to process columns left to right.
# 5. Sort tuples within each column and extract node values.
#
# Important Formulas:
#
# Root        = (0, 0)
# Left Child  = (row + 1, col - 1)
# Right Child = (row + 1, col + 1)
#
# Sorting Priority:
# Column -> Row -> Node Value
#
# Time Complexity: O(n log n)
# BFS Traversal: O(n)
# Sorting Columns: O(c log c)
# Sorting Tuples: O(n log n) worst case
#
# Space Complexity: O(n)
# Queue + Dictionary + Sorting Space
#
# n = Number of nodes
# c = Number of distinct columns


# 3. DRY RUN
# ------------------------------------------------------------
# Input: root = [10,2,3,4,6,5,7]
#
#                 10
#               /    \
#              2      3
#             / \    / \
#            4   6  5   7
#
# Initial Queue = [(10,0,0)]
# Dictionary = {}
#
# Node | Row | Col | Dictionary Entry Updated
# -----|-----|-----|--------------------------------
#  10  |  0  |  0  |  0: [(0,10)]
#   2  |  1  | -1  | -1: [(1,2)]
#   3  |  1  |  1  |  1: [(1,3)]
#   4  |  2  | -2  | -2: [(2,4)]
#   6  |  2  |  0  |  0: [(0,10),(2,6)]
#   5  |  2  |  0  |  0: [(0,10),(2,6),(2,5)]
#   7  |  2  |  2  |  2: [(2,7)]
#
# Final Dictionary:
#
# {
#      0: [(0,10), (2,6), (2,5)],
#     -1: [(1,2)],
#      1: [(1,3)],
#     -2: [(2,4)],
#      2: [(2,7)]
# }
#
# Sorted Keys = [-2,-1,0,1,2]
#
# Column | Sorted Tuples          | Extracted Values
# -------|------------------------|------------------
#   -2   | [(2,4)]                | [4]
#   -1   | [(1,2)]                | [2]
#    0   | [(0,10),(2,5),(2,6)]   | [10,5,6]
#    1   | [(1,3)]                | [3]
#    2   | [(2,7)]                | [7]
#
# Nodes 5 and 6 share the same row and column.
# Therefore, they are sorted by their values.
#
# Output: [[4],[2],[10,5,6],[3],[7]]


# 4. EDGE CASES
# ------------------------------------------------------------
# Single Node:
# [1] -> [[1]]
#
# Left Skewed Tree:
# [3,2,null,1] -> [[1],[2],[3]]
#
# Right Skewed Tree:
# [1,null,2,null,3] -> [[1],[2],[3]]
#
# Same Row and Column:
# [1,2,3,4,6,5,7] -> [[4],[2],[1,5,6],[3],[7]]
#
# Duplicate Values:
# [1,1,1] -> [[1],[1],[1]]
#
# Different Rows in Same Column:
# [3,9,20,null,null,15,7] -> [[9],[3,15],[20],[7]]


# 5. KEY TAKEAWAYS
# ------------------------------------------------------------
# - Vertical traversal -> Coordinate mapping.
# - Group nodes using column as the dictionary key.
# - Store (row, value) to preserve sorting priority.
# - Python sorts tuples lexicographically by default.
# - Sort dictionary keys to process columns left to right.
# - No need for size = len(q) because row is tracked explicitly.
#
# Memory Trick:
# LC 102 -> Group nodes by ROW.
# LC 199 -> Last node of each ROW.
# LC 987 -> Group nodes by COLUMN.
#
# Left Child  -> Row increases, Column decreases.
# Right Child -> Row increases, Column increases.
#
# Sorting Priority -> Column, Row, Value.


# 6. OPTIMAL IMPLEMENTATION
# ------------------------------------------------------------

from collections import deque, defaultdict

class Solution:
    def verticalTraversal(self, root: TreeNode | None) -> list[list[int]]:
        if not root:
            return []

        q = deque([(root, 0, 0)])
        columns = defaultdict(list)
        ans = []

        while q:
            node, row, col = q.popleft()

            # Group nodes by column
            columns[col].append((row, node.val))

            if node.left:
                q.append((node.left, row + 1, col - 1))

            if node.right:
                q.append((node.right, row + 1, col + 1))

        for col in sorted(columns):
            # Sort by row first and value second
            columns[col].sort()

            temp = []
            for row, val in columns[col]:
                temp.append(val)

            ans.append(temp)

        return ans