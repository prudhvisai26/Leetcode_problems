# LeetCode 437 - Path Sum III
# Pattern: DFS + Prefix Sum + Frequency Map
#
# 1. BRUTE FORCE - DFS FROM EVERY NODE
# Treat each node as a possible starting point. Run a DFS from it,
# track the running sum, and count every match with targetSum.
# Keep exploring after a match because a longer path can also match.
# Time: O(n²) worst case | Auxiliary space: O(h)
#
# 2. OPTIMAL APPROACH - PREFIX SUM + DFS
# current_sum is the sum from the root through the current node.
# A path ending here has the target sum if an earlier prefix equals
# current_sum - targetSum. Its frequency is the number of matches.
# Start with {0: 1} to count paths that begin at the root.
# After exploring both children, remove this node's contribution
# so its prefix cannot affect another branch.
# Time: O(n) expected | Auxiliary space: O(h), where h is tree height.
#
# 3. DRY RUN
# root = [10,5,-3,3,2,null,11,3,-2,null,1], targetSum = 8
#
# Path from root | Current sum | Needed prefix | Matching path
# ---------------|-------------|---------------|--------------
# 10 -> 5 -> 3   | 18          | 10            | 5 -> 3
# 10 -> 5 -> 2 -> 1
#                | 18          | 10            | 5 -> 2 -> 1
# 10 -> -3 -> 11 | 18          | 10            | -3 -> 11
#
# Each row adds one match. Output: 3.
#
# 4. EDGE CASES
# Empty tree: root = [], targetSum = 0 -> 0
# Root alone matches: root = [8], targetSum = 8 -> 1
# Repeated prefix sums: root = [0,0], targetSum = 0 -> 3
#
# 5. KEY TAKEAWAYS
# Look up matches before recording the current prefix. This prevents
# counting an empty path when targetSum is zero.
# Store frequencies because multiple prefixes can have the same sum.
# The dictionary tracks only prefixes on the active DFS branch.
#
# 6. IMPLEMENTATION
# LeetCode provides TreeNode.

class Solution:
    def pathSum(self, root: TreeNode | None, targetSum: int) -> int:
        prefix_counts = {0: 1}
        count = 0

        def dfs(node: TreeNode | None, current_sum: int) -> None:
            nonlocal count

            if node is None:
                return

            current_sum += node.val
            count += prefix_counts.get(current_sum - targetSum, 0)
            prefix_counts[current_sum] = prefix_counts.get(current_sum, 0) + 1

            dfs(node.left, current_sum)
            dfs(node.right, current_sum)

            # Remove this node's prefix before visiting another branch.
            prefix_counts[current_sum] -= 1
            if prefix_counts[current_sum] == 0:
                del prefix_counts[current_sum]

        dfs(root, 0)
        return count