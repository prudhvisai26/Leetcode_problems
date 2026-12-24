
from typing import List
from collections import defaultdict

class Solution:
    def validArrangement(self, pairs: List[List[int]]) -> List[List[int]]:

        # Step 1: Build graph and calculate degrees
        graph = defaultdict(list)
        in_degree = defaultdict(int)
        out_degree = defaultdict(int)

        for u, v in pairs:
            graph[u].append(v)
            out_degree[u] += 1
            in_degree[v] += 1

        # Step 2: Find the starting node
        start = pairs[0][0]

        for node in out_degree:
            if out_degree[node] - in_degree[node] == 1:
                start = node
                break

        # Step 3: Use iterative DFS (Hierholzer's algorithm)
        stack = [start]
        path = []

        while stack:
            node = stack[-1]

            if graph[node]:
                # Visit an unused outgoing edge
                next_node = graph[node].pop()
                stack.append(next_node)
            else:
                # All outgoing edges are processed
                path.append(stack.pop())

        # Step 4: Reverse the path
        path.reverse()

        # Step 5: Convert nodes into pairs
        result = []

        for i in range(len(path) - 1):
            result.append([path[i], path[i + 1]])

        return result


# ==================================================
# DRY RUN
# ==================================================
# Input:
# pairs = [[5,1], [4,5], [11,9], [9,4]]
#
# Step 1: Build adjacency list
# graph = {
#     5:  [1],
#     4:  [5],
#     11: [9],
#     9:  [4]
# }
#
# Step 2: Calculate degrees
#
# Node    In-degree    Out-degree
#  5          1             1
#  1          1             0
#  4          1             1
# 11          0             1
#  9          1             1
#
# Node 11 has out-degree - in-degree = 1
# Therefore, start = 11
#
# Step 3: DFS using stack
#
# Initial:
# stack = [11]
# path = []
#
# Visit 11 -> 9
# stack = [11, 9]
#
# Visit 9 -> 4
# stack = [11, 9, 4]
#
# Visit 4 -> 5
# stack = [11, 9, 4, 5]
#
# Visit 5 -> 1
# stack = [11, 9, 4, 5, 1]
#
# Node 1 has no outgoing edges
# path = [1]
#
# Backtrack:
# path = [1, 5]
# path = [1, 5, 4]
# path = [1, 5, 4, 9]
# path = [1, 5, 4, 9, 11]
#
# Step 4: Reverse path
# path = [11, 9, 4, 5, 1]
#
# Step 5: Create valid pairs
# [11, 9]
# [9, 4]
# [4, 5]
# [5, 1]
#
# Final Output:
# [[11,9], [9,4], [4,5], [5,1]]
#
# ==================================================
# TIME COMPLEXITY: O(E)
# SPACE COMPLEXITY: O(E)
# E = number of pairs
# ==================================================
