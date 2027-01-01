# Pattern 14 — Topological Sort

## 1. Problems Covered

| # | Problem | Difficulty | Pattern | Status |
|---|---------|------------|---------|--------|
| 207 | [Course Schedule](https://leetcode.com/problems/course-schedule/) | Medium | Directed Cycle Detection + DFS + Kahn's BFS | ✅ |
| 210 | [Course Schedule II](https://leetcode.com/problems/course-schedule-ii/) | Medium | Topological Ordering + DFS + Kahn's BFS | ✅ |

---

## 2. Fundamentals

### What is Topological Sort?

Topological Sort is a linear ordering of vertices in a directed graph such that for every directed edge `u → v`, vertex `u` appears before vertex `v` in the ordering.

Topological ordering exists if and only if the graph is a **Directed Acyclic Graph (DAG)**.

A graph can have multiple valid topological orderings.

### Example

```text
numCourses = 4
prerequisites = [[1,0],[2,0],[3,1],[3,2]]
```

```mermaid
graph TD
    A((0)) --> B((1))
    A --> C((2))
    B --> D((3))
    C --> D
```

Valid topological orderings:

```text
[0,1,2,3]
[0,2,1,3]
```

Both are valid because:

- Course 0 must be completed before courses 1 and 2.
- Courses 1 and 2 must be completed before course 3.
- Courses 1 and 2 can be completed in any order.

### Important Terminology

| Term | Description |
|------|-------------|
| Vertex | Individual node in a graph |
| Edge | Connection between two vertices |
| Directed Graph | Graph where edges have a direction |
| DAG | Directed Acyclic Graph |
| Indegree | Number of incoming edges to a node |
| Outdegree | Number of outgoing edges from a node |
| Source | Node with indegree 0 |
| Sink | Node with outdegree 0 |
| Cycle | Directed path that returns to its starting node |
| Topological Ordering | Ordering that satisfies all directed dependencies |
| Kahn's Algorithm | BFS-based topological sorting using indegrees |
| Reverse Postorder | DFS completion order reversed |

### Understanding Prerequisites

Given:

```text
prerequisites = [[1,0],[2,0],[3,1],[3,2]]
```

Each pair `[a,b]` means course `b` must be completed before course `a`.

```text
[a,b] → b must be completed before a
```

| Prerequisite | Directed Edge |
|--------------|---------------|
| `[1,0]` | `0 → 1` |
| `[2,0]` | `0 → 2` |
| `[3,1]` | `1 → 3` |
| `[3,2]` | `2 → 3` |

### Adjacency List

```python
graph = {
    0: [1, 2],
    1: [3],
    2: [3],
    3: []
}
```

### Indegree and Outdegree

| Node | Incoming Edges | Outgoing Edges | Indegree | Outdegree |
|------|----------------|----------------|----------|-----------|
| 0 | None | 1, 2 | 0 | 2 |
| 1 | 0 | 3 | 1 | 1 |
| 2 | 0 | 3 | 1 | 1 |
| 3 | 1, 2 | None | 2 | 0 |

```python
indegree = [0, 1, 1, 2]
```

### Why Can't a Cyclic Graph Have a Topological Ordering?

Consider:

```text
prerequisites = [[1,0],[2,1],[0,2]]
```

```mermaid
graph LR
    A((0)) --> B((1))
    B --> C((2))
    C --> A
```

- Course 0 requires course 2.
- Course 1 requires course 0.
- Course 2 requires course 1.

Every course is waiting for another course to finish.

```text
Indegree = [1,1,1]
Queue = []
```

No course can be started, making a valid topological ordering impossible.

---

## 3. How to Identify Topological Sort Problems

Whenever a problem involves dependencies, prerequisites, or ordering constraints, consider Topological Sort.

| Problem Keywords | What to Think |
|------------------|---------------|
| Prerequisites | Directed Graph |
| Dependencies | Topological Sort |
| Can all tasks be completed? | Directed Cycle Detection |
| Find a valid ordering | Topological Sort |
| Course scheduling | Kahn's Algorithm / DFS |
| Task scheduling | Topological Sort |
| Build dependencies | Topological Sort |
| Installation order | Topological Sort |
| Minimum semesters | Level-order Kahn's Algorithm |
| Alien dictionary | Character Dependency Graph |
| Circular dependency | Directed Cycle Detection |
| Tasks that can run simultaneously | Nodes with indegree 0 |
| All possible valid orderings | Topological Sort + Backtracking |

### Pattern Recognition

```text
Prerequisites
      ↓
Directed Graph
      ↓
Dependency Ordering
      ↓
Topological Sort
      ↓
DFS / Kahn's BFS
```

### When to Use Which Approach?

| Requirement | Preferred Approach |
|-------------|--------------------|
| Detect a directed cycle | Three-state DFS |
| Check whether all tasks can be completed | DFS / Kahn's BFS |
| Return a valid ordering | DFS / Kahn's BFS |
| Find available tasks at each stage | Kahn's BFS |
| Minimum number of parallel semesters | Level-order Kahn's BFS |
| Avoid recursion depth issues | Kahn's BFS |
| Find lexicographically smallest ordering | Kahn's Algorithm + Min Heap |
| Explore prerequisite dependencies recursively | DFS |

---

## 4. Universal Templates

### Approach 1 — DFS with Three-State Cycle Detection

DFS uses three states to distinguish unexplored nodes, nodes in the current recursion path, and completely processed nodes.

| State | Value | Meaning |
|-------|-------|---------|
| UNVISITED | 0 | Node has not been explored |
| VISITING | 1 | Node is currently in the recursion path |
| VISITED | 2 | Node has been completely processed |

### State Transition

```text
UNVISITED (0) → VISITING (1) → VISITED (2)
```

### Important Conditions

```python
state[node] == 0  # Explore the node
state[node] == 1  # Cycle detected
state[node] == 2  # Already processed successfully
```

### Why Do We Need Three States?

Consider the following graph:

```mermaid
graph TD
    A((0)) --> B((1))
    A --> C((2))
    B --> D((3))
    C --> D
```

Node 3 can be reached from both node 1 and node 2.

When DFS reaches node 3 through node 2, node 3 may already have been completely processed.

This does not indicate a cycle.

A cycle occurs only when DFS encounters a node currently present in the active recursion path.

### Universal DFS Cycle Detection Template

```python
from collections import defaultdict

def canFinish(V, edges):
    graph = defaultdict(list)
    state = [0] * V

    for u, v in edges:
        graph[u].append(v)

    def dfs(node):
        if state[node] == 1:
            return False

        if state[node] == 2:
            return True

        state[node] = 1

        for neighbor in graph[node]:
            if not dfs(neighbor):
                return False

        state[node] = 2
        return True

    for node in range(V):
        if state[node] == 0:
            if not dfs(node):
                return False

    return True
```

### Universal DFS Topological Sort Template

Assume every edge `[u,v]` represents `u → v`.

```python
from collections import defaultdict

def topologicalSort(V, edges):
    graph = defaultdict(list)
    state = [0] * V
    stack = []

    for u, v in edges:
        graph[u].append(v)

    def dfs(node):
        if state[node] == 1:
            return False

        if state[node] == 2:
            return True

        state[node] = 1

        for neighbor in graph[node]:
            if not dfs(neighbor):
                return False

        state[node] = 2
        stack.append(node)

        return True

    for node in range(V):
        if state[node] == 0:
            if not dfs(node):
                return []

    return stack[::-1]
```

### Why Reverse the Stack?

DFS processes all outgoing neighbors before completing the current node.

For prerequisite-to-dependent edges, dependent courses finish their DFS calls before their prerequisites.

```text
DFS Completion Order = [3,1,2,0]

Reverse Completion Order = [0,2,1,3]
```

### Important Formula

```text
Topological Ordering = Reverse DFS Postorder
```

---

### Approach 2 — BFS Using Kahn's Algorithm

Kahn's Algorithm processes nodes based on their indegree.

A node with indegree 0 has no unfinished prerequisites and can be processed immediately.

### Steps

1. Construct the adjacency list.
2. Calculate the indegree of every node.
3. Insert all nodes with indegree 0 into a queue.
4. Remove a node from the queue.
5. Add the processed node to the answer.
6. Decrement the indegree of every outgoing neighbor.
7. Add neighbors whose indegree becomes 0 to the queue.
8. Repeat until the queue becomes empty.
9. Check whether all nodes were processed.

### Universal Kahn's Algorithm Template

Assume every edge `[u,v]` represents `u → v`.

```python
from collections import defaultdict, deque

def topologicalSort(V, edges):
    graph = defaultdict(list)
    indegree = [0] * V
    queue = deque()
    order = []

    for u, v in edges:
        graph[u].append(v)
        indegree[v] += 1

    for node in range(V):
        if indegree[node] == 0:
            queue.append(node)

    while queue:
        node = queue.popleft()
        order.append(node)

        for neighbor in graph[node]:
            indegree[neighbor] -= 1

            if indegree[neighbor] == 0:
                queue.append(neighbor)

    return order if len(order) == V else []
```

### Kahn's Algorithm Cycle Detection Template

```python
from collections import defaultdict, deque

def canFinish(V, edges):
    graph = defaultdict(list)
    indegree = [0] * V
    queue = deque()
    completed = 0

    for u, v in edges:
        graph[u].append(v)
        indegree[v] += 1

    for node in range(V):
        if indegree[node] == 0:
            queue.append(node)

    while queue:
        node = queue.popleft()
        completed += 1

        for neighbor in graph[node]:
            indegree[neighbor] -= 1

            if indegree[neighbor] == 0:
                queue.append(neighbor)

    return completed == V
```

### Why Does Kahn's Algorithm Not Require a Visited Array?

- Initially, only nodes with indegree 0 enter the queue.
- Every processed edge decreases its destination's indegree by one.
- A node enters the queue when its indegree reaches 0.
- Each node can reach indegree 0 only once during processing.

Therefore, a separate visited array is unnecessary.

### DFS vs BFS

| Feature | DFS | Kahn's BFS |
|---------|-----|------------|
| Data structure | Recursion + Stack | Queue |
| Cycle detection | Three states | Processed node count |
| Additional array | State | Indegree |
| Ordering | Reverse postorder | Direct processing order |
| Recursion required | Yes, for recursive DFS | No |
| Disconnected components | Iterate through every node | Initialize all zero-indegree nodes |
| Time Complexity | O(V + E) | O(V + E) |
| Space Complexity | O(V + E) | O(V + E) |

---

## 5. Important Python Concepts

### 5.1 Adjacency List Using defaultdict

```python
from collections import defaultdict

graph = defaultdict(list)

for course, prerequisite in prerequisites:
    graph[prerequisite].append(course)
```

Allows us to append neighbors without manually initializing an empty list for every node.

### 5.2 Adjacency List Using List Comprehension

```python
graph = [[] for _ in range(numCourses)]
```

Each node receives an independent list of neighbors.

### 5.3 Indegree Array

```python
indegree = [0] * numCourses
```

Increment the indegree of the destination node.

```python
for course, prerequisite in prerequisites:
    indegree[course] += 1
```

### 5.4 Three-State Visited Array

```python
UNVISITED = 0
VISITING = 1
VISITED = 2

state = [UNVISITED] * numCourses
```

### 5.5 Queue Initialization

```python
from collections import deque

queue = deque()

for node in range(numCourses):
    if indegree[node] == 0:
        queue.append(node)
```

Alternative:

```python
queue = deque(
    node for node in range(numCourses)
    if indegree[node] == 0
)
```

### 5.6 Queue Operations

```python
queue.append(node)
node = queue.popleft()
```

Both operations take O(1) time.

### 5.7 Reverse Postorder

```python
stack.append(node)

return stack[::-1]
```

Alternative using in-place reversal:

```python
stack.reverse()
return stack
```

### 5.8 Propagating Recursive Results

```python
for neighbor in graph[node]:
    if not dfs(neighbor):
        return False
```

If any recursive call detects a cycle, immediately propagate the failure to the caller.

---

# 6. Problems Practiced

---

## 6.1 — 207. Course Schedule

**Difficulty:** Medium

**Problem:** [LeetCode 207 — Course Schedule](https://leetcode.com/problems/course-schedule/)

**Pattern:** Directed Cycle Detection + DFS + Kahn's Algorithm

### Problem Statement

Given `numCourses` courses numbered from `0` to `numCourses - 1` and an array of prerequisites, determine whether all courses can be completed.

Each pair `[a,b]` means course `b` must be completed before course `a`.

Return `True` if all courses can be completed. Otherwise, return `False`.

### Example 1

```text
Input:
numCourses = 2
prerequisites = [[1,0]]

Output:
True

Explanation:
Complete course 0 followed by course 1.
```

### Example 2

```text
Input:
numCourses = 2
prerequisites = [[1,0],[0,1]]

Output:
False

Explanation:
Course 0 requires course 1.
Course 1 requires course 0.
A circular dependency exists.
```

### Example 3

```text
Input:
numCourses = 4
prerequisites = [[1,0],[2,0],[3,1],[3,2]]

Output:
True
```

### How to Identify the Pattern

- Courses represent vertices.
- Prerequisites represent directed edges.
- The problem asks whether all dependencies can be satisfied.
- A directed cycle prevents completion of all courses.

### Key Observation

```text
Cycle exists    → Return False
No cycle exists → Return True
```

---

### Brute Force — Independent DFS From Every Node

#### Intuition

Start a separate DFS from every course and check whether the current recursion path contains a repeated node.

Maintain a path set to detect cycles.

Without caching completely processed nodes, the same dependency paths can be explored repeatedly.

#### Algorithm

1. Construct an adjacency list.
2. Start DFS from every course.
3. Maintain a set containing nodes in the current recursion path.
4. If a node already exists in the path, return False.
5. Recursively explore all prerequisites.
6. Remove the current node when backtracking.
7. Return True if every traversal finishes successfully.

#### Code

```python
from collections import defaultdict

class Solution:
    def canFinish(self, numCourses: int,
                  prerequisites: list[list[int]]) -> bool:

        graph = defaultdict(list)

        for course, prerequisite in prerequisites:
            graph[course].append(prerequisite)

        path = set()

        def dfs(node):
            if node in path:
                return False

            path.add(node)

            for neighbor in graph[node]:
                if not dfs(neighbor):
                    return False

            path.remove(node)
            return True

        for node in range(numCourses):
            if not dfs(node):
                return False

        return True
```

#### Complexity Analysis

| Complexity | Value |
|------------|-------|
| Time | Exponential in the worst case |
| Space | O(V + E) |

#### Drawback

The same successfully explored subgraphs may be traversed repeatedly because completed nodes are not cached.

---

### Optimal Approach 1 — DFS with Three States

#### Intuition

A node can be in one of three states:

- Unvisited.
- Currently being explored.
- Completely processed.

When DFS encounters a node in the current recursion path, a cycle exists.

When DFS encounters a completely processed node, its dependencies have already been verified.

#### Algorithm

1. Construct the adjacency list.
2. Initialize every course as UNVISITED.
3. Start DFS from every unvisited course.
4. Return False if the current node is VISITING.
5. Return True if the current node is VISITED.
6. Mark the current node as VISITING.
7. Recursively verify every prerequisite.
8. Mark the current node as VISITED.
9. Return True if every course is successfully processed.

#### Code

```python
from collections import defaultdict

class Solution:
    def canFinish(self, numCourses: int,
                  prerequisites: list[list[int]]) -> bool:

        graph = defaultdict(list)

        for course, prerequisite in prerequisites:
            graph[course].append(prerequisite)

        UNVISITED = 0
        VISITING = 1
        VISITED = 2

        states = [UNVISITED] * numCourses

        def dfs(node):
            if states[node] == VISITED:
                return True

            # A node in the current recursion path indicates a cycle
            if states[node] == VISITING:
                return False

            states[node] = VISITING

            for neighbor in graph[node]:
                if not dfs(neighbor):
                    return False

            states[node] = VISITED
            return True

        # Cover disconnected components
        for node in range(numCourses):
            if states[node] == UNVISITED:
                if not dfs(node):
                    return False

        return True
```

### Why Is the Graph Direction Different Here?

For cycle detection, both graph directions work.

```python
graph[course].append(prerequisite)
```

This represents:

```text
Course → Prerequisite
```

Alternatively:

```python
graph[prerequisite].append(course)
```

This represents:

```text
Prerequisite → Course
```

Reversing every edge in a directed graph preserves the existence of a cycle.

However, graph direction matters when returning an actual course ordering.

#### Dry Run — Without Cycle

```text
Input:
numCourses = 4
prerequisites = [[1,0],[2,0],[3,1],[3,2]]
```

Adjacency list:

```text
0 → []
1 → [0]
2 → [0]
3 → [1,2]
```

Initial state:

```text
states = [0,0,0,0]
```

| Step | Operation | States | Result |
|------|-----------|--------|--------|
| 1 | Initial | `[0,0,0,0]` | — |
| 2 | Start DFS(0) | `[1,0,0,0]` | — |
| 3 | Complete DFS(0) | `[2,0,0,0]` | True |
| 4 | Start DFS(1) | `[2,1,0,0]` | — |
| 5 | DFS(0) already processed | `[2,1,0,0]` | True |
| 6 | Complete DFS(1) | `[2,2,0,0]` | True |
| 7 | Start DFS(2) | `[2,2,1,0]` | — |
| 8 | DFS(0) already processed | `[2,2,1,0]` | True |
| 9 | Complete DFS(2) | `[2,2,2,0]` | True |
| 10 | Start DFS(3) | `[2,2,2,1]` | — |
| 11 | DFS(1) already processed | `[2,2,2,1]` | True |
| 12 | DFS(2) already processed | `[2,2,2,1]` | True |
| 13 | Complete DFS(3) | `[2,2,2,2]` | True |

```text
Output: True
```

#### Dry Run — With Cycle

```text
Input:
numCourses = 2
prerequisites = [[1,0],[0,1]]
```

Adjacency list:

```text
0 → [1]
1 → [0]
```

| Step | Operation | States | Result |
|------|-----------|--------|--------|
| 1 | Initial | `[0,0]` | — |
| 2 | Start DFS(0) | `[1,0]` | — |
| 3 | Start DFS(1) | `[1,1]` | — |
| 4 | Visit DFS(0) again | `[1,1]` | Cycle detected |
| 5 | Return False | `[1,1]` | False |

```text
Output: False
```

#### Complexity Analysis

| Operation | Complexity |
|-----------|------------|
| Graph construction | O(V + E) |
| DFS traversal | O(V + E) |
| State array | O(V) |
| Recursion stack | O(V) |
| Adjacency list | O(V + E) |
| **Total Time** | **O(V + E)** |
| **Total Space** | **O(V + E)** |

---

### Optimal Approach 2 — BFS Using Kahn's Algorithm

#### Intuition

A course can be completed immediately when it has no remaining prerequisites.

Whenever a course is completed, reduce the number of unfinished prerequisites for all dependent courses.

If all courses can be processed, the graph has no directed cycle.

#### Algorithm

1. Construct an adjacency list using prerequisite-to-course edges.
2. Calculate the indegree of every course.
3. Insert all courses with indegree 0 into the queue.
4. Initialize a completed course counter.
5. Remove a course from the queue.
6. Increment the completed counter.
7. Decrement the indegree of every dependent course.
8. Add courses whose indegree becomes 0 to the queue.
9. Return whether the completed count equals the total number of courses.

#### Code

```python
from collections import defaultdict, deque

class Solution:
    def canFinish(self, numCourses: int,
                  prerequisites: list[list[int]]) -> bool:

        graph = defaultdict(list)
        indegree = [0] * numCourses
        queue = deque()
        completed = 0

        # Prerequisite -> Dependent course
        for course, prerequisite in prerequisites:
            graph[prerequisite].append(course)
            indegree[course] += 1

        for node in range(numCourses):
            if indegree[node] == 0:
                queue.append(node)

        while queue:
            node = queue.popleft()
            completed += 1

            for neighbor in graph[node]:
                indegree[neighbor] -= 1

                # All prerequisites are now completed
                if indegree[neighbor] == 0:
                    queue.append(neighbor)

        return completed == numCourses
```

#### Dry Run — Without Cycle

```text
Input:
numCourses = 4
prerequisites = [[1,0],[2,0],[3,1],[3,2]]
```

Adjacency list:

```text
0 → [1,2]
1 → [3]
2 → [3]
3 → []
```

Initial values:

```text
indegree = [0,1,1,2]
queue = [0]
completed = 0
```

| Step | Removed Node | Neighbors | Indegree | Queue | Completed |
|------|--------------|-----------|----------|-------|-----------|
| 0 | — | — | `[0,1,1,2]` | `[0]` | 0 |
| 1 | 0 | `[1,2]` | `[0,0,0,2]` | `[1,2]` | 1 |
| 2 | 1 | `[3]` | `[0,0,0,1]` | `[2]` | 2 |
| 3 | 2 | `[3]` | `[0,0,0,0]` | `[3]` | 3 |
| 4 | 3 | `[]` | `[0,0,0,0]` | `[]` | 4 |

```text
completed == numCourses
4 == 4

Output: True
```

#### Dry Run — With Cycle

```text
Input:
numCourses = 4
prerequisites = [[1,0],[2,1],[1,2],[3,2]]
```

```mermaid
graph LR
    A((0)) --> B((1))
    B --> C((2))
    C --> B
    C --> D((3))
```

Initial values:

```text
indegree = [0,2,1,1]
queue = [0]
completed = 0
```

| Step | Removed Node | Indegree | Queue | Completed |
|------|--------------|----------|-------|-----------|
| 0 | — | `[0,2,1,1]` | `[0]` | 0 |
| 1 | 0 | `[0,1,1,1]` | `[]` | 1 |

Courses 1 and 2 are involved in a cycle.

Course 3 is blocked because it depends on course 2.

```text
completed != numCourses
1 != 4

Output: False
```

#### Important Observation

An initially non-empty queue does not guarantee that the graph is acyclic.

Always verify the total number of processed nodes after BFS finishes.

#### Complexity Analysis

| Operation | Complexity |
|-----------|------------|
| Graph construction | O(V + E) |
| Indegree initialization | O(V) |
| Queue initialization | O(V) |
| BFS traversal | O(V + E) |
| Adjacency list | O(V + E) |
| Queue | O(V) |
| Indegree array | O(V) |
| **Total Time** | **O(V + E)** |
| **Total Space** | **O(V + E)** |

### Edge Cases

| Input | Output |
|-------|--------|
| `numCourses = 1, prerequisites = []` | `True` |
| `numCourses = 3, prerequisites = []` | `True` |
| `numCourses = 2, prerequisites = [[1,0]]` | `True` |
| `numCourses = 2, prerequisites = [[1,0],[0,1]]` | `False` |
| `numCourses = 1, prerequisites = [[0,0]]` | `False` |
| `numCourses = 4, prerequisites = [[1,0],[3,2]]` | `True` |
| `numCourses = 4, prerequisites = [[1,0],[2,3],[3,2]]` | `False` |

### Key Takeaways

- Course scheduling is a directed cycle detection problem.
- DFS uses three states to detect cycles.
- BFS uses indegrees and a completed node count.
- Graph direction can be reversed for cycle detection.
- Always consider disconnected components.
- Kahn's Algorithm does not require a visited array.

---

## 6.2 — 210. Course Schedule II

**Difficulty:** Medium

**Problem:** [LeetCode 210 — Course Schedule II](https://leetcode.com/problems/course-schedule-ii/)

**Pattern:** Topological Ordering + DFS + Kahn's Algorithm

### Problem Statement

Given `numCourses` courses and an array of prerequisites, return a valid order in which all courses can be completed.

If multiple valid answers exist, return any one of them.

If completing all courses is impossible, return an empty list.

### Example 1

```text
Input:
numCourses = 2
prerequisites = [[1,0]]

Output:
[0,1]
```

### Example 2

```text
Input:
numCourses = 4
prerequisites = [[1,0],[2,0],[3,1],[3,2]]

Output:
[0,1,2,3]

Another valid output:
[0,2,1,3]
```

### Example 3

```text
Input:
numCourses = 2
prerequisites = [[1,0],[0,1]]

Output:
[]
```

### How to Identify the Pattern

- Courses have dependencies.
- The problem requires an actual ordering.
- Every prerequisite must appear before its dependent course.
- A directed cycle makes a valid ordering impossible.

### Difference Between LC 207 and LC 210

| Feature | LC 207 | LC 210 |
|---------|--------|--------|
| Requirement | Check feasibility | Return valid ordering |
| Return type | Boolean | List |
| Cycle detected | `False` | `[]` |
| DFS result | Successful traversal | Reverse postorder |
| BFS result | Completed count | Processing order |
| Graph direction | Either consistent direction | Must match ordering logic |

---

### Brute Force — Generate All Permutations

#### Intuition

Generate every possible ordering of courses and verify whether each ordering satisfies all prerequisites.

Return the first valid ordering.

#### Algorithm

1. Generate permutations of all courses.
2. Store the position of each course in the current permutation.
3. Traverse every prerequisite pair.
4. Check whether the prerequisite appears before its dependent course.
5. Return the permutation if every dependency is satisfied.
6. Return an empty list if no valid permutation exists.

#### Code

```python
from itertools import permutations

class Solution:
    def findOrder(self, numCourses: int,
                  prerequisites: list[list[int]]) -> list[int]:

        for order in permutations(range(numCourses)):
            position = {
                course: i for i, course in enumerate(order)
            }

            valid = True

            for course, prerequisite in prerequisites:
                if position[prerequisite] >= position[course]:
                    valid = False
                    break

            if valid:
                return list(order)

        return []
```

#### Complexity Analysis

| Complexity | Value |
|------------|-------|
| Time | O(V! × (V + E)) |
| Auxiliary Space | O(V) |

#### Drawback

The number of possible orderings increases factorially.

Generating every permutation becomes impractical even for relatively small inputs.

---

### Optimal Approach 1 — DFS + Reverse Postorder

#### Intuition

Construct a directed graph where every prerequisite points to its dependent courses.

Perform DFS and append a node to the stack only after all its outgoing neighbors have been successfully processed.

Reverse the stack to obtain the topological ordering.

#### Algorithm

1. Construct the adjacency list using prerequisite-to-course edges.
2. Initialize a three-state visited array.
3. Initialize an empty stack.
4. Start DFS from every unvisited course.
5. Detect cycles using the VISITING state.
6. Recursively process all outgoing neighbors.
7. Mark the current node as VISITED.
8. Append the current node to the stack.
9. Return an empty list if a cycle is detected.
10. Otherwise, return the reversed stack.

#### Code

```python
from collections import defaultdict

class Solution:
    def findOrder(self, numCourses: int,
                  prerequisites: list[list[int]]) -> list[int]:

        stack = []
        graph = defaultdict(list)
        vis = [0] * numCourses

        for course, prerequisite in prerequisites:
            graph[prerequisite].append(course)

        def dfs(node):
            vis[node] = 1

            for neighbor in graph[node]:
                if vis[neighbor] == 0:
                    if not dfs(neighbor):
                        return False

                elif vis[neighbor] == 1:
                    return False

            # Append only after processing all outgoing neighbors
            vis[node] = 2
            stack.append(node)

            return True

        for node in range(numCourses):
            if vis[node] == 0:
                if not dfs(node):
                    return []

        return stack[::-1]
```

#### Dry Run

```text
Input:
numCourses = 4
prerequisites = [[1,0],[2,0],[3,1],[3,2]]
```

```mermaid
graph TD
    A((0)) --> B((1))
    A --> C((2))
    B --> D((3))
    C --> D
```

Adjacency list:

```text
0 → [1,2]
1 → [3]
2 → [3]
3 → []
```

Initial values:

```text
vis = [0,0,0,0]
stack = []
```

| Step | Operation | Visited Array | Stack |
|------|-----------|---------------|-------|
| 1 | Initial | `[0,0,0,0]` | `[]` |
| 2 | DFS(0) | `[1,0,0,0]` | `[]` |
| 3 | DFS(1) | `[1,1,0,0]` | `[]` |
| 4 | DFS(3) | `[1,1,0,1]` | `[]` |
| 5 | Complete DFS(3) | `[1,1,0,2]` | `[3]` |
| 6 | Complete DFS(1) | `[1,2,0,2]` | `[3,1]` |
| 7 | DFS(2) | `[1,2,1,2]` | `[3,1]` |
| 8 | DFS(3) already processed | `[1,2,1,2]` | `[3,1]` |
| 9 | Complete DFS(2) | `[1,2,2,2]` | `[3,1,2]` |
| 10 | Complete DFS(0) | `[2,2,2,2]` | `[3,1,2,0]` |

```text
Stack before reversing:
[3,1,2,0]

Stack after reversing:
[0,2,1,3]

Output:
[0,2,1,3]
```

### Why Append After Processing Neighbors?

Consider:

```text
0 → 1 → 2
```

DFS first reaches node 2.

When recursion returns:

```text
Complete DFS(2) → [2]
Complete DFS(1) → [2,1]
Complete DFS(0) → [2,1,0]
```

Reversing the completion order gives:

```text
[0,1,2]
```

This guarantees that each prerequisite appears before its dependent courses.

### Alternative DFS Graph Direction

If the graph is constructed using course-to-prerequisite edges:

```python
graph[course].append(prerequisite)
```

DFS completes prerequisites before their dependent courses.

In this case, return the completion order directly.

| Graph Direction | DFS Return |
|-----------------|------------|
| Prerequisite → Course | `stack[::-1]` |
| Course → Prerequisite | `stack` |

#### Dry Run — With Cycle

```text
Input:
numCourses = 3
prerequisites = [[1,0],[2,1],[0,2]]
```

```mermaid
graph LR
    A((0)) --> B((1))
    B --> C((2))
    C --> A
```

| Operation | Visited Array | Stack |
|-----------|---------------|-------|
| Initial | `[0,0,0]` | `[]` |
| DFS(0) | `[1,0,0]` | `[]` |
| DFS(1) | `[1,1,0]` | `[]` |
| DFS(2) | `[1,1,1]` | `[]` |
| DFS(0) already VISITING | `[1,1,1]` | `[]` |

```text
Cycle detected.

Output: []
```

#### Complexity Analysis

| Operation | Complexity |
|-----------|------------|
| Graph construction | O(V + E) |
| DFS traversal | O(V + E) |
| Reversing stack | O(V) |
| Visited array | O(V) |
| Recursion stack | O(V) |
| Result stack | O(V) |
| Adjacency list | O(V + E) |
| **Total Time** | **O(V + E)** |
| **Total Space** | **O(V + E)** |

---

### Optimal Approach 2 — BFS Using Kahn's Algorithm

#### Intuition

Process every course as soon as all its prerequisites have been completed.

Store each processed course directly in the answer list.

If the answer contains fewer courses than `numCourses`, a directed cycle exists.

#### Algorithm

1. Construct the adjacency list.
2. Calculate the indegree of every course.
3. Initialize a queue with all zero-indegree courses.
4. Initialize an empty answer list.
5. Remove a course from the queue.
6. Append the course to the answer.
7. Decrement the indegree of its dependent courses.
8. Add neighbors whose indegree becomes 0 to the queue.
9. Continue until the queue becomes empty.
10. Return the answer if all courses were processed.
11. Otherwise, return an empty list.

#### Code

```python
from collections import defaultdict, deque

class Solution:
    def findOrder(self, numCourses: int,
                  prerequisites: list[list[int]]) -> list[int]:

        graph = defaultdict(list)
        indegree = [0] * numCourses
        queue = deque()
        ans = []

        for course, prerequisite in prerequisites:
            graph[prerequisite].append(course)
            indegree[course] += 1

        # Start with courses having no prerequisites
        for node in range(numCourses):
            if indegree[node] == 0:
                queue.append(node)

        while queue:
            node = queue.popleft()
            ans.append(node)

            for neighbor in graph[node]:
                indegree[neighbor] -= 1

                if indegree[neighbor] == 0:
                    queue.append(neighbor)

        # A partial ordering indicates a cycle
        return ans if len(ans) == numCourses else []
```

#### Dry Run

```text
Input:
numCourses = 4
prerequisites = [[1,0],[2,0],[3,1],[3,2]]
```

Adjacency list:

```text
0 → [1,2]
1 → [3]
2 → [3]
3 → []
```

Initial values:

```text
indegree = [0,1,1,2]
queue = [0]
ans = []
```

| Step | Removed Node | Indegree | Queue | Answer |
|------|--------------|----------|-------|--------|
| 0 | — | `[0,1,1,2]` | `[0]` | `[]` |
| 1 | 0 | `[0,0,0,2]` | `[1,2]` | `[0]` |
| 2 | 1 | `[0,0,0,1]` | `[2]` | `[0,1]` |
| 3 | 2 | `[0,0,0,0]` | `[3]` | `[0,1,2]` |
| 4 | 3 | `[0,0,0,0]` | `[]` | `[0,1,2,3]` |

```text
len(ans) == numCourses
4 == 4

Output:
[0,1,2,3]
```

### Why Doesn't BFS Require Reversing the Answer?

Kahn's Algorithm starts with courses having no unfinished prerequisites.

A course enters the queue only after all its prerequisites have been processed.

Therefore, the processing order is already a valid topological ordering.

#### Dry Run — With Cycle

```text
Input:
numCourses = 3
prerequisites = [[1,0],[2,1],[1,2]]
```

Adjacency list:

```text
0 → [1]
1 → [2]
2 → [1]
```

| Step | Removed Node | Indegree | Queue | Answer |
|------|--------------|----------|-------|--------|
| 0 | — | `[0,2,1]` | `[0]` | `[]` |
| 1 | 0 | `[0,1,1]` | `[]` | `[0]` |

```text
len(ans) != numCourses
1 != 3

Output: []
```

#### Complexity Analysis

| Operation | Complexity |
|-----------|------------|
| Graph construction | O(V + E) |
| Indegree calculation | O(V + E) |
| Queue initialization | O(V) |
| BFS traversal | O(V + E) |
| Queue | O(V) |
| Answer list | O(V) |
| Adjacency list | O(V + E) |
| **Total Time** | **O(V + E)** |
| **Total Space** | **O(V + E)** |

### Edge Cases

| Input | Possible Output |
|-------|-----------------|
| `numCourses = 1, prerequisites = []` | `[0]` |
| `numCourses = 3, prerequisites = []` | `[0,1,2]` |
| `numCourses = 2, prerequisites = [[1,0]]` | `[0,1]` |
| `numCourses = 2, prerequisites = [[1,0],[0,1]]` | `[]` |
| `numCourses = 4, prerequisites = [[1,0],[3,2]]` | `[0,2,1,3]` |
| `numCourses = 3, prerequisites = [[1,0],[2,1]]` | `[0,1,2]` |
| `numCourses = 1, prerequisites = [[0,0]]` | `[]` |

### Key Takeaways

- LC 210 extends LC 207 by requiring the actual course ordering.
- DFS stores nodes after processing their outgoing neighbors.
- Reverse DFS postorder for prerequisite-to-course edges.
- BFS directly stores nodes in topological order.
- Return an empty list if a cycle exists.
- Multiple valid topological orderings may exist.

---

## 7. Important Python Tricks

### Initialize the Graph

```python
graph = defaultdict(list)
```

### Initialize the State Array

```python
vis = [0] * numCourses
```

### Initialize the Indegree Array

```python
indegree = [0] * numCourses
```

### Construct the Course Dependency Graph

```python
for course, prerequisite in prerequisites:
    graph[prerequisite].append(course)
    indegree[course] += 1
```

### Initialize All Available Courses

```python
queue = deque(
    i for i in range(numCourses)
    if indegree[i] == 0
)
```

### Detect a Directed Cycle Using DFS

```python
if vis[node] == 1:
    return False
```

### Skip Completely Processed Nodes

```python
if vis[node] == 2:
    return True
```

### Process Available Neighbors

```python
indegree[neighbor] -= 1

if indegree[neighbor] == 0:
    queue.append(neighbor)
```

### Return Feasibility

```python
return completed == numCourses
```

### Return Topological Ordering

```python
return ans if len(ans) == numCourses else []
```

### Reverse DFS Completion Order

```python
return stack[::-1]
```

### In-Place Reversal

```python
stack.reverse()
return stack
```

---

## 8. Common Mistakes

### Mistake 1 — Incorrect Graph Direction

Incorrect for conventional Kahn's course ordering:

```python
graph[course].append(prerequisite)
```

Correct:

```python
graph[prerequisite].append(course)
```

The prerequisite must be processed before its dependent course.

### Mistake 2 — Incrementing the Wrong Indegree

Incorrect:

```python
indegree[prerequisite] += 1
```

Correct:

```python
indegree[course] += 1
```

Indegree always increases for the destination of a directed edge.

### Mistake 3 — Using Only a Boolean Visited Array for DFS Cycle Detection

A boolean visited array alone cannot distinguish between:

- A node in the active recursion path.
- A node that has already been completely processed.

Use three states.

```python
0  # Unvisited
1  # Visiting
2  # Visited
```

### Mistake 4 — Marking a Node as VISITED Too Early

Incorrect:

```python
vis[node] = 2

for neighbor in graph[node]:
    dfs(neighbor)
```

Correct:

```python
vis[node] = 1

for neighbor in graph[node]:
    if not dfs(neighbor):
        return False

vis[node] = 2
```

Mark a node as completely processed only after all recursive calls succeed.

### Mistake 5 — Forgetting to Propagate DFS Failure

Incorrect:

```python
dfs(neighbor)
```

Correct:

```python
if not dfs(neighbor):
    return False
```

A cycle detected in a deeper recursive call must be propagated to the original caller.

### Mistake 6 — Appending Before Processing Neighbors

Incorrect for reverse-postorder DFS:

```python
stack.append(node)

for neighbor in graph[node]:
    dfs(neighbor)
```

Correct:

```python
for neighbor in graph[node]:
    if not dfs(neighbor):
        return False

stack.append(node)
```

### Mistake 7 — Forgetting to Reverse DFS Postorder

For prerequisite-to-course edges:

```python
return stack[::-1]
```

### Mistake 8 — Starting BFS From Only One Node

Incorrect:

```python
queue = deque([0])
```

Correct:

```python
for node in range(numCourses):
    if indegree[node] == 0:
        queue.append(node)
```

Multiple courses may initially have no prerequisites.

### Mistake 9 — Forgetting Disconnected Components

Incorrect:

```python
return dfs(0)
```

Correct:

```python
for node in range(numCourses):
    if vis[node] == 0:
        if not dfs(node):
            return False
```

A disconnected component may contain a cycle.

### Mistake 10 — Returning a Partial Ordering

Incorrect:

```python
return ans
```

Correct:

```python
return ans if len(ans) == numCourses else []
```

A partial ordering means some courses could not be processed.

### Mistake 11 — Using List pop(0) for BFS

Incorrect:

```python
queue.pop(0)
```

Time Complexity: O(n)

Correct:

```python
queue.popleft()
```

Time Complexity: O(1) using `deque`.

### Mistake 12 — Returning the Result of reverse()

Incorrect:

```python
return stack.reverse()
```

Correct:

```python
stack.reverse()
return stack
```

Python's `reverse()` modifies the list in place and returns `None`.

### Mistake 13 — Creating Shared Adjacency Lists

Incorrect:

```python
graph = [[]] * numCourses
```

Correct:

```python
graph = [[] for _ in range(numCourses)]
```

The incorrect approach creates multiple references to the same inner list.

---

## 9. Important Edge Cases

| Edge Case | Expected Behavior |
|-----------|-------------------|
| Single node | Valid ordering |
| No prerequisites | Every course is immediately available |
| Self-loop | Cycle detected |
| Two-node cycle | Impossible ordering |
| Long dependency chain | Only one valid ordering |
| Disconnected graph | Process every component |
| Multiple independent courses | Multiple valid orderings may exist |
| Multiple prerequisites for one course | Wait until indegree reaches 0 |
| Cycle in one disconnected component | Entire schedule is invalid |
| Nodes downstream of a cycle | Cannot be processed by Kahn's Algorithm |
| Empty initial queue with non-empty graph | Cycle exists |
| Deep dependency chain | Recursive DFS may exceed Python's recursion limit |

---

## 10. Time and Space Complexity Summary

Let:

- `V` = Number of vertices or courses.
- `E` = Number of edges or prerequisites.

| Problem | Approach | Time Complexity | Space Complexity |
|---------|----------|-----------------|------------------|
| 207 | Repeated DFS without caching | Exponential worst case | O(V + E) |
| 207 | Three-State DFS | O(V + E) | O(V + E) |
| 207 | Kahn's BFS | O(V + E) | O(V + E) |
| 210 | Generate All Permutations | O(V! × (V + E)) | O(V) |
| 210 | DFS + Reverse Postorder | O(V + E) | O(V + E) |
| 210 | Kahn's BFS | O(V + E) | O(V + E) |

### Why Is Topological Sort O(V + E)?

- Every vertex is completely processed at most once.
- Every directed edge is examined at most once during traversal.
- Initializing the state or indegree array requires O(V).
- Constructing the adjacency list requires O(V + E) overall.

```text
Total Time = O(V + E)
```

### Space Breakdown

| Data Structure | Space |
|----------------|-------|
| Adjacency List | O(V + E) |
| Visited State Array | O(V) |
| Indegree Array | O(V) |
| BFS Queue | O(V) |
| DFS Recursion Stack | O(V) |
| Topological Ordering | O(V) |
| **Total Space** | **O(V + E)** |

If the adjacency list is already provided, both algorithms require O(V) additional working space.

---

## 11. Topological Sort Cheat Sheet

### Pattern Identification

```text
Prerequisites       → Topological Sort
Dependencies        → Topological Sort
Valid Ordering      → Topological Sort
Circular Dependency → Directed Cycle Detection
Minimum Semesters   → Level-order Kahn's BFS
```

### Graph Construction

```python
for course, prerequisite in prerequisites:
    graph[prerequisite].append(course)
    indegree[course] += 1
```

### DFS States

```text
0 → UNVISITED
1 → VISITING
2 → VISITED
```

### DFS Rules

```text
UNVISITED → Explore
VISITING  → Cycle detected
VISITED   → Already processed
```

### DFS Topological Sort

```text
Mark VISITING
      ↓
Explore neighbors
      ↓
Mark VISITED
      ↓
Append to stack
      ↓
Reverse final stack
```

### Kahn's Algorithm

```text
Construct adjacency list
      ↓
Calculate indegrees
      ↓
Push all zero-indegree nodes
      ↓
Remove node from queue
      ↓
Process current node
      ↓
Decrement neighbor indegrees
      ↓
Push newly available nodes
      ↓
Verify processed node count
```

### Important Formulas

| Operation | Formula |
|-----------|---------|
| Course dependency | `[a,b] → b → a` |
| Construct edge | `graph[b].append(a)` |
| Increase indegree | `indegree[a] += 1` |
| Available course | `indegree[node] == 0` |
| Complete prerequisite | `indegree[neighbor] -= 1` |
| DFS cycle condition | `vis[node] == 1` |
| DFS completed node | `vis[node] == 2` |
| BFS cycle condition | `completed < V` after traversal |
| BFS valid ordering | `len(ans) == V` |
| DFS topological ordering | `stack[::-1]` for prerequisite-to-course edges |
| Total indegree | `sum(indegree) == E` before traversal |
| Total outdegree | `sum(len(graph[i]) for i in range(V)) == E` |

### One-Line Memory Tricks

```text
DFS  → Detect cycles using the current recursion path.
BFS  → Detect cycles using unfinished dependencies.
207  → Can I finish?
210  → In what order can I finish?
```

---

## 12. Important Interview Follow-Up Questions

### Q1. Why does Topological Sort work only on directed acyclic graphs?

Directed edges define ordering constraints.

A cycle creates contradictory constraints in which a node would have to appear before itself.

Therefore, a valid topological ordering exists only for a DAG.

### Q2. Can a graph have multiple topological orderings?

Yes.

Whenever multiple nodes have indegree 0 during Kahn's Algorithm, any of those nodes can be selected next.

For a DAG, multiple available nodes at any step imply multiple valid topological orderings.

### Q3. How can we determine whether a topological ordering is unique?

During Kahn's Algorithm, check the queue size before processing each individual node.

```python
if len(queue) > 1:
    unique = False
```

A valid topological ordering is unique if exactly one node is available at every step and all nodes are processed.

### Q4. Why do we need three states instead of two in DFS?

Three states distinguish between:

- Nodes that have never been explored.
- Nodes currently being explored.
- Nodes that have already been completely processed.

Only an edge to a currently VISITING node indicates a directed cycle.

### Q5. Can we use Union Find to detect a directed cycle?

Standard Union Find does not correctly detect cycles in directed graphs because it does not preserve edge direction.

| Graph Type | Cycle Detection |
|------------|-----------------|
| Directed Graph | Three-state DFS / Kahn's Algorithm |
| Undirected Graph | Union Find / DFS with Parent |

### Q6. Why does Kahn's Algorithm not require a visited array?

Each node is inserted into the queue only when its indegree becomes 0.

Every incoming edge is processed exactly once, so a node cannot become newly available twice.

### Q7. What happens if the initial queue is empty?

If the graph contains at least one node and every node has a positive indegree, the graph must contain a directed cycle.

### Q8. Does a non-empty initial queue guarantee there is no cycle?

No.

A graph may contain both an acyclic component and a cyclic component.

Always compare the final number of processed nodes against the total number of vertices.

### Q9. Can DFS and BFS produce different answers?

Yes.

Both algorithms can produce different valid topological orderings.

```text
DFS Output = [0,2,1,3]
BFS Output = [0,1,2,3]
```

Both satisfy all prerequisite constraints.

### Q10. How can we return the lexicographically smallest valid ordering?

Use a min heap instead of a regular queue in Kahn's Algorithm.

Always process the smallest available node.

```python
import heapq

heapq.heappush(heap, node)
node = heapq.heappop(heap)
```

Time Complexity: O(E + V log V)

### Q11. How can we find the minimum number of semesters required?

Use level-order Kahn's Algorithm when an unlimited number of available courses can be taken simultaneously and every course takes one semester.

```python
semesters = 0
completed = 0

while queue:
    size = len(queue)

    for _ in range(size):
        node = queue.popleft()
        completed += 1

        for neighbor in graph[node]:
            indegree[neighbor] -= 1

            if indegree[neighbor] == 0:
                queue.append(neighbor)

    semesters += 1

return semesters if completed == numCourses else -1
```

Each BFS level represents one semester.

### Q12. Why is reversing the graph acceptable for LC 207?

A directed cycle remains a directed cycle when every edge is reversed.

Since LC 207 only asks whether a cycle exists, either consistent graph direction works.

### Q13. Why is graph direction important for LC 210?

LC 210 requires a valid ordering that respects prerequisites.

The graph direction determines whether the DFS completion order must be reversed.

| Graph Direction | DFS Result |
|-----------------|------------|
| Prerequisite → Course | Reverse completion order |
| Course → Prerequisite | Direct completion order |

### Q14. Which implementation is preferable for very large graphs in Python?

Kahn's Algorithm is often preferable for graphs with deep dependency chains because it avoids recursion depth limitations.

### Q15. Are all nodes left unprocessed by Kahn's Algorithm necessarily part of a cycle?

No.

Unprocessed nodes can either belong to a cycle or depend directly or indirectly on a cycle.

---

## 13. Practice Tracker

### Core Problems

| # | Problem | Difficulty | Pattern | Status |
|---|---------|------------|---------|--------|
| 207 | [Course Schedule](https://leetcode.com/problems/course-schedule/) | Medium | Cycle Detection | ✅ Completed |
| 210 | [Course Schedule II](https://leetcode.com/problems/course-schedule-ii/) | Medium | Topological Ordering | ✅ Completed |

### Advanced Revision Problems

| # | Problem | Difficulty | Pattern | Status |
|---|---------|------------|---------|--------|
| 802 | [Find Eventual Safe States](https://leetcode.com/problems/find-eventual-safe-states/) | Medium | Reverse Graph + Topological Sort | ⬜ |
| 1462 | [Course Schedule IV](https://leetcode.com/problems/course-schedule-iv/) | Medium | Topological Sort + Reachability | ⬜ |
| 2115 | [Find All Possible Recipes from Given Supplies](https://leetcode.com/problems/find-all-possible-recipes-from-given-supplies/) | Medium | Dependency Resolution | ⬜ |
| 1136 | [Parallel Courses](https://leetcode.com/problems/parallel-courses/) | Medium | Level-order Kahn's BFS | ⬜ |
| 269 | [Alien Dictionary](https://leetcode.com/problems/alien-dictionary/) | Hard | Graph Construction + Topological Sort | ⬜ |
| 2050 | [Parallel Courses III](https://leetcode.com/problems/parallel-courses-iii/) | Hard | Topological Sort + DP | ⬜ |
| 1857 | [Largest Color Value in a Directed Graph](https://leetcode.com/problems/largest-color-value-in-a-directed-graph/) | Hard | Topological Sort + DP | ⬜ |

---

## 14. Quick Interview Revision

### LC 207 — Course Schedule

#### DFS Explanation

I would model the courses and prerequisites as a directed graph. Since completing every course is possible only when there are no circular dependencies, I can reduce the problem to directed cycle detection.

I would maintain three states representing unvisited, visiting, and completely processed nodes. If I encounter a node currently in the recursion path, a cycle exists and I return False.

Otherwise, once all courses are successfully processed, I return True.

- Time Complexity: O(V + E)
- Space Complexity: O(V + E)

#### BFS Explanation

I would use Kahn's Algorithm and maintain an indegree array representing the number of unfinished prerequisites for each course.

Initially, I would add all courses with zero indegree to a queue. Whenever I complete a course, I decrement the indegree of its dependent courses and enqueue any course whose indegree becomes zero.

Finally, I compare the number of completed courses with the total number of courses to determine whether a cycle exists.

- Time Complexity: O(V + E)
- Space Complexity: O(V + E)

### LC 210 — Course Schedule II

#### DFS Explanation

I would construct a directed graph from prerequisites to dependent courses and perform DFS using three-state cycle detection.

After processing all outgoing neighbors of a course, I would append it to a stack. Once every course has been processed, I reverse the stack to obtain a valid topological ordering.

If a cycle is detected, I return an empty list.

- Time Complexity: O(V + E)
- Space Complexity: O(V + E)

#### BFS Explanation

I would use Kahn's Algorithm and maintain the indegree of every course.

I would initially enqueue all available courses and append each course to the answer when it is removed from the queue. Then I would update the indegrees of its dependent courses.

If the answer contains exactly `numCourses` elements, I return the ordering. Otherwise, I return an empty list because a cycle exists.

- Time Complexity: O(V + E)
- Space Complexity: O(V + E)

---

## 15. Memory Tricks and Final Revision

### Trick 1 — Identify the Pattern

```text
Dependencies + Ordering = Topological Sort
```

### Trick 2 — Remember Graph Direction

```text
[a,b] means b comes before a.

graph[b].append(a)
indegree[a] += 1
```

### Trick 3 — Remember DFS States

```text
0 → White → Unvisited
1 → Gray  → Currently Visiting
2 → Black → Completely Processed
```

### Trick 4 — Remember Cycle Detection

```text
DFS:
Encounter VISITING node → Cycle

BFS:
Processed nodes < Total nodes → Cycle
```

### Trick 5 — Remember Ordering

```text
DFS → Finish first, append, reverse.
BFS → Process available nodes, append directly.
```

### Trick 6 — Remember Indegree

```text
Indegree = Number of unfinished prerequisites.

Indegree > 0 → Wait
Indegree = 0 → Ready
```

### Trick 7 — Remember LC 207 vs LC 210

```text
207 → Count completed courses.
210 → Store completed courses.
```

### Trick 8 — Remember Complexity

```text
Every vertex processed once.
Every edge examined once.

Time  = O(V + E)
Space = O(V + E)
```

### Final Revision Table

| Concept | Key Point |
|---------|-----------|
| Topological Sort | Dependency ordering |
| DAG | Directed graph without cycles |
| Indegree | Incoming edges |
| Outdegree | Outgoing edges |
| DFS Cycle Detection | Three states |
| BFS Cycle Detection | Processed node count |
| DFS Ordering | Reverse postorder |
| BFS Ordering | Queue processing order |
| Minimum Semesters | Level-order BFS |
| Smallest Ordering | Min Heap |
| Multiple Valid Orders | Multiple available nodes in a DAG |
| Directed Cycle | DFS / Kahn's Algorithm |
| Undirected Cycle | Union Find / DFS with Parent |

---

## Pattern 14 Completion Summary

- [x] Directed Graph Fundamentals
- [x] Directed Acyclic Graph (DAG)
- [x] Adjacency List Construction
- [x] Indegree and Outdegree
- [x] Three-State DFS
- [x] Directed Cycle Detection
- [x] DFS Reverse Postorder
- [x] Kahn's Algorithm
- [x] Disconnected Components
- [x] Multiple Valid Topological Orderings
- [x] LC 207 — Course Schedule
- [x] LC 210 — Course Schedule II
- [x] DFS and BFS Approach Comparison
- [x] Time and Space Complexity Analysis
- [x] Interview Follow-Up Questions

**Core Problems Completed: 2/2**

**Pattern 14 — Topological Sort ✅**

**Next Pattern: Pattern 15 — Union Find (Disjoint Set Union)**
