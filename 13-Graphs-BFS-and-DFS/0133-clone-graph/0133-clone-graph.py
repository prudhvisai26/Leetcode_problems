# ============================================================
# 133. Clone Graph
# Difficulty: Medium
# Pattern: Graph + Recursive DFS + HashMap + Deep Copy
# ============================================================

# 1. BRUTE FORCE APPROACH - TWO PASS TRAVERSAL
# ------------------------------------------------------------
# 1. Traverse the entire graph using DFS or BFS.
# 2. Create a clone of every original node.
# 3. Store the mapping between original and cloned nodes.
# 4. Iterate through all original nodes again and connect
#    their corresponding cloned neighbors.
# 5. Return the cloned starting node.
#
# Time Complexity: O(V + E)
# Auxiliary Space: O(V)
# Output Space: O(V + E)
#
# Bottleneck:
# Requires separate passes for creating nodes and
# establishing connections.


# 2. OPTIMAL APPROACH - SINGLE PASS DFS + HASHMAP
# ------------------------------------------------------------
# 1. Initialize a dictionary mapping original nodes to clones.
# 2. If the current node is already cloned, return its clone.
# 3. Create a new node and store it in the dictionary before
#    exploring its neighbors to prevent infinite recursion.
# 4. Recursively clone every neighbor and append the returned
#    clone to the current cloned node's neighbors list.
# 5. Return the cloned node.
#
# Important Conditions:
#
# node in oldToNew
#     -> Return the previously created clone.
#
# oldToNew[node] = clone
#     -> Store the clone before exploring neighbors.
#
# clone.neighbors.append(dfs(neighbor))
#     -> Establish connections between cloned nodes.
#
# Time Complexity: O(V + E)
# Every vertex is cloned once and every edge is processed.
#
# Auxiliary Space: O(V)
# Dictionary      -> O(V)
# Recursion Stack -> O(V) worst case
#
# Output Space: O(V + E)
#
# V = Number of vertices
# E = Number of edges


# 3. DRY RUN
# ------------------------------------------------------------
# Input: adjList = [[2,4],[1,3],[2,4],[1,3]]
#
# Original Graph:
#
#          1 ------- 2
#          |         |
#          |         |
#          4 ------- 3
#
# Initially:
# oldToNew = {}
#
# C1, C2, C3, C4 represent newly created cloned nodes.
#
# ------------------------------------------------------------
# Step 1: dfs(1)
#
# Node 1 is not present in the dictionary.
# Create C1.
#
# oldToNew = {1: C1}
# C1.neighbors = []
#
# Explore neighbors [2,4].
# Call dfs(2).
#
# ------------------------------------------------------------
# Step 2: dfs(2)
#
# Create C2.
#
# oldToNew = {1: C1, 2: C2}
#
# Explore neighbors [1,3].
#
# dfs(1) -> Already cloned -> Return C1
# C2.neighbors = [C1]
#
# Call dfs(3).
#
# ------------------------------------------------------------
# Step 3: dfs(3)
#
# Create C3.
#
# oldToNew = {1: C1, 2: C2, 3: C3}
#
# Explore neighbors [2,4].
#
# dfs(2) -> Already cloned -> Return C2
# C3.neighbors = [C2]
#
# Call dfs(4).
#
# ------------------------------------------------------------
# Step 4: dfs(4)
#
# Create C4.
#
# oldToNew = {1: C1, 2: C2, 3: C3, 4: C4}
#
# Explore neighbors [1,3].
#
# dfs(1) -> Already cloned -> Return C1
# dfs(3) -> Already cloned -> Return C3
#
# C4.neighbors = [C1,C3]
#
# Return C4.
#
# ------------------------------------------------------------
# Step 5: Resume dfs(3)
#
# Append C4 to C3.neighbors.
# C3.neighbors = [C2,C4]
#
# Return C3.
#
# ------------------------------------------------------------
# Step 6: Resume dfs(2)
#
# Append C3 to C2.neighbors.
# C2.neighbors = [C1,C3]
#
# Return C2.
#
# ------------------------------------------------------------
# Step 7: Resume dfs(1)
#
# Append C2 to C1.neighbors.
# C1.neighbors = [C2]
#
# dfs(4) -> Already cloned -> Return C4
# C1.neighbors = [C2,C4]
#
# Return C1.
#
# ------------------------------------------------------------
# Complete Recursive Call Flow:
#
# dfs(1)
#     Create C1
#
#     dfs(2)
#         Create C2
#
#         dfs(1) -> Return existing C1
#
#         dfs(3)
#             Create C3
#
#             dfs(2) -> Return existing C2
#
#             dfs(4)
#                 Create C4
#
#                 dfs(1) -> Return existing C1
#                 dfs(3) -> Return existing C3
#
#                 Return C4
#
#             Return C3
#
#         Return C2
#
#     dfs(4) -> Return existing C4
#
#     Return C1
#
# ------------------------------------------------------------
# Final Mapping:
#
# Original Node | Cloned Node | Cloned Neighbors
# --------------|-------------|------------------
#       1       |     C1      | [C2,C4]
#       2       |     C2      | [C1,C3]
#       3       |     C3      | [C2,C4]
#       4       |     C4      | [C1,C3]
#
# Output: [[2,4],[1,3],[2,4],[1,3]]
#
# Every cloned node has a different memory reference
# from its corresponding original node.


# 4. EDGE CASES
# ------------------------------------------------------------
# Empty Graph:
# [] -> Return None
#
# Single Node Without Neighbors:
# [[]] -> [[]]
#
# Two Connected Nodes:
# [[2],[1]] -> [[2],[1]]
#
# Graph Containing a Cycle:
# [[2,3],[1,3],[1,2]]
# -> Reuse previously created clones.
#
# Multiple Nodes Sharing the Same Neighbor:
# -> Reuse the same cloned neighbor object.
#
# Deep Copy Verification:
# Modifying a cloned node must not affect the original node.


# 5. KEY TAKEAWAYS
# ------------------------------------------------------------
# - Deep copy requires creating independent node objects.
# - Use a dictionary to maintain original-to-clone mapping.
# - Dictionary keys are original node objects.
# - Dictionary values are cloned node objects.
# - The dictionary also acts as a visited set.
# - Store clones BEFORE exploring neighbors.
# - Return the existing clone when revisiting a node.
# - Append cloned neighbors instead of original neighbors.
# - Return the cloned starting node, not the dictionary.
#
# Memory Trick:
# Check -> Create -> Store -> Connect -> Return
#
# Pattern Connection:
# LC 200 -> Already visited: Return immediately.
# LC 994 -> Already visited: Skip neighbor.
# LC 133 -> Already visited: Return existing clone.
#
# Important Interview Concept:
# When revisiting a node requires retrieving previously
# computed information, use a HashMap instead of a HashSet.


# 6. OPTIMAL IMPLEMENTATION
# ------------------------------------------------------------

# Definition for a Node.
# class Node:
#     def __init__(self, val=0, neighbors=None):
#         self.val = val
#         self.neighbors = neighbors if neighbors is not None else []


class Solution:
    def cloneGraph(self, node: 'Node | None') -> 'Node | None':
        if not node:
            return None

        oldToNew = {}

        def dfs(curr):
            if curr in oldToNew:
                return oldToNew[curr]

            clone = Node(curr.val)

            # Store before recursion to prevent infinite cycles
            oldToNew[curr] = clone

            for neighbor in curr.neighbors:
                clone.neighbors.append(dfs(neighbor))

            return clone

        return dfs(node)