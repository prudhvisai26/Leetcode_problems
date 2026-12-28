# ============================================================
# 124. Binary Tree Maximum Path Sum
# Difficulty: Hard
# Pattern: Binary Tree + Postorder DFS + Kadane's Concept
# ============================================================

# 1. BRUTE FORCE APPROACH
# ------------------------------------------------------------
# 1. Consider every node as the highest point of a path.
# 2. For each node, recursively calculate the maximum downward
#    path sum from its left and right subtrees.
# 3. Ignore negative contributions from either subtree.
# 4. Calculate the maximum path passing through that node.
# 5. Update the global maximum across all nodes.
#
# Time Complexity: O(n²) worst case.
# Space Complexity: O(h) recursion stack.
#
# Bottleneck:
# Repeatedly calculating the same subtree contributions.


# 2. OPTIMAL APPROACH - BOTTOM-UP DFS
# ------------------------------------------------------------
# 1. Initialize maxSum to negative infinity to handle trees
#    containing only negative values.
# 2. Return 0 when the current node is None.
# 3. Recursively calculate left and right contributions,
#    discarding negative contributions using max(0, value).
# 4. Update maxSum using the current node and both branches.
# 5. Return the current node value plus the maximum contribution
#    from only one branch to its parent.
#
# Important Formulas:
#
# Ignore negative contributions:
# left  = max(0, dfs(node.left))
# right = max(0, dfs(node.right))
#
# Maximum complete path through current node:
# maxSum = max(maxSum, node.val + left + right)
#
# Maximum extendable path returned to parent:
# return node.val + max(left, right)
#
# Why only one branch while returning?
# Including both branches along with the parent would create
# a branching structure, which is not a valid path.
#
# Time Complexity: O(n)
# Every node is visited exactly once.
#
# Space Complexity: O(h) recursion stack
# Balanced Tree: O(log n)
# Skewed Tree: O(n)


# 3. DRY RUN
# ------------------------------------------------------------
# Example 1:
# Input: root = [1,2,3]
#
#             1
#            / \
#           2   3
#
# Initially:
# maxSum = -inf
#
# Recursive Call Flow:
#
# dfs(1)
#     left = dfs(2)
#         left = 0, right = 0
#         maxSum = max(-inf, 2+0+0) = 2
#         return 2 + max(0,0) = 2
#
#     right = dfs(3)
#         left = 0, right = 0
#         maxSum = max(2, 3+0+0) = 3
#         return 3 + max(0,0) = 3
#
#     left = 2, right = 3
#     maxSum = max(3, 1+2+3) = 6
#     return 1 + max(2,3) = 4
#
# dfs(root) returns 4, which is ignored because the root
# has no parent to receive its contribution.
#
# return maxSum = 6
#
# Output: 6
# Maximum Path: 2 -> 1 -> 3
#
# ------------------------------------------------------------
# Example 2:
# Input: root = [-10,9,20,null,null,15,7]
#
#              -10
#              / \
#             9   20
#                /  \
#               15   7
#
# Initially: maxSum = -inf
#
# Node | Left | Right | Path Sum | maxSum | Return
# -----|------|-------|----------|--------|--------
#   9  |  0   |   0   |    9     |    9   |   9
#  15  |  0   |   0   |   15     |   15   |  15
#   7  |  0   |   0   |    7     |   15   |   7
#  20  | 15   |   7   |   42     |   42   |  35
# -10  |  9   |  35   |   34     |   42   |  25
#
# At node 20:
# maxSum = max(15, 20+15+7) = 42
# return 20 + max(15,7) = 35
#
# At node -10:
# maxSum = max(42, -10+9+35) = 42
# return -10 + max(9,35) = 25
#
# Output: 42
# Maximum Path: 15 -> 20 -> 7


# 4. EDGE CASES
# ------------------------------------------------------------
# Single Node:       [5]            -> 5
# Single Negative:   [-3]           -> -3
# All Negative:      [-3,-2,-5]     -> -2
# All Positive:      [1,2,3]        -> 6
# Negative Child:    [1,-2,3]       -> 4
# All Zeros:         [0,0,0]        -> 0
# Skewed Tree:       [1,null,2,null,3] -> 6
# Path Excludes Root: [-10,9,20,null,null,15,7] -> 42


# 5. KEY TAKEAWAYS
# ------------------------------------------------------------
# - Parent depends on children's results -> Postorder DFS.
# - Discard negative contributions -> Kadane's concept.
# - Initialize maxSum to -inf for all-negative trees.
# - A valid path can start and end at any node.
# - A valid path cannot branch or repeat nodes.
# - Use nonlocal to update maxSum across recursive calls.
# - A helper function allows the recursive return value
#   to differ from the final answer.
#
# Memory Trick:
# Calculate using BOTH branches.
# Return using only ONE branch.
#
# Global Answer -> node.val + left + right
# Parent Return -> node.val + max(left, right)
#
# Pattern Connection:
# LC 53  -> Ignore negative contributions.
# LC 236 -> Collect results from both subtrees.
# LC 124 -> Combine both concepts.


# 6. OPTIMAL IMPLEMENTATION
# ------------------------------------------------------------

class Solution:
    def maxPathSum(self, root: TreeNode | None) -> int:
        maxSum = float("-inf")

        def dfs(node):
            nonlocal maxSum

            if not node:
                return 0

            # Ignore negative contributions
            left = max(0, dfs(node.left))
            right = max(0, dfs(node.right))

            # Update maximum using both branches
            maxSum = max(maxSum, node.val + left + right)

            # Return only one extendable branch
            return node.val + max(left, right)

        dfs(root)
        return maxSum