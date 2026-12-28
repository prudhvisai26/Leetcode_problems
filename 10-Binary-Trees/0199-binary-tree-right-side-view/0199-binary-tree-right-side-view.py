# ============================================================
# 199. Binary Tree Right Side View
# Difficulty: Medium
# Pattern: Binary Tree + BFS + Queue
# ============================================================

# 1. BRUTE FORCE APPROACH
# ------------------------------------------------------------
# 1. Perform level-order traversal using a queue.
# 2. Create a separate array for each level.
# 3. Store all node values belonging to the current level.
# 4. Append the last element of each level to the answer.
# 5. Repeat until the queue becomes empty.
#
# Time Complexity: O(n)
# Space Complexity: O(w)
#
# Bottleneck:
# Unnecessary storage of all values at the current level.


# 2. OPTIMAL APPROACH - BFS
# ------------------------------------------------------------
# 1. Initialize a queue with the root node.
# 2. Capture the current queue size before processing a level.
# 3. Traverse exactly those many nodes using a for loop.
# 4. Append the node value only when i == size - 1.
# 5. Enqueue left and right children for the next level.
#
# Important Formula:
# Right Side View -> i == size - 1
# Left Side View  -> i == 0
#
# Time Complexity: O(n)
# Every node is inserted and removed exactly once.
#
# Space Complexity: O(w)
# w = Maximum width of the binary tree.
# Worst Case: O(n)
# Output Space: O(h)


# 3. DRY RUN
# ------------------------------------------------------------
# Input: root = [1,2,3,null,5,null,4]
#
# Initial Queue = [1]
# ans = []
#
# Level | Size | i | Node | Queue After | Answer
# ------|------|---|------|-------------|----------
#   0   |  1   | 0 |  1   | [2,3]       | [1]
#   1   |  2   | 0 |  2   | [3,5]       | [1]
#   1   |  2   | 1 |  3   | [5,4]       | [1,3]
#   2   |  2   | 0 |  5   | [4]         | [1,3]
#   2   |  2   | 1 |  4   | []          | [1,3,4]
#
# Output: [1,3,4]


# 4. EDGE CASES
# ------------------------------------------------------------
# Empty Tree:       []              -> []
# Single Node:      [1]             -> [1]
# Left Skewed:      [1,2,null,3]    -> [1,2,3]
# Right Skewed:     [1,null,2,null,3] -> [1,2,3]
# Deeper Left Tree: [1,2,3,4]       -> [1,3,4]
# Duplicate Values: [1,1,1]         -> [1,1]


# 5. KEY TAKEAWAYS
# ------------------------------------------------------------
# - One particular node from each level -> Consider BFS.
# - Capture queue size before processing the current level.
# - Enqueue left child before right child.
# - The last node of each level is the rightmost visible node.
# - Following only right pointers fails when the left subtree
#   extends deeper than the right subtree.
#
# Memory Trick:
# LC 102 -> Collect every node of each level.
# LC 199 -> Collect only the last node of each level.


# 6. OPTIMAL IMPLEMENTATION
# ------------------------------------------------------------

from collections import deque

class Solution:
    def rightSideView(self, root: TreeNode | None) -> list[int]:
        if not root:
            return []

        ans = []
        q = deque([root])

        while q:
            size = len(q)

            for i in range(size):
                node = q.popleft()

                # Capture the rightmost node of each level
                if i == size - 1:
                    ans.append(node.val)

                if node.left:
                    q.append(node.left)

                if node.right:
                    q.append(node.right)

        return ans