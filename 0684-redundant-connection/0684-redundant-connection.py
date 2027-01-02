# LeetCode 684 - Redundant Connection
# Pattern: Union Find with Path Compression and Union by Size
#
# 1. BRUTE FORCE - DFS
# Process edges in input order. Before adding an edge, run DFS
# to check whether its endpoints are already connected.
# If they are, return the edge. Otherwise, add it in both directions.
# Time: O(n²) | Auxiliary space: O(n)
#
# 2. OPTIMAL APPROACH - UNION FIND
# Give each node its own component. Allocate n + 1 entries because
# the nodes are labeled from 1 through n.
# Find returns the component's root and compresses the path.
# Union attaches the smaller component's root to the larger one.
# If both endpoints already share a root, union returns False.
# Time: O(n * α(n)) amortized | Auxiliary space: O(n)
#
# 3. DRY RUN
# edges = [[1,2], [2,3], [3,4], [1,4], [1,5]]
#
# Edge   | Roots before union | Result
# -------|--------------------|------------------------
# [1,2]  | 1, 2               | Merge under root 1
# [2,3]  | 1, 3               | Merge under root 1
# [3,4]  | 1, 4               | Merge under root 1
# [1,4]  | 1, 1               | Return [1,4]
#
# 4. EDGE CASES
# Smallest valid graph: [[1,2],[1,3],[2,3]] -> [2,3]
# Cycle closes before the last input edge:
# [[1,2],[2,3],[3,4],[1,4],[1,5]] -> [1,4]
#
# 5. KEY TAKEAWAYS
# Same root means a path already exists between the endpoints.
# The first failed union closes the graph's only cycle. At that
# point, every other edge in that cycle has already been added.
#
# 6. IMPLEMENTATION

class Solution:
    def findRedundantConnection(self, edges: list[list[int]]) -> list[int]:
        n = len(edges)
        parent = list(range(n + 1))
        size = [1] * (n + 1)

        def find(x: int) -> int:
            if parent[x] == x:
                return x

            # Point directly to the root for future lookups.
            parent[x] = find(parent[x])
            return parent[x]

        def union(u: int, v: int) -> bool:
            root_u = find(u)
            root_v = find(v)

            if root_u == root_v:
                return False

            # Attach the smaller component's root to the larger one.
            if size[root_u] < size[root_v]:
                parent[root_u] = root_v
                size[root_v] += size[root_u]
            else:
                parent[root_v] = root_u
                size[root_u] += size[root_v]

            return True

        for u, v in edges:
            if not union(u, v):
                return [u, v]

        return []