# ============================================================
# 98. Validate Binary Search Tree
# Difficulty: Medium
# Pattern: BST + Top-Down DFS + Boundaries
# ============================================================

# 1. BRUTE FORCE APPROACH - INORDER TRAVERSAL
# ------------------------------------------------------------
# 1. Perform inorder traversal (Left -> Root -> Right).
# 2. Store all node values in an array.
# 3. Traverse the array starting from index 1.
# 4. If the current value is less than or equal to the previous
#    value, return False.
# 5. Otherwise, return True after completing the traversal.
#
# Important Property:
# Inorder traversal of a valid BST is strictly increasing.
#
# Time Complexity: O(n)
# Space Complexity: O(n)
#
# Bottleneck:
# Additional array required to store all node values.


# 2. OPTIMAL APPROACH - DFS WITH BOUNDARIES
# ------------------------------------------------------------
# 1. Initialize lower and upper boundaries to negative
#    infinity and positive infinity.
# 2. Return True if the current node is None.
# 3. Return False if the current value violates its boundaries.
# 4. Recursively validate the left and right subtrees using
#    their respective updated boundaries.
# 5. Return True only when both subtrees are valid.
#
# Important Formulas:
#
# Current Node:
# lower < node.val < upper
#
# Left Subtree:
# (lower, node.val)
#
# Right Subtree:
# (node.val, upper)
#
# Time Complexity: O(n)
# Every node is visited at most once.
#
# Space Complexity: O(h) recursion stack
# Balanced Tree: O(log n)
# Skewed Tree: O(n)


# 3. DRY RUN
# ------------------------------------------------------------
# Example 1:
# Input: root = [2,1,3]
#
#             2
#            / \
#           1   3
#
# Recursive Call Flow:
#
# dfs(2, -inf, inf)
#     -inf < 2 < inf -> True
#
#     dfs(1, -inf, 2)
#         -inf < 1 < 2 -> True
#         dfs(None, -inf, 1) -> True
#         dfs(None, 1, 2)    -> True
#         return True and True -> True
#
#     dfs(3, 2, inf)
#         2 < 3 < inf -> True
#         dfs(None, 2, 3)   -> True
#         dfs(None, 3, inf) -> True
#         return True and True -> True
#
#     return True and True -> True
#
# Output: True
#
# ------------------------------------------------------------
# Example 2:
# Input: root = [10,5,15,null,null,6,20]
#
#              10
#             /  \
#            5    15
#                /  \
#               6    20
#
# Recursive Call Flow:
#
# dfs(10, -inf, inf)
#     -inf < 10 < inf -> True
#
#     dfs(5, -inf, 10)
#         -inf < 5 < 10 -> True
#         dfs(None, -inf, 5) -> True
#         dfs(None, 5, 10)   -> True
#         return True
#
#     dfs(15, 10, inf)
#         10 < 15 < inf -> True
#
#         dfs(6, 10, 15)
#             10 < 6 < 15 -> False
#             return False
#
#         Right subtree skipped due to AND short-circuit.
#         return False
#
#     return True and False -> False
#
# Node | Lower | Upper | Condition        | Valid
# -----|-------|-------|------------------|-------
#  10  | -inf  |  inf  | -inf < 10 < inf  | True
#   5  | -inf  |  10   | -inf < 5 < 10    | True
#  15  |  10   |  inf  | 10 < 15 < inf    | True
#   6  |  10   |  15   | 10 < 6 < 15      | False
#
# Output: False


# 4. EDGE CASES
# ------------------------------------------------------------
# Single Node:    [1]                      -> True
# Valid BST:      [2,1,3]                  -> True
# Duplicate:      [2,2,3]                  -> False
# Negative Values:[-2,-3,-1]               -> True
# Left Skewed:    [3,2,null,1]             -> True
# Right Skewed:   [1,null,2,null,3]        -> True
# Invalid BST:    [5,1,4,null,null,3,6]    -> False
# Ancestor Issue: [10,5,15,null,null,6,20] -> False


# 5. KEY TAKEAWAYS
# ------------------------------------------------------------
# - BST validation -> DFS + Lower and Upper Boundaries.
# - Checking only immediate children is insufficient.
# - Every node must satisfy all inherited ancestor boundaries.
# - Strict comparisons prevent duplicate values.
# - Empty subtrees are valid BSTs.
# - AND ensures both subtrees are valid.
# - Short-circuit evaluation avoids unnecessary traversal.
# - Passing boundaries from parent to children -> Top-Down DFS.
#
# Memory Trick:
# Going Left  -> Update Upper Boundary.
# Going Right -> Update Lower Boundary.
# Empty Node  -> True.
# Invalid Node -> False.
# Both Subtrees Valid -> AND.


# 6. OPTIMAL IMPLEMENTATION
# ------------------------------------------------------------

class Solution:
    def isValidBST(self, root: TreeNode | None) -> bool:

        def dfs(node, lower, upper):
            if not node:
                return True

            # Validate inherited ancestor boundaries
            if not lower < node.val < upper:
                return False

            return (
                dfs(node.left, lower, node.val) and
                dfs(node.right, node.val, upper)
            )

        return dfs(root, float("-inf"), float("inf"))