from collections import defaultdict, deque
from typing import List

# LeetCode 207 - Course Schedule
# Difficulty: Medium
# Pattern: Topological Sort + Directed Cycle Detection

# ============================================================
# 1. APPROACH 1 - DFS WITH THREE-STATE CYCLE DETECTION
# ============================================================
# 1. Construct an adjacency list where each course points
#    to its prerequisites.
# 2. Maintain three states for every course:
#    UNVISITED (0) -> Not explored yet.
#    VISITING  (1) -> Currently in the recursion path.
#    VISITED   (2) -> Successfully explored.
# 3. If we encounter a VISITING node, a cycle exists.
# 4. If we encounter a VISITED node, return True immediately.
# 5. Recursively verify all prerequisites.
# 6. Mark the current course as VISITED after successful DFS.
# 7. Run DFS for every course to cover disconnected components.
#
# Time Complexity: O(V + E)
# Space Complexity: O(V + E)
# Recursion Stack: O(V)

# ============================================================
# 2. APPROACH 2 - KAHN'S ALGORITHM (BFS)
# ============================================================
# 1. Construct an adjacency list where each prerequisite
#    points to its dependent courses.
# 2. Maintain an indegree array representing the number of
#    unfinished prerequisites for each course.
# 3. Add all courses with indegree 0 into the queue.
# 4. Remove a course from the queue and increment completed.
# 5. Decrement the indegree of all its neighbors.
# 6. If a neighbor's indegree becomes 0, add it to the queue.
# 7. Return True if completed equals numCourses.
#
# Important Formulas:
# prerequisite [a, b] -> Edge b -> a
# indegree[a] += 1
# indegree[neighbor] -= 1
# indegree[neighbor] == 0 -> Add to queue
# completed == numCourses -> No cycle
# completed < numCourses  -> Cycle exists
#
# Time Complexity: O(V + E)
# Space Complexity: O(V + E)

# ============================================================
# 3. DRY RUN - KAHN'S ALGORITHM
# ============================================================
# Input:
# numCourses = 4
# prerequisites = [[1,0],[2,0],[3,1],[3,2]]
#
# Adjacency List:
# 0 -> [1,2]
# 1 -> [3]
# 2 -> [3]
# 3 -> []
#
# Initial Indegree = [0,1,1,2]
# Initial Queue = [0]
# completed = 0
#
# Pop | Neighbors | Indegree  | Queue | Completed
# ----|-----------|-----------|-------|----------
#  -  |     -     | [0,1,1,2] | [0]   |    0
#  0  |   [1,2]   | [0,0,0,2] | [1,2] |    1
#  1  |    [3]    | [0,0,0,1] | [2]   |    2
#  2  |    [3]    | [0,0,0,0] | [3]   |    3
#  3  |    []     | [0,0,0,0] | []    |    4
#
# completed == numCourses
# 4 == 4
# Output: True
#
# Cycle Example:
# numCourses = 2
# prerequisites = [[1,0],[0,1]]
#
# Indegree = [1,1]
# Queue = []
# completed = 0
#
# No course can be started.
# 0 != 2
# Output: False

# ============================================================
# 4. EDGE CASES
# ============================================================
# No prerequisites:
# numCourses = 3, prerequisites = [] -> True
#
# Single course:
# numCourses = 1, prerequisites = [] -> True
#
# Direct cycle:
# numCourses = 2, prerequisites = [[0,1],[1,0]] -> False
#
# Self dependency:
# numCourses = 1, prerequisites = [[0,0]] -> False
#
# Disconnected components:
# numCourses = 4, prerequisites = [[1,0],[3,2]] -> True
#
# Cycle in disconnected component:
# numCourses = 4
# prerequisites = [[1,0],[2,3],[3,2]] -> False

# ============================================================
# 5. KEY TAKEAWAYS
# ============================================================
# - Prerequisites / Dependencies -> Topological Sort.
# - Topological ordering exists only for a DAG.
# - DAG = Directed Acyclic Graph.
# - DFS detects cycles using three states.
# - BFS detects cycles using indegree and completed count.
# - Indegree represents unfinished prerequisites.
# - Indegree 0 means a course is available.
# - Kahn's Algorithm does not require a visited array.
# - Always include courses with no dependencies.
# - Reversing all edges preserves cycle existence.

# ============================================================
# 6. IMPLEMENTATION
# ============================================================

# ------------------------------------------------------------
# APPROACH 1 - DFS (THREE-STATE CYCLE DETECTION)
# ------------------------------------------------------------

# class Solution:
#     def canFinish(self, numCourses: int,
#                   prerequisites: List[List[int]]) -> bool:

#         graph = defaultdict(list)

#         for a, b in prerequisites:
#             graph[a].append(b)

#         UNVISITED = 0
#         VISITING = 1
#         VISITED = 2

#         states = [UNVISITED] * numCourses

#         def dfs(node):
#             if states[node] == VISITED:
#                 return True

#             # Revisiting a node in the current path indicates a cycle
#             if states[node] == VISITING:
#                 return False

#             states[node] = VISITING

#             for neighbor in graph[node]:
#                 if not dfs(neighbor):
#                     return False

#             states[node] = VISITED
#             return True

#         # Cover disconnected components
#         for i in range(numCourses):
#             if not dfs(i):
#                 return False

#         return True


# ------------------------------------------------------------
# APPROACH 2 - BFS (KAHN'S ALGORITHM)
# ------------------------------------------------------------

class Solution:
    def canFinish(self, numCourses: int,
                  prerequisites: List[List[int]]) -> bool:

        graph = defaultdict(list)
        indegree = [0] * numCourses
        queue = deque()
        completed = 0

        # Prerequisite -> Dependent course
        for a, b in prerequisites:
            graph[b].append(a)
            indegree[a] += 1

        # Start with courses having no prerequisites
        for i in range(numCourses):
            if indegree[i] == 0:
                queue.append(i)

        while queue:
            node = queue.popleft()
            completed += 1

            for neighbor in graph[node]:
                indegree[neighbor] -= 1

                if indegree[neighbor] == 0:
                    queue.append(neighbor)

        return completed == numCourses