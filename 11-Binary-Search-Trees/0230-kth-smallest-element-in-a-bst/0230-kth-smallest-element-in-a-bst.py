# ============================================================
# 230. Kth Smallest Element in a BST
# Difficulty: Medium
# Pattern: BST + Inorder Traversal + Early Termination
# ============================================================

# 1. BRUTE FORCE APPROACH - INORDER TRAVERSAL + ARRAY
# ------------------------------------------------------------
# 1. Initialize an empty array.
# 2. Perform inorder traversal (Left -> Root -> Right).
# 3. Store every node's value in the array.
# 4. Since inorder traversal of a BST produces sorted values,
#    return the element at index k - 1.
#
# Important Formula:
# return arr[k - 1]
#
# Time Complexity: O(n)
# Space Complexity: O(n)
#
# Bottleneck:
# Traversing the entire tree and storing all node values,
# even when the kth smallest element is found early.


# 2. OPTIMAL APPROACH - RECURSIVE INORDER DFS
# ------------------------------------------------------------
# 1. Initialize a shared counter to zero.
# 2. Recursively traverse the left subtree.
# 3. If the left subtree already found the answer,
#    immediately return it.
# 4. Increment the counter and check whether count equals k.
# 5. Otherwise, traverse the right subtree and return its result.
#
# Important Property:
# Inorder traversal of a BST produces sorted values.
#
# Important Conditions:
# left is not None -> Answer already found.
# count == k       -> Current node is the answer.
#
# Time Complexity: O(h + k)
# Balanced Tree: O(log n + k)
# Worst Case: O(n)
#
# Space Complexity: O(h) recursion stack
# Balanced Tree: O(log n)
# Skewed Tree: O(n)


# 3. DRY RUN
# ------------------------------------------------------------
# Input: root = [5,3,6,2,4,null,null,1], k = 3
#
#               5
#             /   \
#            3     6
#           / \
#          2   4
#         /
#        1
#
# Inorder: [1,2,3,4,5,6]
#
# Initially:
# count = 0
#
# Recursive Call Flow:
#
# dfs(5)
#     left = dfs(3)
#         left = dfs(2)
#             left = dfs(1)
#                 dfs(None) -> None
#                 count = 1
#                 count != 3
#                 return dfs(None) -> None
#
#             left = None
#             count = 2
#             count != 3
#             return dfs(None) -> None
#
#         left = None
#         count = 3
#         count == k
#         return 3
#
#     left = 3
#     left is not None
#     return 3
#
# Node | Count | count == k | Action
# -----|-------|------------|------------------
#   1  |   1   | False      | Continue
#   2  |   2   | False      | Continue
#   3  |   3   | True       | Return 3
#   4  |   -   | -          | Skipped
#   5  |   -   | -          | Propagate answer
#   6  |   -   | -          | Skipped
#
# Recursion Stack:
#
# Operation       | Stack
# ----------------|------------
# Call dfs(5)     | [5]
# Call dfs(3)     | [5,3]
# Call dfs(2)     | [5,3,2]
# Call dfs(1)     | [5,3,2,1]
# Return None     | [5,3,2]
# Return None     | [5,3]
# Return 3        | [5]
# Return 3        | []
#
# Output: 3


# 4. EDGE CASES
# ------------------------------------------------------------
# Single Node:
# root = [1], k = 1 -> 1
#
# Smallest Element:
# root = [3,1,4,null,2], k = 1 -> 1
#
# Largest Element:
# root = [3,1,4,null,2], k = 4 -> 4
#
# Zero as Answer:
# root = [1,0,2], k = 1 -> 0
#
# Left Skewed Tree:
# root = [3,2,null,1], k = 2 -> 2
#
# Right Skewed Tree:
# root = [1,null,2,null,3], k = 3 -> 3


# 5. KEY TAKEAWAYS
# ------------------------------------------------------------
# - Kth smallest in BST -> Inorder traversal.
# - Kth largest in BST -> Reverse inorder traversal.
# - Use nonlocal to maintain a shared counter.
# - Increment count after completing the left subtree.
# - Stop traversal immediately when count reaches k.
# - Use "is not None" because zero is a valid answer.
# - Always propagate recursive return values to the parent.
#
# Memory Trick:
# Left  -> Explore smaller values.
# Root  -> Increment count and check k.
# Right -> Explore larger values.
#
# LC 98  -> Validate sorted ordering.
# LC 230 -> Utilize sorted ordering.


# 6. OPTIMAL IMPLEMENTATION
# ------------------------------------------------------------

class Solution:
    def kthSmallest(self, root: TreeNode | None, k: int) -> int:
        count = 0

        def dfs(node):
            nonlocal count

            if not node:
                return None

            left = dfs(node.left)

            # Propagate the answer if already found
            if left is not None:
                return left

            count += 1
            if count == k:
                return node.val

            return dfs(node.right)

        return dfs(root)