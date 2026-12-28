# ============================================================
# 102. Binary Tree Level Order Traversal
# Difficulty: Medium
# Pattern: Binary Tree + BFS + Queue
# ============================================================

# 1. BRUTE FORCE APPROACH
# ------------------------------------------------------------
# 1. Calculate the height of the binary tree.
# 2. Iterate through every level from 0 to height - 1.
# 3. For each level, recursively traverse from the root.
# 4. Collect nodes belonging to the required level.
# 5. Append each level to the final result.
#
# Time Complexity: O(n²) worst case for a skewed tree.
# Space Complexity: O(h) recursion stack.
#
# Bottleneck:
# Repeatedly visiting the same nodes for different levels.


# 2. OPTIMAL APPROACH - BFS + QUEUE
# ------------------------------------------------------------
# 1. Initialize a queue with the root node.
# 2. Capture the current queue size to separate levels.
# 3. Process exactly those many nodes using a for loop.
# 4. Append node values to the current level and enqueue
#    their left and right children.
# 5. Append the completed level to the final answer.
#
# Important Formula:
# size = len(q)
#
# Time Complexity: O(n)
# Every node is enqueued and dequeued exactly once.
#
# Space Complexity: O(w)
# w = Maximum width of the binary tree.
# Worst Case: O(n)
# Output Space: O(n)


# 3. DRY RUN
# ------------------------------------------------------------
# Input: root = [3,9,20,null,null,15,7]
#
# Initial Queue = [3]
# ans = []
#
# Level | Size | Pop | Queue After | Current Level
# ------|------|-----|-------------|--------------
#   0   |  1   |  3  | [9,20]      | [3]
#   1   |  2   |  9  | [20]        | [9]
#   1   |  2   | 20  | [15,7]      | [9,20]
#   2   |  2   | 15  | [7]         | [15]
#   2   |  2   |  7  | []          | [15,7]
#
# After Level 0: [[3]]
# After Level 1: [[3],[9,20]]
# After Level 2: [[3],[9,20],[15,7]]
#
# Output: [[3],[9,20],[15,7]]


# 4. EDGE CASES
# ------------------------------------------------------------
# Empty Tree:    []          -> []
# Single Node:   [1]         -> [[1]]
# Skewed Tree:   [1,null,2]  -> [[1],[2]]
# Duplicate Values: [1,1,1]  -> [[1],[1,1]]
# Negative Values: [-1,-2,3] -> [[-1],[-2,3]]


# 5. KEY TAKEAWAYS
# ------------------------------------------------------------
# - Level-wise processing -> BFS + Queue.
# - Store node objects in the queue to access children.
# - Store node values in the result.
# - Capture queue size before processing each level.
# - Initialize a fresh level array inside the while loop.
# - Append the level after completing the for loop.
#
# Memory Trick:
# While loop -> Controls levels.
# For loop   -> Controls nodes within each level.


# 6. OPTIMAL IMPLEMENTATION
# ------------------------------------------------------------

from collections import deque

class Solution:
    def levelOrder(self, root: TreeNode | None) -> list[list[int]]:
        if not root:
            return []

        ans = []
        q = deque([root])

        while q:
            level = []
            size = len(q)  # Capture current level size

            for _ in range(size):
                node = q.popleft()
                level.append(node.val)

                if node.left:
                    q.append(node.left)

                if node.right:
                    q.append(node.right)

            ans.append(level)

        return ans