# ============================================================
# 236. Lowest Common Ancestor of a Binary Tree
# Difficulty: Medium
# Pattern: Binary Tree + Bottom-Up DFS (Postorder)
# ============================================================

# 1. BRUTE FORCE APPROACH - PARENT DICTIONARY + HASHSET
# ------------------------------------------------------------
# 1. Traverse the tree using BFS or DFS and store the parent
#    of every node in a dictionary.
# 2. Start from node p and move towards the root.
# 3. Store all ancestors of p, including itself, in a set.
# 4. Start from node q and move towards the root.
# 5. Return the first node that exists in the ancestor set.
#
# Time Complexity: O(n)
# Space Complexity: O(n)
#
# Bottleneck:
# Additional memory required for the parent dictionary
# and ancestor set.


# 2. OPTIMAL APPROACH - RECURSIVE DFS
# ------------------------------------------------------------
# 1. If the current node is None, return None.
# 2. If the current node equals p or q, return that node.
# 3. Recursively search the left and right subtrees.
# 4. If both subtrees return a node, the current node is LCA.
# 5. Otherwise, propagate the non-empty result upwards.
#
# Important Conditions:
#
# Left Result | Right Result | Return
# ------------|--------------|----------------
# None        | None         | None
# Found       | None         | Left
# None        | Found        | Right
# Found       | Found        | Current Node
#
# Important Formula:
# if left and right:
#     return root
# return left or right
#
# Time Complexity: O(n)
# Every node is visited at most once.
#
# Space Complexity: O(h) recursion stack
# Balanced Tree: O(log n)
# Skewed Tree: O(n)


# 3. DRY RUN
# ------------------------------------------------------------
# Input: root = [3,5,1,6,2,0,8,null,null,7,4]
# p = 5, q = 1
#
#               3
#             /   \
#            5     1
#           / \   / \
#          6   2 0   8
#             / \
#            7   4
#
# Step 1: LCA(3)
#   3 is neither p nor q.
#   left = LCA(5)
#   Pause LCA(3).
#
# Step 2: LCA(5)
#   root == p
#   Base case satisfied.
#   Return node 5 immediately.
#   No need to explore nodes 6, 2, 7 and 4.
#
# Step 3: Resume LCA(3)
#   left = 5
#   right = LCA(1)
#   Pause LCA(3).
#
# Step 4: LCA(1)
#   root == q
#   Base case satisfied.
#   Return node 1 immediately.
#   No need to explore nodes 0 and 8.
#
# Step 5: Resume LCA(3)
#   left = 5
#   right = 1
#
#   if left and right -> True
#   Therefore, return current node 3.
#
# Recursive Call Flow:
#
# LCA(3)
#     left = LCA(5)
#         return 5       <- Found p
#
#     right = LCA(1)
#         return 1       <- Found q
#
#     left = 5, right = 1
#     return 3           <- LCA found
#
# Recursion Stack:
#
# Operation       | Stack
# ----------------|--------
# Call LCA(3)     | [3]
# Call LCA(5)     | [3,5]
# Return 5        | [3]
# Call LCA(1)     | [3,1]
# Return 1        | [3]
# Return 3        | []
#
# Output: 3


# 4. EDGE CASES
# ------------------------------------------------------------
# Using the same example tree:
#
# p = 5, q = 1 -> 3  (Different subtrees)
# p = 5, q = 4 -> 5  (p is an ancestor of q)
# p = 6, q = 4 -> 5  (Both in left subtree)
# p = 7, q = 4 -> 2  (Sibling nodes)
# p = 0, q = 8 -> 1  (Both in right subtree)
# p = 3, q = 4 -> 3  (Root is a target)
#
# Both p and q are guaranteed to exist in the tree.


# 5. KEY TAKEAWAYS
# ------------------------------------------------------------
# - Parent depends on children's results -> Bottom-Up DFS.
# - A node can be an ancestor of itself.
# - Return node objects rather than node values.
# - If both sides return a result, current node is LCA.
# - If only one side returns a result, propagate it upwards.
# - If neither side finds a target, return None.
# - No additional dictionary or HashSet is required.
#
# Memory Trick:
# Found target     -> Return current node.
# Found both sides -> Return current node.
# Found one side   -> Return that side.
# Found nothing    -> Return None.
#
# Python Trick:
# return left or right
#
# None or None -> None
# Node or None -> Node
# None or Node -> Node


# 6. OPTIMAL IMPLEMENTATION
# ------------------------------------------------------------

class Solution:
    def lowestCommonAncestor(self, root: 'TreeNode',
                             p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':

        if not root or root == p or root == q:
            return root

        left = self.lowestCommonAncestor(root.left, p, q)
        right = self.lowestCommonAncestor(root.right, p, q)

        # Targets found in different subtrees
        if left and right:
            return root

        # Propagate the result upwards
        return left or right