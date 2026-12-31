# Pattern 13 – Graphs (BFS and DFS)

## 1. Introduction

A Graph is a non-linear data structure consisting of vertices (nodes) and edges (connections between nodes).

A graph is mathematically represented as:

```text
G = (V, E)

V = Vertices
E = Edges
```

Graphs are particularly useful for representing relationships, connectivity, dependencies, networks and geographical structures.

Most fundamental graph problems can be solved using two traversal techniques.

- **Depth First Search (DFS)** – Explore a branch as deeply as possible before returning.
- **Breadth First Search (BFS)** – Explore nodes level by level.

### Problems Covered

| LC | Problem | Difficulty | Pattern |
|---|---|---|---|
| 200 | [Number of Islands](https://leetcode.com/problems/number-of-islands/) | Medium | DFS + Connected Components + Flood Fill |
| 994 | [Rotting Oranges](https://leetcode.com/problems/rotting-oranges/) | Medium | Multi-Source BFS |
| 133 | [Clone Graph](https://leetcode.com/problems/clone-graph/) | Medium | DFS + HashMap + Deep Copy |
| 1791 | [Find Center of Star Graph](https://leetcode.com/problems/find-center-of-star-graph/) | Easy | Graph Properties + Degree |

### Pattern Connection

| Previous Pattern | Application in Graphs |
|---|---|
| Pattern 01 – Arrays and Hashing | Visited sets and node mappings |
| Pattern 04 – Matrix Manipulation | Grid traversal and boundary validation |
| Pattern 07 – Stack | Iterative DFS |
| Pattern 09 – Queue | BFS and Multi-Source BFS |
| Pattern 10 – Binary Trees | Recursive DFS and level-order traversal |
| Pattern 12 – Trie | Exploring multiple neighboring branches |

### Real-World Applications

| Application | Vertices | Edges |
|---|---|---|
| Google Maps | Locations | Roads |
| Social Networks | Users | Friendships |
| Instagram | Users | Follow relationships |
| Computer Networks | Computers | Network connections |
| Flight Networks | Airports | Flights |
| Course Scheduling | Courses | Prerequisites |
| Web Crawling | Web pages | Hyperlinks |
| Dependency Management | Packages | Dependencies |

---

## 2. Graph Fundamentals

Consider the following graph.

```text
             0
           /   \
          1     2
           \   /
             3
             |
             4
             |
             5
```

### Graph Terminology

| Term | Definition | Example |
|---|---|---|
| Vertex | Individual element in a graph | 0, 1, 2, 3, 4, 5 |
| Edge | Connection between two vertices | [0,1] |
| Neighbor | Directly connected vertex | Neighbors of 0 = [1,2] |
| Degree | Number of incident edges | Degree of 3 = 3 |
| Indegree | Number of incoming directed edges | Directed graph property |
| Outdegree | Number of outgoing directed edges | Directed graph property |
| Path | Sequence of connected vertices | 0 → 1 → 3 → 4 |
| Path Length | Number of edges in a path | 3 |
| Cycle | Closed path returning to its starting vertex | 0 → 1 → 3 → 2 → 0 |
| Connected Component | Maximal group of mutually reachable vertices in an undirected graph | [0,1,2,3,4,5] |
| Isolated Vertex | Vertex without any incident edges | Degree = 0 |
| DAG | Directed Acyclic Graph | Course dependencies |

### Vertices and Edges

```python
vertices = [0, 1, 2, 3, 4, 5]

edges = [
    [0, 1],
    [0, 2],
    [1, 3],
    [2, 3],
    [3, 4],
    [4, 5]
]
```

```text
Total Vertices = 6
Total Edges = 6
```

### Degree of Each Vertex

| Vertex | Neighbors | Degree |
|---|---|---:|
| 0 | [1, 2] | 2 |
| 1 | [0, 3] | 2 |
| 2 | [0, 3] | 2 |
| 3 | [1, 2, 4] | 3 |
| 4 | [3, 5] | 2 |
| 5 | [4] | 1 |

### Important Degree Formula

```text
Sum of Degrees = 2 × Number of Edges

2 + 2 + 2 + 3 + 2 + 1 = 12

2 × 6 = 12
```

Every undirected edge contributes to the degree of both endpoints.

---

### 2.1 Types of Graphs

#### Undirected Graph

Edges can be traversed in both directions.

```text
0 ----- 1
|       |
2 ----- 3
```

For an edge between `u` and `v`:

```python
graph[u].append(v)
graph[v].append(u)
```

**Examples**

- Friendships.
- Two-way roads.
- Physical network connections.

#### Directed Graph

Edges have a specific direction.

```text
0 → 1 → 3
↓       ↑
2 ──────┘
```

For an edge from `u` to `v`:

```python
graph[u].append(v)
```

**Examples**

- Instagram followers.
- Course prerequisites.
- One-way roads.
- Software dependencies.

#### Weighted Graph

Every edge has an associated cost, distance or weight.

```text
        4
    0 ----- 1
    |       |
  2 |       | 5
    |       |
    2 ----- 3
        1
```

| Path | Total Cost |
|---|---:|
| 0 → 1 → 3 | 9 |
| 0 → 2 → 3 | 3 |

```python
graph[u].append((v, weight))
```

Common algorithms:

- Dijkstra's Algorithm.
- Bellman-Ford Algorithm.
- Prim's Algorithm.
- Kruskal's Algorithm.

#### Unweighted Graph

All edges have equal movement cost.

The shortest path is measured by the minimum number of edges.

**Preferred Algorithm:** BFS.

#### Cyclic Graph

A graph containing at least one cycle.

```text
0 → 1 → 2 → 0
```

#### Acyclic Graph

A graph containing no cycles.

A directed graph without cycles is called a Directed Acyclic Graph (DAG).

#### Connected Graph

Every vertex is reachable from every other vertex in an undirected graph.

#### Disconnected Graph

The graph contains multiple separate connected components.

```text
0 ----- 1 ----- 2

3 ----- 4

5
```

```text
Component 1 = [0,1,2]
Component 2 = [3,4]
Component 3 = [5]

Total Components = 3
```

An isolated vertex also counts as a connected component.

---

### 2.2 Trees vs Graphs

| Property | Binary Tree | General Graph |
|---|---|---|
| Root | One root | No mandatory root |
| Children | Maximum two | Flexible |
| Parent | One except root | No fixed parent requirement |
| Cycles | No | Possible |
| Connectivity | Connected | Can be disconnected |
| Paths between nodes | One simple path | Multiple or no paths possible |
| Number of edges | N - 1 | Depends on graph |
| Visited tracking | Usually unnecessary with child pointers | Usually required |
| Traversal | DFS / BFS | DFS / BFS |

### Important Observation

Every undirected tree is a connected, acyclic graph.

For a non-empty undirected tree:

- Exactly `N - 1` edges.
- All vertices are connected.
- No cycles exist.
- Exactly one simple path exists between every pair of vertices.

---

### 2.3 Important Graph Formulas

| Property | Formula |
|---|---|
| Graph representation | G = (V, E) |
| Tree edges | V - 1 |
| Minimum edges in a connected undirected graph | V - 1 |
| Maximum edges in a simple undirected graph | V(V - 1) / 2 |
| Maximum edges in a simple directed graph | V(V - 1) |
| Sum of undirected degrees | 2E |
| Sum of indegrees | E |
| Sum of outdegrees | E |
| Star graph center degree | V - 1 |
| Star graph leaf degree | 1 |
| BFS / DFS traversal | O(V + E) |

Maximum edge formulas assume no self-loops or duplicate edges.

---

## 3. How to Identify Graph Patterns

| Keywords / Requirements | Recommended Approach |
|---|---|
| Can we reach a destination? | DFS / BFS |
| Find all reachable vertices | DFS / BFS |
| Explore an entire region | DFS |
| Count separate groups | Connected Components |
| Number of islands | DFS / BFS |
| Flood Fill | DFS / BFS |
| Maximum area of an island | DFS / BFS |
| Minimum number of moves | BFS for equal-cost moves |
| Shortest path in an unweighted graph | BFS |
| Find nearest destination | BFS for equal-cost edges |
| Simultaneous spreading | Multi-Source BFS |
| Minimum time for infection | Multi-Source BFS |
| Distance from nearest zero | Multi-Source BFS |
| Clone a graph | DFS / BFS + HashMap |
| Explore all possible paths | DFS + Backtracking |
| Detect undirected cycles | DFS + Parent / Union Find |
| Detect directed cycles | DFS + Visiting State / Topological Sort |
| Course prerequisites | Topological Sort |
| Dependency ordering | Topological Sort |
| Merge multiple groups | Union Find |
| Redundant connection | Union Find |
| Divide vertices into two groups | Bipartite Graph / Coloring |
| Minimum cost with non-negative weights | Dijkstra |
| Edge weights restricted to 0 and 1 | 0-1 BFS |
| Minimum cost to connect all vertices | Minimum Spanning Tree |
| Common vertex among star graph edges | Graph Properties |

### Decision-Making Framework

```text
Do I need to explore a connected region?
    → DFS or BFS.

Do I need the minimum number of steps?
    → BFS for equal-cost movements.

Do I have multiple starting points?
    → Multi-Source BFS.

Do I need to count disconnected groups?
    → Connected Components.

Do I need to preserve relationships while copying objects?
    → DFS or BFS + HashMap.

Do I need to explore every possible path?
    → DFS + Backtracking.

Do I have prerequisite relationships?
    → Topological Sort.

Do I need to merge connected groups efficiently?
    → Union Find.

Do I need the minimum weighted path?
    → Dijkstra for non-negative weights.

Do I need to connect all vertices at minimum total cost?
    → Minimum Spanning Tree.

Can I solve the problem using a structural property?
    → Check degrees, edge counts and connectivity.
```

### DFS vs BFS Identification

| Requirement | DFS | BFS |
|---|---|---|
| Reachability | Yes | Yes |
| Connected components | Yes | Yes |
| Explore complete regions | Yes | Yes |
| Minimum unweighted distance | No direct guarantee | Yes |
| Simultaneous spreading | Less suitable | Preferred |
| All possible paths | Preferred with backtracking | Possible |
| Level-wise processing | Less direct | Preferred |
| Cycle detection | Yes | Yes, with appropriate logic |
| Deep copy of graph | Yes | Yes |

---

## 4. Graph Representation and Universal Templates

Consider the following graph.

```text
             0
           /   \
          1-----2
          |     |
          3     4
```

```python
n = 5

edges = [
    [0, 1],
    [0, 2],
    [1, 2],
    [1, 3],
    [2, 4]
]
```

### 4.1 Edge List

An edge list stores every connection as a pair of vertices.

```python
edges = [[0,1], [0,2], [1,2], [1,3], [2,4]]
```

**Space Complexity:** O(E)

Finding all neighbors of a particular node may require scanning the entire edge list.

**Neighbor Search:** O(E)

---

### 4.2 Adjacency Matrix

An adjacency matrix is a two-dimensional array of size `V × V`.

```text
matrix[i][j] = 1 → Edge exists.
matrix[i][j] = 0 → Edge does not exist.
```

| Node | 0 | 1 | 2 | 3 | 4 |
|---|---:|---:|---:|---:|---:|
| 0 | 0 | 1 | 1 | 0 | 0 |
| 1 | 1 | 0 | 1 | 1 | 0 |
| 2 | 1 | 1 | 0 | 0 | 1 |
| 3 | 0 | 1 | 0 | 0 | 0 |
| 4 | 0 | 0 | 1 | 0 | 0 |

### Implementation

```python
matrix = [[0] * n for _ in range(n)]

for u, v in edges:
    matrix[u][v] = 1
    matrix[v][u] = 1
```

### Checking Direct Connectivity

```python
if matrix[u][v] == 1:
    print("Directly connected")
```

**Time Complexity:** O(1)

**Space Complexity:** O(V²)

---

### 4.3 Adjacency List

Each vertex maintains a collection of its directly connected neighbors.

```python
graph = [
    [1, 2],
    [0, 2, 3],
    [0, 1, 4],
    [1],
    [2]
]
```

### Implementation

```python
graph = [[] for _ in range(n)]

for u, v in edges:
    graph[u].append(v)
    graph[v].append(u)
```

### Dry Run

| Edge | Updated Adjacency List |
|---|---|
| [0,1] | `[[1], [0], [], [], []]` |
| [0,2] | `[[1,2], [0], [0], [], []]` |
| [1,2] | `[[1,2], [0,2], [0,1], [], []]` |
| [1,3] | `[[1,2], [0,2,3], [0,1], [1], []]` |
| [2,4] | `[[1,2], [0,2,3], [0,1,4], [1], [2]]` |

### Alternative Using defaultdict

```python
from collections import defaultdict

graph = defaultdict(list)

for u, v in edges:
    graph[u].append(v)
    graph[v].append(u)
```

Account for isolated vertices separately when they do not appear in the edge list.

**Time Complexity:** O(V + E)

**Space Complexity:** O(V + E)

---

### 4.4 Universal Graph Construction Templates

#### Undirected Unweighted Graph

```python
graph = [[] for _ in range(n)]

for u, v in edges:
    graph[u].append(v)
    graph[v].append(u)
```

#### Directed Unweighted Graph

```python
graph = [[] for _ in range(n)]

for u, v in edges:
    graph[u].append(v)
```

#### Undirected Weighted Graph

```python
graph = [[] for _ in range(n)]

for u, v, weight in edges:
    graph[u].append((v, weight))
    graph[v].append((u, weight))
```

#### Directed Weighted Graph

```python
graph = [[] for _ in range(n)]

for u, v, weight in edges:
    graph[u].append((v, weight))
```

### Important Comparison

| Graph Type | Reverse Edge | Store Weight |
|---|---|---|
| Undirected | Yes | No |
| Directed | No | No |
| Weighted Undirected | Yes | Yes |
| Weighted Directed | No | Yes |

For vertices numbered from 1 to `n`:

```python
graph = [[] for _ in range(n + 1)]
```

---

### 4.5 Recursive DFS Universal Template

**Depth First Search**

```python
visited = set()
ans = []

def dfs(node):
    visited.add(node)
    ans.append(node)

    for neighbor in graph[node]:
        if neighbor not in visited:
            dfs(neighbor)

dfs(0)
```

### Algorithm

1. Start from a given vertex.
2. Mark the current vertex as visited.
3. Process the current vertex.
4. Explore every unvisited neighbor recursively.
5. Return when all neighbors have been explored.

### Example

```text
              0
            /   \
           1     2
          / \     \
         3   4-----5
```

```python
graph = [
    [1, 2],
    [0, 3, 4],
    [0, 5],
    [1],
    [1, 5],
    [2, 4]
]
```

### Recursive Call Flow

```text
dfs(0)
    dfs(1)
        Skip 0

        dfs(3)
            Skip 1
        Return

        dfs(4)
            Skip 1

            dfs(5)
                dfs(2)
                    Skip 0
                    Skip 5
                Return

                Skip 4
            Return
        Return
    Return

    Skip 2
Return
```

### Dry Run

| Step | Node | Recursion Stack | Traversal |
|---|---:|---|---|
| 1 | 0 | [0] | [0] |
| 2 | 1 | [0,1] | [0,1] |
| 3 | 3 | [0,1,3] | [0,1,3] |
| 4 | 4 | [0,1,4] | [0,1,3,4] |
| 5 | 5 | [0,1,4,5] | [0,1,3,4,5] |
| 6 | 2 | [0,1,4,5,2] | [0,1,3,4,5,2] |

```text
Output: [0,1,3,4,5,2]
```

Traversal order depends on the order in which neighbors are explored.

**Time Complexity:** O(V + E)

**Auxiliary Space:** O(V)

---

### 4.6 Iterative DFS Universal Template

An explicit stack can replace the recursive call stack.

```python
def dfs(graph, start):
    stack = [start]
    visited = {start}
    ans = []

    while stack:
        node = stack.pop()
        ans.append(node)

        for neighbor in reversed(graph[node]):
            if neighbor not in visited:
                visited.add(neighbor)
                stack.append(neighbor)

    return ans
```

### Important Observation

Marking vertices when pushing them prevents duplicate stack entries.

The exact traversal order may differ from recursive DFS when multiple vertices share neighbors.

**Time Complexity:** O(V + E)

**Auxiliary Space:** O(V)

---

### 4.7 BFS Universal Template

**Breadth First Search**

```python
from collections import deque

def bfs(graph, start):
    queue = deque([start])
    visited = {start}
    ans = []

    while queue:
        node = queue.popleft()
        ans.append(node)

        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)

    return ans
```

### Algorithm

1. Initialize a queue with the starting vertex.
2. Mark the starting vertex as visited.
3. Remove the front vertex from the queue.
4. Explore all its unvisited neighbors.
5. Mark neighbors as visited before inserting them into the queue.
6. Continue until the queue becomes empty.

### Dry Run

Using the same graph:

```text
              0
            /   \
           1     2
          / \     \
         3   4-----5
```

| Step | Popped | Newly Added | Queue After Processing | Traversal |
|---|---:|---|---|---|
| 1 | 0 | 1,2 | [1,2] | [0] |
| 2 | 1 | 3,4 | [2,3,4] | [0,1] |
| 3 | 2 | 5 | [3,4,5] | [0,1,2] |
| 4 | 3 | None | [4,5] | [0,1,2,3] |
| 5 | 4 | None | [5] | [0,1,2,3,4] |
| 6 | 5 | None | [] | [0,1,2,3,4,5] |

```text
Output: [0,1,2,3,4,5]
```

**Time Complexity:** O(V + E)

**Auxiliary Space:** O(V)

---

### 4.8 BFS Level-Order Template

Use this template when each BFS level represents a separate unit of time, movement or distance.

```python
from collections import deque

queue = deque([start])
visited = {start}
levels = []

while queue:
    size = len(queue)
    level = []

    for _ in range(size):
        node = queue.popleft()
        level.append(node)

        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)

    levels.append(level)
```

### Important Formula

```python
size = len(queue)
```

Capturing the current queue size separates the current level from newly discovered vertices.

### Example

```text
Level 0 = [0]
Level 1 = [1,2]
Level 2 = [3,4,5]
```

---

### 4.9 Shortest Path BFS Template

BFS discovers vertices in increasing order of their shortest unweighted distance from the starting vertex.

```python
from collections import deque

def shortestPath(graph, start, target):
    queue = deque([(start, 0)])
    visited = {start}

    while queue:
        node, distance = queue.popleft()

        if node == target:
            return distance

        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append((neighbor, distance + 1))

    return -1
```

### Example

```text
0 ----- 1 ----- 3 ----- 4
|                       |
2 --------------------- 5
```

| Path | Distance |
|---|---:|
| 0 → 1 → 3 → 4 → 5 | 4 |
| 0 → 2 → 5 | 2 |

```text
Shortest Distance = 2
```

### Why BFS Finds the Shortest Path

Every vertex at distance `d` is processed before vertices at distance `d + 1`.

Therefore, the first discovery of a vertex provides its shortest distance when all edges have equal cost.

---

### 4.10 Multi-Source BFS Template

When multiple starting points spread simultaneously, initialize the queue with all sources before beginning traversal.

```python
from collections import deque

def multiSourceBFS(graph, sources):
    queue = deque()
    distance = {}

    for source in sources:
        if source not in distance:
            queue.append(source)
            distance[source] = 0

    while queue:
        node = queue.popleft()

        for neighbor in graph[node]:
            if neighbor not in distance:
                distance[neighbor] = distance[node] + 1
                queue.append(neighbor)

    return distance
```

### Example

```text
0 ----- 1 ----- 2 ----- 3 ----- 4 ----- 5 ----- 6
```

Starting sources:

```text
[0,6]
```

| Time | Newly Reached Vertices |
|---|---|
| 0 | [0,6] |
| 1 | [1,5] |
| 2 | [2,4] |
| 3 | [3] |

### Important Applications

- Rotting Oranges.
- Distance from nearest zero.
- Fire spreading.
- Nearest hospital.
- Simultaneous infection.
- Minimum time to spread information.

---

### 4.11 Connected Components Template

Use an outer loop to discover every disconnected component of an undirected graph.

```python
def countComponents(graph):
    visited = set()
    count = 0

    def dfs(node):
        visited.add(node)

        for neighbor in graph[node]:
            if neighbor not in visited:
                dfs(neighbor)

    for node in range(len(graph)):
        if node not in visited:
            count += 1
            dfs(node)

    return count
```

### Example

```text
0 ----- 1 ----- 2

3 ----- 4

5 ----- 6
```

### Dry Run

| Node | Already Visited? | Action | Visited After DFS | Count |
|---:|---|---|---|---:|
| 0 | No | Start DFS | {0,1,2} | 1 |
| 1 | Yes | Skip | {0,1,2} | 1 |
| 2 | Yes | Skip | {0,1,2} | 1 |
| 3 | No | Start DFS | {0,1,2,3,4} | 2 |
| 4 | Yes | Skip | {0,1,2,3,4} | 2 |
| 5 | No | Start DFS | {0,1,2,3,4,5,6} | 3 |
| 6 | Yes | Skip | {0,1,2,3,4,5,6} | 3 |

```text
Output: 3
```

### Memory Trick

```text
Every new DFS initiated by the outer loop
represents one new connected component.
```

---

## 5. Matrix as a Graph and Important Python Concepts

### 5.1 Understanding Matrix as an Implicit Graph

Consider the following matrix.

```python
grid = [
    [1, 1, 0],
    [1, 0, 1],
    [0, 1, 1]
]
```

| | Column 0 | Column 1 | Column 2 |
|---|---|---|---|
| Row 0 | 🟩 | 🟩 | ⬜ |
| Row 1 | 🟩 | ⬜ | 🟦 |
| Row 2 | ⬜ | 🟦 | 🟦 |

Every valid cell represents a vertex.

Every allowed movement between neighboring cells represents an edge.

```text
Component 1 = [(0,0), (0,1), (1,0)]

Component 2 = [(1,2), (2,2), (2,1)]

Total Connected Components = 2
```

A separate adjacency list is unnecessary because the matrix already provides the neighborhood structure.

### Matrix vs Graph

| Matrix | Graph |
|---|---|
| Cell | Vertex |
| Valid neighboring cell | Adjacent vertex |
| Movement | Edge |
| Connected land cells | Connected component |
| Row and column | Vertex identification |
| Boundary condition | Valid vertex check |
| Visited cell | Visited vertex |

---

### 5.2 Matrix Dimensions

```python
rows = len(grid)
cols = len(grid[0])
```

For a non-empty rectangular matrix:

```python
grid = [
    [1, 2, 3, 4],
    [5, 6, 7, 8],
    [9, 10, 11, 12]
]
```

```text
rows = 3
cols = 4
```

### Matrix Traversal

```python
for r in range(rows):
    for c in range(cols):
        pass
```

### Memory Trick

```text
grid[row][column]

First index  → Vertical movement.
Second index → Horizontal movement.
```

---

### 5.3 Four-Directional Movement

| Direction | Row Change | Column Change | Formula |
|---|---:|---:|---|
| Up | -1 | 0 | `(r-1, c)` |
| Down | 1 | 0 | `(r+1, c)` |
| Left | 0 | -1 | `(r, c-1)` |
| Right | 0 | 1 | `(r, c+1)` |

### Universal Directions Array

```python
directions = [
    (-1, 0),
    (1, 0),
    (0, -1),
    (0, 1)
]
```

### Calculate Neighbor Coordinates

```python
for dr, dc in directions:
    nr = r + dr
    nc = c + dc
```

| Variable | Meaning |
|---|---|
| `r` | Current row |
| `c` | Current column |
| `dr` | Change in row |
| `dc` | Change in column |
| `nr` | Neighboring row |
| `nc` | Neighboring column |

### Dry Run

```text
Current Position = (1,1)
```

| dr | dc | nr | nc | Neighbor |
|---:|---:|---:|---:|---|
| -1 | 0 | 0 | 1 | (0,1) |
| 1 | 0 | 2 | 1 | (2,1) |
| 0 | -1 | 1 | 0 | (1,0) |
| 0 | 1 | 1 | 2 | (1,2) |

---

### 5.4 Eight-Directional Movement

Some problems also allow diagonal movement.

```python
directions = [
    (-1, 0), (1, 0),
    (0, -1), (0, 1),
    (-1, -1), (-1, 1),
    (1, -1), (1, 1)
]
```

Always verify whether diagonal movements are permitted.

---

### 5.5 Matrix Boundary Conditions

```python
if 0 <= nr < rows and 0 <= nc < cols:
    pass
```

Equivalent to:

```python
if nr < 0 or nr >= rows or nc < 0 or nc >= cols:
    return
```

### Complete Neighbor Validation

```python
if (
    0 <= nr < rows
    and 0 <= nc < cols
    and (nr, nc) not in visited
    and grid[nr][nc] == 1
):
    pass
```

Boundary checks must occur before accessing matrix elements.

---

### 5.6 Matrix DFS Universal Template

#### Using a Visited Set

```python
rows, cols = len(grid), len(grid[0])
visited = set()

def dfs(r, c):
    if not (0 <= r < rows and 0 <= c < cols):
        return

    if (r, c) in visited or grid[r][c] != 1:
        return

    visited.add((r, c))

    dfs(r - 1, c)
    dfs(r + 1, c)
    dfs(r, c - 1)
    dfs(r, c + 1)
```

#### Using In-Place Modification

```python
def dfs(r, c):
    if not (0 <= r < rows and 0 <= c < cols):
        return

    if grid[r][c] != 1:
        return

    grid[r][c] = 0

    dfs(r - 1, c)
    dfs(r + 1, c)
    dfs(r, c - 1)
    dfs(r, c + 1)
```

In-place modification is useful when changing the original matrix is permitted.

---

### 5.7 Matrix BFS Universal Template

```python
from collections import deque

directions = [(-1,0), (1,0), (0,-1), (0,1)]

def bfs(r, c):
    queue = deque([(r, c)])
    visited.add((r, c))

    while queue:
        row, col = queue.popleft()

        for dr, dc in directions:
            nr = row + dr
            nc = col + dc

            if (
                0 <= nr < rows
                and 0 <= nc < cols
                and (nr, nc) not in visited
                and grid[nr][nc] == 1
            ):
                visited.add((nr, nc))
                queue.append((nr, nc))
```

The starting cell must be valid and unvisited.

---

### 5.8 Why Do We Need a Visited Set?

Consider an undirected graph.

```text
0 ----- 1
 \     /
    2
```

Without visited tracking:

```text
dfs(0)
    dfs(1)
        dfs(0)
            dfs(1)
                dfs(0)
                    ...
```

The traversal continues revisiting previously explored vertices.

### Correct Approach

```python
visited = set()

def dfs(node):
    visited.add(node)

    for neighbor in graph[node]:
        if neighbor not in visited:
            dfs(neighbor)
```

### Different Ways to Track Visited Nodes

| Approach | Usage |
|---|---|
| HashSet | Arbitrary vertex labels |
| Boolean Array | Integer-indexed vertices |
| In-place matrix modification | Grid problems |
| Dictionary | Store visited status and additional information |
| Distance array | Shortest path algorithms |

---

### 5.9 When to Mark Visited

| Algorithm | When to Mark |
|---|---|
| Recursive DFS | Before exploring neighbors |
| BFS | When inserting into the queue |
| Iterative DFS | When pushing, or when popping with duplicate checks |
| Clone Graph | Before recursively cloning neighbors |
| Backtracking | Before exploring, then undo when required |

### Why Mark Visited During Queue Insertion?

```text
              0
            /   \
           1     2
            \   /
              3
```

Both nodes 1 and 2 share neighbor 3.

#### Marking Only When Popping

| Operation | Queue |
|---|---|
| Initially | [0] |
| Process 0 | [1,2] |
| Process 1 | [2,3] |
| Process 2 | [3,3] |

Node 3 is inserted twice.

#### Marking When Enqueuing

| Operation | Queue |
|---|---|
| Initially | [0] |
| Process 0 | [1,2] |
| Process 1 | [2,3] |
| Process 2 | [3] |

```python
if neighbor not in visited:
    visited.add(neighbor)
    queue.append(neighbor)
```

This prevents duplicate queue entries.

---

## 6. Problems Practiced

# 6.1 LC 200 – Number of Islands

**Problem:** [LeetCode 200](https://leetcode.com/problems/number-of-islands/)

**Difficulty:** Medium

**Pattern:** DFS + Connected Components + Flood Fill

### Problem Statement

Given an `M × N` grid containing land and water, return the total number of islands.

- `"1"` represents land.
- `"0"` represents water.
- Land cells are connected horizontally or vertically.
- Diagonal connections are prohibited.

### Example 1

```python
grid = [
    ["1","1","1","1","0"],
    ["1","1","0","1","0"],
    ["1","1","0","0","0"],
    ["0","0","0","0","0"]
]
```

| | C0 | C1 | C2 | C3 | C4 |
|---|---|---|---|---|---|
| R0 | 🟩 | 🟩 | 🟩 | 🟩 | 🌊 |
| R1 | 🟩 | 🟩 | 🌊 | 🟩 | 🌊 |
| R2 | 🟩 | 🟩 | 🌊 | 🌊 | 🌊 |
| R3 | 🌊 | 🌊 | 🌊 | 🌊 | 🌊 |

```text
Output: 1
```

### Example 2

```python
grid = [
    ["1","1","0","0","0"],
    ["1","1","0","0","0"],
    ["0","0","1","0","0"],
    ["0","0","0","1","1"]
]
```

| | C0 | C1 | C2 | C3 | C4 |
|---|---|---|---|---|---|
| R0 | 🟩 | 🟩 | 🌊 | 🌊 | 🌊 |
| R1 | 🟩 | 🟩 | 🌊 | 🌊 | 🌊 |
| R2 | 🌊 | 🌊 | 🟨 | 🌊 | 🌊 |
| R3 | 🌊 | 🌊 | 🌊 | 🟪 | 🟪 |

```text
Island 1 = Four connected cells.
Island 2 = One isolated cell.
Island 3 = Two connected cells.

Output: 3
```

### Pattern Identification

| Observation | Concept |
|---|---|
| Matrix | Implicit graph |
| Land cell | Vertex |
| Adjacent land cells | Connected vertices |
| Entire island | Connected component |
| Number of islands | Count connected components |

---

### Approach 1 – DFS + Visited Array

#### Intuition

Maintain a separate visited matrix to identify cells belonging to previously discovered islands.

Whenever an unvisited land cell is encountered, initiate DFS to explore its entire island.

#### Algorithm

1. Initialize a visited matrix with False.
2. Traverse every cell using nested loops.
3. If the current cell contains unvisited land, increment the island count.
4. Perform DFS in all four directions.
5. Mark every connected land cell as visited.
6. Return the total island count.

#### Code

```python
class Solution:
    def numIslands(self, grid: list[list[str]]) -> int:
        rows, cols = len(grid), len(grid[0])
        visited = [[False] * cols for _ in range(rows)]
        count = 0

        def dfs(r, c):
            if not (0 <= r < rows and 0 <= c < cols):
                return

            if visited[r][c] or grid[r][c] == "0":
                return

            visited[r][c] = True

            dfs(r - 1, c)
            dfs(r + 1, c)
            dfs(r, c - 1)
            dfs(r, c + 1)

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == "1" and not visited[r][c]:
                    count += 1
                    dfs(r, c)

        return count
```

#### Complexity

- **Time Complexity:** O(M × N)
- **Visited Matrix:** O(M × N)
- **Recursion Stack:** O(M × N) worst case.
- **Total Auxiliary Space:** O(M × N)

**Bottleneck:** Additional memory required to maintain the visited matrix.

---

### Approach 2 – Optimal In-Place DFS

#### Intuition

Instead of maintaining a separate visited matrix, convert every visited land cell into water.

This prevents the outer loop and subsequent DFS calls from processing the same land cell again.

This technique is commonly called Flood Fill.

#### Algorithm

1. Initialize rows, columns and island count.
2. Traverse the entire matrix.
3. Increment the island count whenever an unvisited land cell is discovered.
4. Perform DFS and convert the current land cell into water.
5. Recursively explore all four directions.
6. Return the final island count.

### Important Conditions

```python
# Boundary validation
if not (0 <= row < rows and 0 <= col < cols):
    return
```

```python
# Water or previously visited cell
if grid[row][col] == "0":
    return
```

```python
# Mark visited
grid[row][col] = "0"
```

### Optimal Recursive Code

```python
class Solution:
    def numIslands(self, grid: list[list[str]]) -> int:
        rows, cols = len(grid), len(grid[0])
        count = 0

        def dfs(row, col):
            if not (0 <= row < rows and 0 <= col < cols):
                return

            if grid[row][col] == "0":
                return

            # Mark visited before exploring neighbors
            grid[row][col] = "0"

            dfs(row - 1, col)
            dfs(row + 1, col)
            dfs(row, col - 1)
            dfs(row, col + 1)

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == "1":
                    count += 1
                    dfs(r, c)

        return count
```

---

### Detailed Dry Run

```text
Input:

[
    ["1","1","0","0","0"],
    ["1","1","0","0","0"],
    ["0","0","1","0","0"],
    ["0","0","0","1","1"]
]

Initially:

rows = 4
cols = 5
count = 0
```

### Step 1 – Encounter Land at (0,0)

```text
count = 1
```

### Recursive Call Flow

```text
dfs(0,0)
    Mark (0,0) as "0"

    dfs(-1,0) → Out of bounds

    dfs(1,0)
        Mark (1,0) as "0"

        dfs(0,0)  → Already visited
        dfs(2,0)  → Water
        dfs(1,-1) → Out of bounds

        dfs(1,1)
            Mark (1,1) as "0"

            dfs(0,1)
                Mark (0,1) as "0"

                All neighbors invalid or visited.

                Return

            dfs(2,1) → Water
            dfs(1,0) → Already visited
            dfs(1,2) → Water

            Return

        Return

    dfs(0,-1) → Out of bounds
    dfs(0,1)  → Already visited

    Return
```

### Grid After First DFS

```python
[
    ["0","0","0","0","0"],
    ["0","0","0","0","0"],
    ["0","0","1","0","0"],
    ["0","0","0","1","1"]
]
```

### Step 2 – Encounter Land at (2,2)

```text
count = 2

dfs(2,2)
    Mark (2,2) as "0"

    All four neighbors are water.

    Return
```

### Grid After Second DFS

```python
[
    ["0","0","0","0","0"],
    ["0","0","0","0","0"],
    ["0","0","0","1","1"]
]
```

### Step 3 – Encounter Land at (3,3)

```text
count = 3

dfs(3,3)
    Mark (3,3) as "0"

    dfs(3,4)
        Mark (3,4) as "0"
        Return

    Return
```

### Final Grid

```python
[
    ["0","0","0","0","0"],
    ["0","0","0","0","0"],
    ["0","0","0","0","0"],
    ["0","0","0","0","0"]
]
```

### Complete Dry Run Table

| DFS Start | Connected Land Cells | Island Count |
|---|---|---:|
| (0,0) | (0,0), (1,0), (1,1), (0,1) | 1 |
| (2,2) | (2,2) | 2 |
| (3,3) | (3,3), (3,4) | 3 |

```text
Output: 3
```

---

### Why Mark Visited Before Recursive Calls?

Consider the following matrix.

```python
grid = [["1", "1"]]
```

#### Incorrect – Marking After Recursion

```text
dfs(0,0)
    dfs(0,1)
        dfs(0,0)
            dfs(0,1)
                dfs(0,0)
                    ...
```

Neither cell has been marked as visited.

The recursive calls continue until a recursion error occurs.

#### Correct – Marking Before Recursion

```text
dfs(0,0)
    Mark (0,0) as "0"

    dfs(0,1)
        Mark (0,1) as "0"

        dfs(0,0)
            Already visited → Return

        Return

    Return
```

### Why Is `nonlocal count` Unnecessary?

The island count is incremented inside the main function's nested loops.

The recursive helper only modifies the grid.

Since the helper does not reassign `count`, `nonlocal` is unnecessary.

---

### Approach 3 – Iterative BFS

**Alternative approach for revision.**

#### Algorithm

1. Traverse the matrix using nested loops.
2. Whenever land is discovered, increment the count.
3. Add the starting cell to the queue and mark it as visited.
4. Explore all four neighbors.
5. Add valid land neighbors to the queue after marking them.
6. Continue until the entire island is visited.

#### Code

```python
from collections import deque

class Solution:
    def numIslands(self, grid: list[list[str]]) -> int:
        rows, cols = len(grid), len(grid[0])
        count = 0

        directions = [(-1,0), (1,0), (0,-1), (0,1)]

        def bfs(r, c):
            queue = deque([(r, c)])
            grid[r][c] = "0"

            while queue:
                row, col = queue.popleft()

                for dr, dc in directions:
                    nr = row + dr
                    nc = col + dc

                    if (
                        0 <= nr < rows
                        and 0 <= nc < cols
                        and grid[nr][nc] == "1"
                    ):
                        grid[nr][nc] = "0"
                        queue.append((nr, nc))

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == "1":
                    count += 1
                    bfs(r, c)

        return count
```

### BFS Dry Run

Consider the first island from the previous example.

| Step | Popped | Newly Added | Queue After Processing |
|---|---|---|---|
| 1 | (0,0) | (1,0), (0,1) | [(1,0),(0,1)] |
| 2 | (1,0) | (1,1) | [(0,1),(1,1)] |
| 3 | (0,1) | None | [(1,1)] |
| 4 | (1,1) | None | [] |

The entire island has been visited.

The count remains 1 during this BFS.

### Why Don't We Need `size = len(queue)`?

We only need to explore the complete connected component.

Tracking individual BFS levels is unnecessary because the problem does not require distance or elapsed time.

### Complexity Comparison

| Approach | Time | Auxiliary Space |
|---|---|---|
| DFS + Visited Matrix | O(M × N) | O(M × N) |
| In-place DFS | O(M × N) | O(M × N) worst case |
| In-place BFS | O(M × N) | O(M × N) worst case |

In-place DFS eliminates the visited matrix but still requires recursion stack space.

For sufficiently large connected regions, Python's recursion limit may be exceeded. Iterative BFS or DFS avoids this limitation.

### Edge Cases

| Input | Output |
|---|---:|
| `[["1"]]` | 1 |
| `[["0"]]` | 0 |
| `[["0","0"],["0","0"]]` | 0 |
| `[["1","1"],["1","1"]]` | 1 |
| `[["1","0"],["0","1"]]` | 2 |
| `[["1","0","1","1","0","1"]]` | 3 |
| `[["1"],["0"],["1"]]` | 2 |

### Key Takeaways

- A matrix can represent an implicit graph.
- Every island represents a connected component.
- Increment the island count only when initiating a new traversal.
- Mark cells as visited before exploring their neighbors.
- In-place modification eliminates the separate visited matrix.
- Explore only four directions.
- Grid values are strings `"1"` and `"0"`.
- DFS does not need to return a calculated value.

### Memory Trick

```text
Outer Loop → Discover a new island.
Count      → Record the island.
DFS/BFS    → Explore the entire island.
Mark "0"   → Prevent revisiting.
```

---

# 6.2 LC 994 – Rotting Oranges

**Problem:** [LeetCode 994](https://leetcode.com/problems/rotting-oranges/)

**Difficulty:** Medium

**Pattern:** Graph + Multi-Source BFS + Level-Order Traversal

### Problem Statement

Given an `M × N` grid, each cell contains one of three possible values.

| Value | Meaning |
|---|---|
| 0 | Empty cell |
| 1 | Fresh orange |
| 2 | Rotten orange |

Every minute, a fresh orange adjacent to a rotten orange becomes rotten.

Rotting occurs simultaneously in four directions.

Return the minimum number of minutes required for all fresh oranges to become rotten.

Return `-1` if some fresh oranges cannot be reached.

### Example 1

```python
grid = [
    [2,1,1],
    [1,1,0],
    [0,1,1]
]
```

```text
Output: 4
```

### Example 2

```python
grid = [
    [2,1,1],
    [0,1,1],
    [1,0,1]
]
```

The fresh orange at `(2,0)` is isolated by empty cells.

```text
Output: -1
```

### Example 3

```python
grid = [[0,2]]
```

No fresh oranges exist initially.

```text
Output: 0
```

### Pattern Identification

| Observation | Concept |
|---|---|
| Matrix | Implicit graph |
| Minimum time | BFS |
| Multiple starting points | Multi-Source BFS |
| Simultaneous spreading | Level-order traversal |
| Four-directional movement | Directions array |
| Unreachable fresh oranges | Remaining fresh count |

---

### Approach 1 – Brute Force Matrix Simulation

#### Intuition

Simulate the spreading process minute by minute.

During every minute, traverse the entire matrix and identify fresh oranges adjacent to currently rotten oranges.

Store newly infected oranges separately to ensure that they only start spreading during the next minute.

#### Algorithm

1. Count the initial fresh oranges.
2. Traverse the entire matrix to identify fresh oranges adjacent to rotten oranges.
3. Store newly infected positions separately.
4. After completing the matrix traversal, update all newly infected cells.
5. Increment the elapsed minutes.
6. Repeat until all oranges are rotten or no further infection is possible.

#### Code

```python
class Solution:
    def orangesRotting(self, grid: list[list[int]]) -> int:
        rows, cols = len(grid), len(grid[0])
        minutes = 0

        directions = [(-1,0), (1,0), (0,-1), (0,1)]

        fresh = sum(row.count(1) for row in grid)

        while fresh > 0:
            infected = []

            for r in range(rows):
                for c in range(cols):
                    if grid[r][c] != 1:
                        continue

                    for dr, dc in directions:
                        nr, nc = r + dr, c + dc

                        if (
                            0 <= nr < rows
                            and 0 <= nc < cols
                            and grid[nr][nc] == 2
                        ):
                            infected.append((r, c))
                            break

            if not infected:
                return -1

            # Apply all infections simultaneously
            for r, c in infected:
                grid[r][c] = 2

            fresh -= len(infected)
            minutes += 1

        return minutes
```

### Complexity

- **Time Complexity:** O((M × N)²) worst case.
- **Auxiliary Space:** O(M × N).

**Bottleneck:** Repeatedly scanning the entire matrix during every minute.

---

### Approach 2 – Optimal Multi-Source BFS

#### Intuition

All initially rotten oranges begin spreading simultaneously.

Insert every initial rotten orange into the queue before starting BFS.

Each BFS level represents one minute of spreading.

Maintain a fresh orange counter to determine whether all fresh oranges have been reached.

### Phase 1 – Initialize the Queue

1. Initialize an empty queue.
2. Initialize fresh orange count and minutes to zero.
3. Traverse the entire matrix.
4. Insert every rotten orange's coordinates into the queue.
5. Count every fresh orange.

### Phase 2 – Perform BFS

1. Continue while the queue is non-empty and fresh oranges remain.
2. Capture the current queue size.
3. Process exactly those many rotten oranges.
4. Explore all four neighboring cells.
5. Immediately convert valid fresh oranges into rotten oranges.
6. Decrement the fresh count and enqueue newly rotten oranges.
7. Increment minutes after completing the current BFS level.

### Phase 3 – Return the Answer

- If no fresh oranges remain, return minutes.
- Otherwise, return `-1`.

### Important Conditions

```python
while queue and fresh > 0:
```

```python
size = len(queue)
```

```python
if (
    0 <= nr < rows
    and 0 <= nc < cols
    and grid[nr][nc] == 1
):
```

```python
grid[nr][nc] = 2
fresh -= 1
queue.append((nr, nc))
```

### Optimal Code

```python
from collections import deque

class Solution:
    def orangesRotting(self, grid: list[list[int]]) -> int:
        rows, cols = len(grid), len(grid[0])
        fresh, minutes = 0, 0

        directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
        queue = deque()

        # Collect all starting points and count fresh oranges
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 2:
                    queue.append((r, c))
                elif grid[r][c] == 1:
                    fresh += 1

        while queue and fresh > 0:
            size = len(queue)

            # Process one minute at a time
            for _ in range(size):
                row, col = queue.popleft()

                for dr, dc in directions:
                    nr = row + dr
                    nc = col + dc

                    if (
                        0 <= nr < rows
                        and 0 <= nc < cols
                        and grid[nr][nc] == 1
                    ):
                        # Mark immediately to prevent duplicate infection
                        grid[nr][nc] = 2
                        fresh -= 1
                        queue.append((nr, nc))

            minutes += 1

        return minutes if fresh == 0 else -1
```

---

### Dry Run 1 – Single Starting Point

```python
grid = [
    [2,1,1],
    [1,1,0],
    [0,1,1]
]
```

### Initially – Minute 0

```text
queue = [(0,0)]
fresh = 6
minutes = 0
```

| | C0 | C1 | C2 |
|---|---|---|---|
| R0 | 🟤 | 🍊 | 🍊 |
| R1 | 🍊 | 🍊 | ⬜ |
| R2 | ⬜ | 🍊 | 🍊 |

### Minute 1

```text
size = 1

Pop (0,0)

Up    → (-1,0) Out of bounds
Down  → (1,0)  Fresh → Rotten
Left  → (0,-1) Out of bounds
Right → (0,1)  Fresh → Rotten
```

```text
queue = [(1,0),(0,1)]
fresh = 4
minutes = 1
```

| | C0 | C1 | C2 |
|---|---|---|---|
| R0 | 🟤 | 🟤 | 🍊 |
| R1 | 🟤 | 🍊 | ⬜ |
| R2 | ⬜ | 🍊 | 🍊 |

### Minute 2

```text
size = 2

Pop (1,0)
    Infect (1,1)

Pop (0,1)
    Infect (0,2)
    Skip (1,1) because it is already rotten.
```

```text
queue = [(1,1),(0,2)]
fresh = 2
minutes = 2
```

| | C0 | C1 | C2 |
|---|---|---|---|
| R0 | 🟤 | 🟤 | 🟤 |
| R1 | 🟤 | 🟤 | ⬜ |
| R2 | ⬜ | 🍊 | 🍊 |

### Minute 3

```text
size = 2

Pop (1,1)
    Infect (2,1)

Pop (0,2)
    No fresh neighbors.
```

```text
queue = [(2,1)]
fresh = 1
minutes = 3
```

| | C0 | C1 | C2 |
|---|---|---|---|
| R0 | 🟤 | 🟤 | 🟤 |
| R1 | 🟤 | 🟤 | ⬜ |
| R2 | ⬜ | 🟤 | 🍊 |

### Minute 4

```text
size = 1

Pop (2,1)
    Infect (2,2)
```

```text
queue = [(2,2)]
fresh = 0
minutes = 4
```

| | C0 | C1 | C2 |
|---|---|---|---|
| R0 | 🟤 | 🟤 | 🟤 |
| R1 | 🟤 | 🟤 | ⬜ |
| R2 | ⬜ | 🟤 | 🟤 |

The BFS terminates because no fresh oranges remain.

```text
Output: 4
```

### Complete Dry Run Table

| Minute | Size | Newly Rotten | Fresh Remaining |
|---|---:|---|---:|
| 0 | — | (0,0) initially | 6 |
| 1 | 1 | (1,0), (0,1) | 4 |
| 2 | 2 | (1,1), (0,2) | 2 |
| 3 | 2 | (2,1) | 1 |
| 4 | 1 | (2,2) | 0 |

---

### Dry Run 2 – Multiple Starting Points

```python
grid = [
    [2,1,1],
    [1,1,1],
    [1,1,2]
]
```

### Minute 0

```text
queue = [(0,0),(2,2)]
fresh = 7
minutes = 0
```

| | C0 | C1 | C2 |
|---|---|---|---|
| R0 | 🟤 | 🍊 | 🍊 |
| R1 | 🍊 | 🍊 | 🍊 |
| R2 | 🍊 | 🍊 | 🟤 |

### Minute 1

| Popped Orange | Newly Rotten Oranges | Fresh Remaining |
|---|---|---:|
| (0,0) | (1,0), (0,1) | 5 |
| (2,2) | (1,2), (2,1) | 3 |

```text
queue = [(1,0),(0,1),(1,2),(2,1)]
fresh = 3
minutes = 1
```

| | C0 | C1 | C2 |
|---|---|---|---|
| R0 | 🟤 | 🟤 | 🍊 |
| R1 | 🟤 | 🍊 | 🟤 |
| R2 | 🍊 | 🟤 | 🟤 |

### Minute 2

| Popped Orange | Newly Rotten Oranges | Fresh Remaining |
|---|---|---:|
| (1,0) | (2,0), (1,1) | 1 |
| (0,1) | (0,2) | 0 |
| (1,2) | None | 0 |
| (2,1) | None | 0 |

```text
fresh = 0
minutes = 2
```

```text
Output: 2
```

---

### Dry Run 3 – Unreachable Orange

```python
grid = [
    [2,1,1],
    [0,1,1],
    [1,0,1]
]
```

| Minute | Newly Rotten | Fresh Remaining |
|---|---|---:|
| 0 | (0,0) initially | 6 |
| 1 | (0,1) | 5 |
| 2 | (1,1), (0,2) | 3 |
| 3 | (1,2) | 2 |
| 4 | (2,2) | 1 |

The orange at `(2,0)` remains unreachable.

Eventually, the queue becomes empty while one fresh orange remains.

```text
Output: -1
```

---

### Why Do We Need `size = len(queue)`?

Consider the following input.

```python
grid = [[2,1,1,1]]
```

| Minute | Grid |
|---|---|
| 0 | 🟤 🍊 🍊 🍊 |
| 1 | 🟤 🟤 🍊 🍊 |
| 2 | 🟤 🟤 🟤 🍊 |
| 3 | 🟤 🟤 🟤 🟤 |

```text
Output: 3
```

Newly rotten oranges must wait until the next minute before spreading further.

Capturing the queue size ensures that only oranges belonging to the current minute are processed.

### Why Do We Need `fresh > 0`?

Consider:

```python
grid = [[2,1]]
```

After minute 1:

```text
Grid = [[2,2]]
Queue = [(0,1)]
Fresh = 0
Minutes = 1
```

The required answer is already available.

Processing another BFS level would incorrectly increment minutes again with unconditional level counting.

### Why Mark Rotten Immediately?

Consider:

```python
grid = [[2,1,2]]
```

Both rotten oranges share the same fresh neighbor.

If we delay marking:

- The same fresh orange could enter the queue twice.
- The fresh counter could be decremented twice.
- The queue would contain duplicate work.

### Why Start BFS Outside the Initial Matrix Traversal?

All initially rotten oranges must be collected before the first minute begins.

Starting BFS during the initial matrix traversal could process one source before discovering the remaining sources.

### Alternative Approach – Store Time in the Queue

We can avoid explicitly separating BFS levels by storing the elapsed time alongside each cell.

```python
from collections import deque

class Solution:
    def orangesRotting(self, grid: list[list[int]]) -> int:
        rows, cols = len(grid), len(grid[0])
        fresh = 0
        minutes = 0
        queue = deque()

        directions = [(-1,0), (1,0), (0,-1), (0,1)]

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 2:
                    queue.append((r, c, 0))
                elif grid[r][c] == 1:
                    fresh += 1

        while queue:
            row, col, time = queue.popleft()
            minutes = time

            for dr, dc in directions:
                nr, nc = row + dr, col + dc

                if (
                    0 <= nr < rows
                    and 0 <= nc < cols
                    and grid[nr][nc] == 1
                ):
                    grid[nr][nc] = 2
                    fresh -= 1
                    queue.append((nr, nc, time + 1))

        return minutes if fresh == 0 else -1
```

### Complexity Comparison

| Approach | Time | Auxiliary Space |
|---|---|---|
| Matrix Simulation | O((M × N)²) | O(M × N) |
| Multi-Source BFS + Levels | O(M × N) | O(M × N) |
| Multi-Source BFS + Time | O(M × N) | O(M × N) |

### Edge Cases

| Input | Output |
|---|---:|
| `[[0,2]]` | 0 |
| `[[0,0],[0,0]]` | 0 |
| `[[1,1],[1,1]]` | -1 |
| `[[1]]` | -1 |
| `[[2]]` | 0 |
| `[[2,1,1,1]]` | 3 |
| `[[2,1,2]]` | 1 |
| `[[2,0,1]]` | -1 |
| `[[2,1,1],[1,1,1],[1,1,2]]` | 2 |

### Key Takeaways

- Minimum time with equal movement cost suggests BFS.
- Multiple starting points suggest Multi-Source BFS.
- Collect all starting points before beginning traversal.
- One BFS level represents one minute.
- Mark newly infected oranges immediately.
- Decrement the fresh count exactly once per infected orange.
- Stop when no fresh oranges remain.
- Remaining fresh oranges indicate unreachable cells.

### Memory Trick

```text
Initial Matrix Traversal → Collect sources and count fresh oranges.

While Loop → Controls minutes.

First For Loop → Processes current minute's rotten oranges.

Second For Loop → Explores four neighbors.

Fresh Remaining → Return -1.
```

---

# 6.3 LC 133 – Clone Graph

**Problem:** [LeetCode 133](https://leetcode.com/problems/clone-graph/)

**Difficulty:** Medium

**Pattern:** Graph + DFS/BFS + HashMap + Deep Copy

### Problem Statement

Given a reference to a node in a connected, undirected graph, return a deep copy of the entire graph.

Each node contains:

- A value.
- A list of neighboring node objects.

### Node Definition

```python
class Node:
    def __init__(self, val=0, neighbors=None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
```

### Example

```python
adjList = [[2,4], [1,3], [2,4], [1,3]]
```

```text
Original Graph:

        1 ------- 2
        |         |
        |         |
        4 ------- 3
```

```text
Cloned Graph:

       C1 ------- C2
        |         |
        |         |
       C4 ------- C3
```

### What Is a Deep Copy?

A deep copy creates completely independent objects while preserving original values and relationships.

| Property | Original and Clone |
|---|---|
| Node values | Same |
| Connections | Same |
| Memory references | Different |
| Neighbor lists | Separate objects |
| Modifying clone affects original | No |

### Important Observation

LeetCode provides a reference to the starting node.

We do not need to construct an adjacency list manually.

```python
node.val
node.neighbors
```

---

### Approach 1 – Two-Pass Traversal

#### Intuition

Separate node creation and connection establishment into two passes.

During the first traversal, create all cloned nodes.

During the second pass, connect cloned nodes using their original relationships.

#### Algorithm

1. Initialize a dictionary mapping original nodes to cloned nodes.
2. Traverse the graph using BFS.
3. Create a new clone for every newly discovered original node.
4. Iterate through all original nodes again.
5. Connect their corresponding cloned neighbors.
6. Return the clone of the original starting node.

#### Code

```python
from collections import deque

class Solution:
    def cloneGraph(self, node: 'Node | None') -> 'Node | None':
        if not node:
            return None

        oldToNew = {node: Node(node.val)}
        queue = deque([node])

        # First pass: create all cloned nodes
        while queue:
            curr = queue.popleft()

            for neighbor in curr.neighbors:
                if neighbor not in oldToNew:
                    oldToNew[neighbor] = Node(neighbor.val)
                    queue.append(neighbor)

        # Second pass: establish cloned connections
        for original, clone in oldToNew.items():
            for neighbor in original.neighbors:
                clone.neighbors.append(oldToNew[neighbor])

        return oldToNew[node]
```

### Dry Run

After the first pass:

```text
oldToNew = {
    Original 1 → Clone 1,
    Original 2 → Clone 2,
    Original 3 → Clone 3,
    Original 4 → Clone 4
}
```

After the second pass:

| Original Node | Original Neighbors | Cloned Neighbors |
|---|---|---|
| 1 | [2,4] | [C2,C4] |
| 2 | [1,3] | [C1,C3] |
| 3 | [2,4] | [C2,C4] |
| 4 | [1,3] | [C1,C3] |

### Complexity

- **Time Complexity:** O(V + E)
- **Auxiliary Space:** O(V)
- **Output Space:** O(V + E)

**Bottleneck:** Separate passes are required to create nodes and establish connections.

---

### Approach 2 – Single-Pass Recursive DFS + HashMap

#### Intuition

Whenever a new original node is encountered, create its clone immediately and store it in a dictionary.

When a previously visited original node is encountered, retrieve its existing clone.

The dictionary serves two purposes:

- Prevent infinite recursion.
- Retrieve previously created cloned objects.

### Dictionary Structure

```text
Original Node → Cloned Node
```

```python
oldToNew = {
    originalNode1: clonedNode1,
    originalNode2: clonedNode2,
    originalNode3: clonedNode3,
    originalNode4: clonedNode4
}
```

### Algorithm

1. Return None if the input graph is empty.
2. Initialize an empty dictionary.
3. Define a recursive helper accepting the current original node.
4. If the node has already been cloned, return its existing clone.
5. Create a new node with the original node's value.
6. Store the clone in the dictionary before exploring neighbors.
7. Recursively clone every neighbor.
8. Append each returned clone to the cloned node's neighbors list.
9. Return the current cloned node.

### Important Conditions

```python
if curr in oldToNew:
    return oldToNew[curr]
```

```python
clone = Node(curr.val)
oldToNew[curr] = clone
```

```python
clone.neighbors.append(dfs(neighbor))
```

### Optimal Recursive Code

```python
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
```

---

### Detailed Dry Run

```text
Input: adjList = [[2,4],[1,3],[2,4],[1,3]]

        1 ------- 2
        |         |
        |         |
        4 ------- 3

Initially:

oldToNew = {}
```

`C1`, `C2`, `C3` and `C4` represent newly created cloned objects.

### Step 1 – dfs(1)

Create the clone of node 1.

```text
oldToNew = {
    1 → C1
}

C1.neighbors = []
```

Explore neighbors `[2,4]`.

Call DFS on node 2.

### Step 2 – dfs(2)

Create the clone of node 2.

```text
oldToNew = {
    1 → C1,
    2 → C2
}
```

Explore neighbors `[1,3]`.

```text
dfs(1) → Already cloned.
Return C1.

C2.neighbors = [C1]
```

Call DFS on node 3.

### Step 3 – dfs(3)

Create the clone of node 3.

```text
oldToNew = {
    1 → C1,
    2 → C2,
    3 → C3
}
```

Explore neighbors `[2,4]`.

```text
dfs(2) → Already cloned.
Return C2.

C3.neighbors = [C2]
```

Call DFS on node 4.

### Step 4 – dfs(4)

Create the clone of node 4.

```text
oldToNew = {
    1 → C1,
    2 → C2,
    3 → C3,
    4 → C4
}
```

Explore neighbors `[1,3]`.

```text
dfs(1) → Return existing C1.
dfs(3) → Return existing C3.

C4.neighbors = [C1,C3]

Return C4.
```

### Step 5 – Resume dfs(3)

```text
Append C4 to C3.neighbors.

C3.neighbors = [C2,C4]

Return C3.
```

### Step 6 – Resume dfs(2)

```text
Append C3 to C2.neighbors.

C2.neighbors = [C1,C3]

Return C2.
```

### Step 7 – Resume dfs(1)

```text
Append C2 to C1.neighbors.

C1.neighbors = [C2]

dfs(4) → Already cloned.
Return C4.

C1.neighbors = [C2,C4]

Return C1.
```

### Complete Recursive Call Flow

```text
dfs(1)
    Create C1
    Store C1 in dictionary

    dfs(2)
        Create C2
        Store C2 in dictionary

        dfs(1)
            Return existing C1

        dfs(3)
            Create C3
            Store C3 in dictionary

            dfs(2)
                Return existing C2

            dfs(4)
                Create C4
                Store C4 in dictionary

                dfs(1)
                    Return existing C1

                dfs(3)
                    Return existing C3

                Return C4

            Return C3

        Return C2

    dfs(4)
        Return existing C4

    Return C1
```

### Final Mapping

| Original Node | Cloned Node | Cloned Neighbors |
|---|---|---|
| 1 | C1 | [C2,C4] |
| 2 | C2 | [C1,C3] |
| 3 | C3 | [C2,C4] |
| 4 | C4 | [C1,C3] |

```text
Output: [[2,4],[1,3],[2,4],[1,3]]
```

---

### Why Store the Clone Before Exploring Neighbors?

Consider the following graph.

```text
1 ----- 2
```

If the clone is stored after recursion:

```text
dfs(1)
    Create C1

    dfs(2)
        Create C2

        dfs(1)
            Create another C1

            dfs(2)
                ...
```

The dictionary has no record of the previously created clones.

Storing the clone before recursion prevents duplicate creation and infinite cycles.

### Why Return the Existing Clone Instead of None?

```text
Original Graph:

1 ----- 2
```

When node 2 explores node 1, node 1 has already been cloned.

Returning None would produce:

```text
C2.neighbors = [None]
```

Returning the existing clone correctly produces:

```text
C2.neighbors = [C1]
```

### Why Use a Dictionary Instead of a Visited Set?

| Data Structure | Responsibility |
|---|---|
| Visited Set | Determine whether a node has already been visited |
| Dictionary | Determine whether a node has been visited and retrieve its clone |

### Why Use Node Objects as Dictionary Keys?

```python
oldToNew[curr] = clone
```

Node objects preserve identity.

This approach also works when different nodes happen to contain identical values, assuming identity-based hashing.

### Why Is `nonlocal` Unnecessary?

```python
oldToNew[curr] = clone
```

The recursive helper modifies the existing dictionary's contents.

It does not reassign the dictionary variable itself.

---

### Approach 3 – Single-Pass BFS + HashMap

**Alternative approach for revision.**

#### Algorithm

1. Create a clone of the starting node.
2. Store its mapping in the dictionary.
3. Initialize the queue with the original starting node.
4. Remove an original node from the queue.
5. Create and enqueue any previously unseen neighbors.
6. Append each neighbor's clone to the current clone's neighbor list.
7. Return the cloned starting node.

#### Code

```python
from collections import deque

class Solution:
    def cloneGraph(self, node: 'Node | None') -> 'Node | None':
        if not node:
            return None

        oldToNew = {node: Node(node.val)}
        queue = deque([node])

        while queue:
            curr = queue.popleft()

            for neighbor in curr.neighbors:
                if neighbor not in oldToNew:
                    oldToNew[neighbor] = Node(neighbor.val)
                    queue.append(neighbor)

                # Connect to the existing or newly created clone
                oldToNew[curr].neighbors.append(
                    oldToNew[neighbor]
                )

        return oldToNew[node]
```

### BFS Dry Run

| Popped Node | Newly Created Clones | Queue | Updated Neighbors |
|---|---|---|---|
| 1 | C2, C4 | [2,4] | C1 → [C2,C4] |
| 2 | C3 | [4,3] | C2 → [C1,C3] |
| 4 | None | [3] | C4 → [C1,C3] |
| 3 | None | [] | C3 → [C2,C4] |

### Complexity Comparison

| Approach | Time | Auxiliary Space | Output Space |
|---|---|---|---|
| Two-Pass Traversal | O(V + E) | O(V) | O(V + E) |
| Recursive DFS | O(V + E) | O(V) | O(V + E) |
| Iterative BFS | O(V + E) | O(V) | O(V + E) |

### Edge Cases

| Input / Scenario | Expected Result |
|---|---|
| Empty graph | None |
| `[[]]` | New isolated node |
| `[[2],[1]]` | Two independent connected clones |
| Graph containing cycles | Reuse existing cloned objects |
| Multiple nodes sharing a neighbor | Preserve shared cloned neighbor |
| Original graph modified after cloning | Clone remains independent |

### Key Takeaways

- A deep copy requires independent node objects.
- Use a dictionary mapping original nodes to cloned nodes.
- Store each clone before exploring its neighbors.
- Return an existing clone when revisiting a node.
- Append cloned neighbors instead of original neighbors.
- The dictionary also acts as a visited set.
- Return the cloned starting node.

### Memory Trick

```text
CHECK → CREATE → STORE → CONNECT → RETURN

Already cloned?
    → Return existing clone.

New node?
    → Create clone.
    → Store in dictionary.
    → Recursively clone neighbors.
    → Return clone.
```

---

# 6.4 LC 1791 – Find Center of Star Graph

**Problem:** [LeetCode 1791](https://leetcode.com/problems/find-center-of-star-graph/)

**Difficulty:** Easy

**Pattern:** Graph Properties + Degree + Observation

### Problem Statement

Given the edges of an undirected star graph containing `N` vertices and `N - 1` edges, return the center vertex.

A star graph contains exactly one center vertex connected to every other vertex.

### Example 1

```python
edges = [[1,2], [2,3], [4,2]]
```

```text
             1
             |
       3 --- 2 --- 4
```

```text
Output: 2
```

### Example 2

```python
edges = [[1,2], [5,1], [1,3], [1,4]]
```

```text
             2
             |
       3 --- 1 --- 4
             |
             5
```

```text
Output: 1
```

### Important Star Graph Properties

For a star graph containing N vertices:

```text
Total Edges = N - 1

Center Degree = N - 1

Every Other Vertex Degree = 1
```

The center vertex appears in every edge.

---

### Approach 1 – Adjacency List + DFS

#### Intuition

Construct an adjacency list and traverse the graph.

The vertex whose degree equals the total number of edges is the center.

#### Algorithm

1. Build an undirected adjacency list.
2. Start DFS from any vertex.
3. Check whether the current vertex's degree equals the number of edges.
4. Return the current vertex when the condition is satisfied.
5. Otherwise, explore its unvisited neighbors.

#### Code

```python
from collections import defaultdict

class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        graph = defaultdict(list)
        visited = set()

        for u, v in edges:
            graph[u].append(v)
            graph[v].append(u)

        def dfs(node):
            visited.add(node)

            if len(graph[node]) == len(edges):
                return node

            for neighbor in graph[node]:
                if neighbor not in visited:
                    result = dfs(neighbor)

                    if result is not None:
                        return result

            return None

        return dfs(edges[0][0])
```

### Dry Run

```text
Input: [[1,2],[2,3],[4,2]]
```

### Adjacency List

```python
graph = {
    1: [2],
    2: [1,3,4],
    3: [2],
    4: [2]
}
```

| Node | Neighbors | Degree |
|---|---|---:|
| 1 | [2] | 1 |
| 2 | [1,3,4] | 3 |
| 3 | [2] | 1 |
| 4 | [2] | 1 |

### Recursive Call Flow

```text
dfs(1)
    Degree = 1
    1 != 3

    dfs(2)
        Degree = 3
        3 == 3

        Return 2

    Return 2
```

```text
Output: 2
```

### Complexity

- **Time Complexity:** O(N)
- **Auxiliary Space:** O(N)

The adjacency list construction dominates the cost.

---

### Approach 2 – Degree Counting

#### Intuition

We only need the number of connections belonging to each vertex.

Storing complete adjacency lists is unnecessary.

#### Algorithm

1. Initialize an empty dictionary to maintain vertex degrees.
2. Traverse every edge.
3. Increment the degree of both endpoints.
4. Find the vertex whose degree equals the total edge count.
5. Return that vertex.

#### Code

```python
from collections import defaultdict

class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        degree = defaultdict(int)

        for u, v in edges:
            degree[u] += 1
            degree[v] += 1

        for node, count in degree.items():
            if count == len(edges):
                return node
```

### Dry Run

```text
Input: [[1,2],[2,3],[4,2]]
```

| Edge | Degree Dictionary |
|---|---|
| [1,2] | {1:1, 2:1} |
| [2,3] | {1:1, 2:2, 3:1} |
| [4,2] | {1:1, 2:3, 3:1, 4:1} |

```text
Degree of node 2 = 3
Total edges = 3

Output: 2
```

### Complexity

- **Time Complexity:** O(N)
- **Auxiliary Space:** O(N)

---

### Approach 3 – Optimal First Two Edges Observation

#### Intuition

The center vertex appears in every edge of a valid star graph.

Therefore, any two distinct edges must share exactly one vertex.

That common vertex is the center.

### Important Formula

```text
First Edge  = [a,b]
Second Edge = [c,d]

If a exists in the second edge:
    Center = a

Otherwise:
    Center = b
```

### Optimal Code

```python
class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        return edges[0][0] if edges[0][0] in edges[1] else edges[0][1]
```

### Dry Run 1

```text
Input: [[1,2],[2,3],[4,2]]

First Edge  = [1,2]
Second Edge = [2,3]

Is 1 present in [2,3]?

No.

Return 2.
```

```text
Output: 2
```

### Dry Run 2

```text
Input: [[1,2],[5,1],[1,3],[1,4]]

First Edge  = [1,2]
Second Edge = [5,1]

Is 1 present in [5,1]?

Yes.

Return 1.
```

```text
Output: 1
```

### Why Is This O(1)?

Only the first two edges are accessed.

Each edge contains exactly two elements.

The amount of work remains constant regardless of the total number of vertices.

### Complexity Comparison

| Approach | Time | Auxiliary Space |
|---|---|---|
| Adjacency List + DFS | O(N) | O(N) |
| Degree Counting | O(N) | O(N) |
| First Two Edges | O(1) | O(1) |

### Edge Cases

| Input | Output |
|---|---:|
| `[[1,2],[1,3]]` | 1 |
| `[[1,2],[3,2]]` | 2 |
| `[[3,1],[2,3]]` | 3 |
| `[[1,2],[2,3],[4,2]]` | 2 |
| `[[1,2],[5,1],[1,3],[1,4]]` | 1 |

### Key Takeaways

- Understand the structural properties of the graph before selecting a traversal.
- The center of a star graph connects to every other vertex.
- Its degree equals `N - 1`.
- The center appears in every edge.
- The first two distinct edges are sufficient to determine the center.
- This optimization relies on the input being guaranteed to represent a valid star graph.

### Memory Trick

```text
Star Graph → One common vertex.

First Two Edges → Common endpoint.

Common endpoint → Center.
```

---

## 7. Important Python Tricks

### 7.1 Initialize an Adjacency List

```python
graph = [[] for _ in range(n)]
```

Avoid:

```python
graph = [[]] * n
```

The second expression creates multiple references to the same inner list.

### 7.2 Initialize a Visited Set

```python
visited = set()

visited.add(node)
```

### 7.3 Initialize a Boolean Visited Array

```python
visited = [False] * n
```

### 7.4 Initialize a Two-Dimensional Visited Matrix

```python
visited = [[False] * cols for _ in range(rows)]
```

### 7.5 Store Coordinates in a Set

```python
visited.add((r, c))
```

```python
if (r, c) not in visited:
    pass
```

Tuples containing integers are hashable and can be used as set elements.

### 7.6 Initialize a Queue

```python
from collections import deque

queue = deque()
```

With an initial vertex:

```python
queue = deque([start])
```

With coordinates:

```python
queue = deque([(r, c)])
```

With coordinates and distance:

```python
queue = deque([(r, c, 0)])
```

### 7.7 Queue Operations

```python
queue.append((r, c))

row, col = queue.popleft()
```

| Operation | Time Complexity |
|---|---|
| `deque.append()` | O(1) |
| `deque.popleft()` | O(1) |
| `list.pop(0)` | O(n) |
| `list.pop()` | O(1) amortized |

### 7.8 Tuple Unpacking

```python
for u, v in edges:
    pass
```

```python
for dr, dc in directions:
    pass
```

```python
row, col, time = queue.popleft()
```

### 7.9 Chained Boundary Comparisons

```python
if 0 <= nr < rows and 0 <= nc < cols:
    pass
```

### 7.10 Capture BFS Level Size

```python
size = len(queue)

for _ in range(size):
    node = queue.popleft()
```

Equivalent to:

```python
for _ in range(len(queue)):
    node = queue.popleft()
```

Python evaluates the range boundary once before the loop begins.

### 7.11 Mapping Original Nodes to Clones

```python
oldToNew = {}

oldToNew[node] = Node(node.val)
```

### 7.12 Retrieve Existing Clone

```python
if node in oldToNew:
    return oldToNew[node]
```

### 7.13 Conditional Return

```python
return minutes if fresh == 0 else -1
```

### 7.14 Count Grid Values

```python
fresh = sum(row.count(1) for row in grid)
```

### 7.15 Use defaultdict for Degree Counting

```python
from collections import defaultdict

degree = defaultdict(int)

for u, v in edges:
    degree[u] += 1
    degree[v] += 1
```

---

## 8. Common Mistakes

### Mistake 1 – Forgetting the Reverse Edge

```python
# Incorrect for an undirected graph
graph[u].append(v)
```

```python
# Correct
graph[u].append(v)
graph[v].append(u)
```

---

### Mistake 2 – Forgetting Visited Tracking

```python
# Incorrect
def dfs(node):
    for neighbor in graph[node]:
        dfs(neighbor)
```

```python
# Correct
def dfs(node):
    visited.add(node)

    for neighbor in graph[node]:
        if neighbor not in visited:
            dfs(neighbor)
```

---

### Mistake 3 – Marking Visited After Recursion

```python
# Incorrect
dfs(r + 1, c)
dfs(r - 1, c)

grid[r][c] = "0"
```

```python
# Correct
grid[r][c] = "0"

dfs(r + 1, c)
dfs(r - 1, c)
```

Marking after recursion can cause repeated visits and infinite recursive calls.

---

### Mistake 4 – Accessing a Cell Before Boundary Validation

```python
# Incorrect
if grid[nr][nc] == 1 and 0 <= nr < rows:
    pass
```

```python
# Correct
if (
    0 <= nr < rows
    and 0 <= nc < cols
    and grid[nr][nc] == 1
):
    pass
```

Python supports negative indexing, which can silently access unintended cells.

---

### Mistake 5 – Comparing Strings With Integers

```python
# Incorrect for LC 200
if grid[r][c] == 1:
    pass
```

```python
# Correct for LC 200
if grid[r][c] == "1":
    pass
```

| Problem | Cell Type |
|---|---|
| LC 200 | String |
| LC 994 | Integer |

---

### Mistake 6 – Incrementing Island Count Inside DFS

```python
# Incorrect
def dfs(r, c):
    nonlocal count
    count += 1
```

This counts visited cells rather than separate islands.

```python
# Correct
for r in range(rows):
    for c in range(cols):
        if grid[r][c] == "1":
            count += 1
            dfs(r, c)
```

---

### Mistake 7 – Starting BFS During Initial Matrix Traversal

```python
# Incorrect for Multi-Source BFS
for r in range(rows):
    for c in range(cols):
        if grid[r][c] == 2:
            bfs(r, c)
```

```python
# Correct
for r in range(rows):
    for c in range(cols):
        if grid[r][c] == 2:
            queue.append((r, c))

# Begin BFS after collecting every source.
```

---

### Mistake 8 – Incrementing Minutes for Every Orange

```python
# Incorrect
for _ in range(size):
    row, col = queue.popleft()
    minutes += 1
```

```python
# Correct
for _ in range(size):
    row, col = queue.popleft()

    # Process neighbors

minutes += 1
```

One complete BFS level represents one minute.

---

### Mistake 9 – Delaying Infection Marking

```python
# Incorrect
queue.append((nr, nc))
```

Leaving a fresh orange unchanged allows another neighbor to enqueue it again.

```python
# Correct
grid[nr][nc] = 2
fresh -= 1
queue.append((nr, nc))
```

---

### Mistake 10 – Counting an Extra Minute

```python
# Can overcount with unconditional level increments
while queue:
    pass
```

```python
# Correct for LC 994 level-based implementation
while queue and fresh > 0:
    pass
```

---

### Mistake 11 – Returning None for an Already Cloned Node

```python
# Incorrect
if curr in oldToNew:
    return None
```

```python
# Correct
if curr in oldToNew:
    return oldToNew[curr]
```

Existing connections must be preserved.

---

### Mistake 12 – Storing the Clone After Exploring Neighbors

```python
# Incorrect
clone = Node(curr.val)

for neighbor in curr.neighbors:
    clone.neighbors.append(dfs(neighbor))

oldToNew[curr] = clone
```

```python
# Correct
clone = Node(curr.val)
oldToNew[curr] = clone

for neighbor in curr.neighbors:
    clone.neighbors.append(dfs(neighbor))
```

---

### Mistake 13 – Appending Original Neighbor Objects

```python
# Incorrect
clone.neighbors.append(neighbor)
```

```python
# Correct
clone.neighbors.append(dfs(neighbor))
```

The cloned graph must contain only cloned node objects.

---

### Mistake 14 – Traversing Only One Component

```python
# Insufficient for a disconnected graph
dfs(0)
```

```python
# Correct for visiting every component
for node in range(n):
    if node not in visited:
        dfs(node)
```

---

### Mistake 15 – Assuming Every Graph Problem Requires Traversal

Some problems can be solved using mathematical or structural properties.

Example:

```python
# LC 1791
return edges[0][0] if edges[0][0] in edges[1] else edges[0][1]
```

Always examine the graph's guarantees before constructing an adjacency list.

---

## 9. Important Edge Cases

| Edge Case | What to Verify |
|---|---|
| Empty graph | Correct empty result |
| Single vertex | Handle without neighbors |
| No edges | Every vertex may be isolated |
| Disconnected graph | Traverse all components |
| Graph containing cycles | Maintain visited information |
| Two vertices sharing a neighbor | Avoid duplicate processing |
| Directed graph | Respect edge direction |
| Self-loops | Prevent revisiting the same vertex |
| Duplicate edges | Avoid duplicate discovery |
| One-indexed vertices | Correct adjacency list size |
| Single-row matrix | Boundary validation |
| Single-column matrix | Boundary validation |
| All water | Island count is zero |
| All land | One connected island |
| Diagonal land cells | Check movement restrictions |
| No fresh oranges | Return zero minutes |
| No rotten oranges with fresh cells | Return -1 |
| Multiple starting points | Initialize all sources before BFS |
| Unreachable destination | Return required failure value |
| Graph cloning with cycles | Reuse existing clones |
| Deep graph | Consider iterative DFS or BFS |
| Star graph | Check common edge endpoint |

---

## 10. Time and Space Complexity

### Graph Representation Comparison

| Operation | Edge List | Adjacency List | Adjacency Matrix |
|---|---|---|---|
| Storage | O(E) | O(V + E) | O(V²) |
| Add edge | O(1) amortized | O(1) amortized | O(1) |
| Check direct edge | O(E) | O(degree) | O(1) |
| Find all neighbors | O(E) | O(degree) | O(V) |
| Full BFS/DFS | O(VE + V) with repeated scanning | O(V + E) | O(V²) |

### Traversal Complexity

| Algorithm | Time | Auxiliary Space |
|---|---|---|
| Recursive DFS | O(V + E) | O(V) |
| Iterative DFS with marking on push | O(V + E) | O(V) |
| BFS | O(V + E) | O(V) |
| Multi-Source BFS | O(V + E) | O(V) |
| Connected Components | O(V + E) | O(V) |
| Matrix DFS | O(M × N) | O(M × N) |
| Matrix BFS | O(M × N) | O(M × N) |
| Build Adjacency List | O(V + E) | O(V + E) |
| Build Adjacency Matrix | O(V² + E) | O(V²) |

### Problems Complexity Summary

| LC | Approach | Time | Auxiliary Space |
|---|---|---|---|
| 200 | DFS + Visited Matrix | O(M × N) | O(M × N) |
| 200 | In-place DFS | O(M × N) | O(M × N) |
| 200 | In-place BFS | O(M × N) | O(M × N) |
| 994 | Matrix Simulation | O((M × N)²) | O(M × N) |
| 994 | Multi-Source BFS | O(M × N) | O(M × N) |
| 133 | Two-Pass Traversal | O(V + E) | O(V) |
| 133 | Recursive DFS + HashMap | O(V + E) | O(V) |
| 133 | Iterative BFS + HashMap | O(V + E) | O(V) |
| 1791 | Adjacency List + DFS | O(N) | O(N) |
| 1791 | Degree Counting | O(N) | O(N) |
| 1791 | First Two Edges | O(1) | O(1) |

Output space is excluded from auxiliary space.

### Why Do DFS and BFS Take O(V + E)?

Consider an adjacency list representation.

```python
for node in range(n):
    for neighbor in graph[node]:
        pass
```

Every vertex is processed once.

The total number of neighbor entries equals the sum of all vertex degrees.

For an undirected graph:

```text
Vertex Processing = V

Neighbor Processing = 2E

Total = V + 2E

Time Complexity = O(V + E)
```

For a directed graph:

```text
Vertex Processing = V

Neighbor Processing = E

Total = V + E

Time Complexity = O(V + E)
```

### Why Does Matrix Traversal Take O(M × N)?

Every matrix cell represents a potential vertex.

Every cell has at most four neighbors for four-directional movement.

```text
Total Vertices = M × N

Maximum Neighbor Checks = 4 × M × N

Total = M × N + 4 × M × N

Time Complexity = O(M × N)
```

### Why Does In-Place DFS Still Require O(M × N) Space?

Modifying the original matrix eliminates the visited matrix.

However, the recursive call stack can still contain a path spanning nearly every cell in a connected region.

```text
Visited Matrix = O(1) additional space

Recursion Stack = O(M × N)

Total Auxiliary Space = O(M × N)
```

### Why Does BFS Require O(V) Space?

The queue can contain many discovered vertices awaiting processing.

A visited set can also contain every vertex.

```text
Queue = O(V)
Visited = O(V)

Total Auxiliary Space = O(V)
```

---

## 11. Important Formulas and Cheat Sheet

### Graph Properties

```text
Graph                    = (V, E)
Tree Edges               = V - 1
Maximum Undirected Edges = V(V - 1) / 2
Maximum Directed Edges   = V(V - 1)
Sum of Degrees           = 2E
Sum of Indegrees         = E
Sum of Outdegrees        = E
```

### Adjacency List

```python
graph = [[] for _ in range(n)]

for u, v in edges:
    graph[u].append(v)
    graph[v].append(u)
```

### Recursive DFS

```python
visited = set()

def dfs(node):
    visited.add(node)

    for nei in graph[node]:
        if nei not in visited:
            dfs(nei)
```

### BFS

```python
from collections import deque

queue = deque([start])
visited = {start}

while queue:
    node = queue.popleft()

    for nei in graph[node]:
        if nei not in visited:
            visited.add(nei)
            queue.append(nei)
```

### Connected Components

```python
count = 0

for node in range(n):
    if node not in visited:
        count += 1
        dfs(node)
```

### Four Directions

```python
directions = [(-1,0), (1,0), (0,-1), (0,1)]
```

### Neighbor Coordinates

```python
nr = row + dr
nc = col + dc
```

### Boundary Validation

```python
0 <= nr < rows and 0 <= nc < cols
```

### Matrix Visited Tracking

```python
visited.add((r, c))
```

Or:

```python
grid[r][c] = "0"
```

### BFS Level Processing

```python
size = len(queue)

for _ in range(size):
    node = queue.popleft()
```

### BFS Distance Tracking

```python
queue.append((neighbor, distance + 1))
```

### Multi-Source BFS

```python
for source in sources:
    queue.append(source)
    visited.add(source)
```

### Clone Graph

```python
if curr in oldToNew:
    return oldToNew[curr]

clone = Node(curr.val)
oldToNew[curr] = clone
```

### Star Graph Center

```python
return edges[0][0] if edges[0][0] in edges[1] else edges[0][1]
```

### Quick Reference

| Requirement | Formula / Technique |
|---|---|
| Current vertex neighbors | `graph[node]` |
| Vertex degree | `len(graph[node])` |
| Mark visited | `visited.add(node)` |
| Check visited | `node in visited` |
| Undirected edge | Add both directions |
| Directed edge | Add specified direction |
| Queue insertion | `queue.append(node)` |
| Queue removal | `queue.popleft()` |
| Stack removal | `stack.pop()` |
| Graph traversal time | O(V + E) |
| Matrix traversal time | O(M × N) |
| BFS level separation | `size = len(queue)` |
| Neighbor distance | `distance + 1` |
| New connected component | Unvisited vertex in outer loop |
| Unreachable fresh oranges | `fresh > 0` after BFS |
| Existing clone | `oldToNew[curr]` |
| Star center degree | `N - 1` |

---

## 12. Interview Follow-Up Questions

### Q1. What is the difference between BFS and DFS?

DFS explores a branch as deeply as possible before returning.

BFS explores vertices in increasing order of their unweighted distance from the starting vertex.

| Property | DFS | BFS |
|---|---|---|
| Data Structure | Stack | Queue |
| Principle | LIFO | FIFO |
| Direction | Depth-wise | Level-wise |
| Time Complexity | O(V + E) | O(V + E) |
| Auxiliary Space | O(V) | O(V) |
| Shortest Unweighted Path | No direct guarantee | Guaranteed |
| Typical Applications | Components, paths, cycles | Distances, levels, spreading |

### Q2. Why do graphs require visited tracking?

Graphs can contain cycles and multiple paths leading to the same vertex.

Visited tracking prevents repeated processing, duplicate work and infinite recursion.

### Q3. Why do we usually avoid a visited set in binary trees?

When traversing only left and right child pointers in a valid binary tree, every node has a unique path from the root.

If parent pointers or undirected edges are introduced, additional tracking may become necessary.

### Q4. Why does BFS find the shortest path in an unweighted graph?

BFS processes vertices in increasing order of distance.

All vertices at distance `d` are processed before expanding vertices at distance `d + 1`.

Therefore, the first discovery of a vertex provides its minimum number of edges from the source.

### Q5. Can DFS find the shortest path?

DFS can explore multiple possible paths and track the minimum distance.

However, its first discovered path does not guarantee the shortest distance.

Standard BFS is preferred for equal-cost shortest-path problems.

### Q6. When should we use Multi-Source BFS?

Use Multi-Source BFS when multiple sources begin simultaneously and we need the earliest arrival time or minimum distance from any source.

Examples:

- Rotting Oranges.
- Fire spreading.
- Nearest hospital.
- Distance from nearest zero.

### Q7. Why do we mark nodes as visited while adding them to the BFS queue?

Multiple vertices may share the same neighbor.

Marking a vertex immediately prevents duplicate insertion and ensures each vertex is discovered once.

### Q8. How do we traverse a disconnected graph?

Use an outer loop over every vertex.

Whenever an unvisited vertex is discovered, initiate another BFS or DFS.

For undirected graphs, the number of such traversals equals the number of connected components.

### Q9. Can we solve Number of Islands without modifying the original matrix?

Yes.

Use a separate visited set or Boolean matrix.

This preserves the original input while maintaining the same asymptotic time complexity.

### Q10. Why does Number of Islands increment the count outside DFS?

The outer loop discovers a new connected component.

DFS processes all cells belonging to that component.

Incrementing the count inside every recursive call would count individual land cells.

### Q11. Why is `size = len(queue)` required in Rotting Oranges?

Each BFS level represents one minute.

Capturing the queue size prevents newly rotten oranges from spreading again during the same minute.

### Q12. Can Rotting Oranges be solved without maintaining a fresh counter?

Yes.

After BFS finishes, traverse the matrix again to check whether any fresh oranges remain.

A fresh counter avoids this additional traversal and allows early termination.

### Q13. Why is a dictionary required for Clone Graph?

A visited set only indicates whether a node has been encountered.

A dictionary additionally retrieves its corresponding cloned object, allowing the cloned graph to preserve cycles and shared relationships.

### Q14. Why do we return an existing clone when revisiting a vertex?

Returning the existing cloned object preserves the relationship between nodes.

Returning None would break the cloned graph's connections.

### Q15. How can we detect a cycle in an undirected graph?

Maintain the parent vertex during DFS.

If a visited neighbor is encountered and that neighbor is different from the current vertex's parent, a cycle exists.

The following template assumes a simple undirected graph.

```python
def hasCycle(graph):
    visited = set()

    def dfs(node, parent):
        visited.add(node)

        for neighbor in graph[node]:
            if neighbor not in visited:
                if dfs(neighbor, node):
                    return True

            elif neighbor != parent:
                return True

        return False

    for node in range(len(graph)):
        if node not in visited:
            if dfs(node, -1):
                return True

    return False
```

### Q16. How can we detect a cycle in a directed graph?

Maintain three states.

| State | Meaning |
|---|---|
| 0 | Unvisited |
| 1 | Currently being explored |
| 2 | Completely processed |

Encountering a vertex currently being explored indicates a directed cycle.

This concept is covered in Pattern 14 – Topological Sort.

### Q17. When should we use an adjacency matrix instead of an adjacency list?

An adjacency matrix is useful when:

- The graph is dense.
- Frequent direct edge checks are required.
- The number of vertices is relatively small.

An adjacency list is generally preferable for sparse graphs and traversal-based problems.

### Q18. How do we avoid recursion depth issues?

Use an explicit stack for iterative DFS or a queue for BFS.

This is particularly helpful for:

- Large connected components.
- Long chains of vertices.
- Large matrix regions.
- Deep graph structures.

### Q19. Can every graph problem be solved using BFS or DFS?

Many graph problems require additional algorithms or structural observations.

| Requirement | Algorithm |
|---|---|
| Connected components | BFS / DFS |
| Minimum unweighted distance | BFS |
| Dependency ordering | Topological Sort |
| Dynamic connectivity | Union Find |
| Minimum weighted distance | Dijkstra / Bellman-Ford |
| Minimum total connection cost | MST |
| Star graph center | Common endpoint observation |

### Q20. What is the difference between visited tracking and backtracking?

Visited tracking permanently marks vertices during a standard reachability or connected-component traversal.

Backtracking may remove a visited mark when returning from recursion so the same vertex can participate in a different valid path.

```python
visited.add(node)

# Explore possible paths

visited.remove(node)
```

The required behavior depends on whether vertices can be reused across different candidate solutions.

---

## 13. Practice Tracker

### Core Problems

- [x] [200. Number of Islands](https://leetcode.com/problems/number-of-islands/) – DFS + Connected Components
- [x] [994. Rotting Oranges](https://leetcode.com/problems/rotting-oranges/) – Multi-Source BFS
- [x] [133. Clone Graph](https://leetcode.com/problems/clone-graph/) – DFS + HashMap
- [x] [1791. Find Center of Star Graph](https://leetcode.com/problems/find-center-of-star-graph/) – Graph Properties

### Alternative Approaches for Revision

- [ ] LC 200 – DFS using a visited matrix.
- [ ] LC 200 – Iterative BFS.
- [ ] LC 200 – Iterative DFS using a stack.
- [ ] LC 994 – BFS storing elapsed time in the queue.
- [ ] LC 133 – Implement recursive DFS independently.
- [ ] LC 133 – Two-pass graph cloning.
- [ ] LC 133 – Iterative BFS + HashMap.
- [ ] LC 1791 – Degree counting.
- [ ] Implement graph construction from an edge list.
- [ ] Implement undirected cycle detection.
- [ ] Implement BFS shortest path reconstruction.

### Advanced Revision Problems

| LC | Problem | Difficulty | Pattern | Priority |
|---|---|---|---|---|
| 695 | [Max Area of Island](https://leetcode.com/problems/max-area-of-island/) | Medium | DFS + Component Size | High |
| 547 | [Number of Provinces](https://leetcode.com/problems/number-of-provinces/) | Medium | Connected Components | High |
| 130 | [Surrounded Regions](https://leetcode.com/problems/surrounded-regions/) | Medium | Boundary DFS | High |
| 417 | [Pacific Atlantic Water Flow](https://leetcode.com/problems/pacific-atlantic-water-flow/) | Medium | Reverse DFS / BFS | High |
| 542 | [01 Matrix](https://leetcode.com/problems/01-matrix/) | Medium | Multi-Source BFS | High |
| 1091 | [Shortest Path in Binary Matrix](https://leetcode.com/problems/shortest-path-in-binary-matrix/) | Medium | Eight-Directional BFS | High |
| 785 | [Is Graph Bipartite?](https://leetcode.com/problems/is-graph-bipartite/) | Medium | Graph Coloring | High |
| 797 | [All Paths From Source to Target](https://leetcode.com/problems/all-paths-from-source-to-target/) | Medium | DFS + Backtracking | Medium |
| 841 | [Keys and Rooms](https://leetcode.com/problems/keys-and-rooms/) | Medium | Graph Reachability | Medium |
| 752 | [Open the Lock](https://leetcode.com/problems/open-the-lock/) | Medium | State-Space BFS | High |
| 127 | [Word Ladder](https://leetcode.com/problems/word-ladder/) | Hard | BFS + Implicit Graph | High |
| 934 | [Shortest Bridge](https://leetcode.com/problems/shortest-bridge/) | Medium | DFS + Multi-Source BFS | High |
| 1020 | [Number of Enclaves](https://leetcode.com/problems/number-of-enclaves/) | Medium | Boundary Traversal | Medium |
| 1905 | [Count Sub Islands](https://leetcode.com/problems/count-sub-islands/) | Medium | DFS + Component Validation | Medium |
| 286 | [Walls and Gates](https://leetcode.com/problems/walls-and-gates/) | Medium 🔒 | Multi-Source BFS | High |
| 261 | [Graph Valid Tree](https://leetcode.com/problems/graph-valid-tree/) | Medium 🔒 | Connectivity + Cycle Detection | High |
| 323 | [Number of Connected Components in an Undirected Graph](https://leetcode.com/problems/number-of-connected-components-in-an-undirected-graph/) | Medium 🔒 | Connected Components | High |
| 1293 | [Shortest Path in a Grid with Obstacles Elimination](https://leetcode.com/problems/shortest-path-in-a-grid-with-obstacles-elimination/) | Hard | BFS + Additional State | High |

### Recommended Revision Order

| Stage | Problems | Focus |
|---|---|---|
| Graph Fundamentals | 1791, 841 | Structural properties and reachability |
| Connected Components | 200, 547, 323 | Counting groups |
| Component Variations | 695, 1905 | Region size and validation |
| Boundary Traversal | 130, 1020, 417 | Reverse traversal |
| Multi-Source BFS | 994, 542, 286 | Simultaneous spreading |
| Shortest Paths | 1091, 752, 127 | Minimum movements |
| Graph Cloning | 133 | Deep copy and node mapping |
| Graph Coloring | 785 | Bipartite validation |
| Combined Patterns | 934, 1293 | Advanced BFS and DFS |

---

## 14. Quick Revision Before Interviews

### LC 200 – Number of Islands

**How to explain the brute-force approach**

> I would maintain a separate visited matrix to track land cells that have already been explored. Whenever I encounter an unvisited land cell, I increment the island count and initiate DFS to visit all connected land cells.

**How to explain the optimized approach**

> I can avoid maintaining a separate visited matrix by modifying the original grid. Whenever I discover a land cell, I increment the island count and perform DFS in all four directions. During traversal, I convert every visited land cell into water so that it cannot be counted again. Every cell is processed a constant number of times.

**Complexity**

```text
Time  → O(M × N)
Space → O(M × N) worst-case recursion stack
```

---

### LC 994 – Rotting Oranges

**How to explain the brute-force approach**

> I could simulate the process minute by minute by scanning the entire matrix and identifying fresh oranges adjacent to rotten oranges. I would store newly infected positions separately and update them after completing the current minute. Repeatedly scanning the matrix makes this approach expensive.

**How to explain the optimal approach**

> Since all rotten oranges spread simultaneously and each movement takes one minute, I would use Multi-Source BFS. I first collect all rotten oranges in a queue and count the fresh oranges. Each BFS level represents one minute. Whenever I encounter a fresh neighbor, I immediately mark it rotten, decrement the fresh count and enqueue it. If fresh oranges remain after BFS terminates, I return negative one.

**Complexity**

```text
Time  → O(M × N)
Space → O(M × N)
```

---

### LC 133 – Clone Graph

**How to explain the two-pass approach**

> I would first traverse the entire graph and create a clone for every original node. I would store their relationships in a dictionary. During the second pass, I would recreate all neighbor connections using those cloned objects.

**How to explain the optimal approach**

> I would use recursive DFS with a dictionary mapping original nodes to their corresponding clones. Whenever I encounter a new node, I create its clone and store it before exploring neighbors. If a node has already been cloned, I return the existing clone. This prevents infinite recursion and preserves shared connections throughout the graph.

**Complexity**

```text
Time            → O(V + E)
Auxiliary Space → O(V)
Output Space    → O(V + E)
```

---

### LC 1791 – Find Center of Star Graph

**How to explain the degree-counting approach**

> In a star graph, the center vertex is connected to every other vertex. Therefore, its degree is N minus one. I can calculate vertex degrees using a dictionary and return the vertex whose degree equals the total number of edges.

**How to explain the optimal approach**

> Since the input is guaranteed to represent a valid star graph, every edge contains the center vertex. Therefore, I only need to examine the first two edges and identify their common endpoint. This allows me to return the answer in constant time and space.

**Complexity**

```text
Time  → O(1)
Space → O(1)
```

---

### Quick Comparison

| Problem | Main Observation | Important Operation |
|---|---|---|
| LC 200 | Each island is a connected component | Mark land as water |
| LC 994 | All sources spread simultaneously | Process one BFS level per minute |
| LC 133 | Preserve connections between independent clones | Original-to-clone dictionary |
| LC 1791 | Center belongs to every edge | Compare first two edges |

### Visited Tracking Comparison

| Problem | Visited Representation | Already Visited Action |
|---|---|---|
| LC 200 | Change `"1"` to `"0"` | Return immediately |
| LC 994 | Change `1` to `2` | Skip neighbor |
| LC 133 | Dictionary mapping original to clone | Return existing clone |
| LC 1791 | Unnecessary for optimal approach | Not applicable |

### Six Questions Before Solving Any Graph Problem

1. Is the graph directed or undirected?
2. Is the graph weighted or unweighted?
3. Is the input an edge list, adjacency list, matrix or node object?
4. Do I need reachability, connected components, shortest distance or structural information?
5. Do I have one starting vertex or multiple starting vertices?
6. How should I track visited vertices?

### Additional Questions for Advanced Problems

- Is the graph guaranteed to be connected?
- Is the graph guaranteed to be acyclic?
- Are diagonal movements allowed?
- Can the original input be modified?
- Does each BFS level represent distance or time?
- Is additional state required for each vertex?
- Should visited information be permanent or restored during backtracking?
- Can graph properties eliminate the need for traversal?
- Are there repeated connectivity queries?
- Can recursion depth exceed Python's limits?

---

## 15. Final Memory Tricks

### Graph Fundamentals

```text
Vertex    → Individual node.
Edge      → Connection.
Neighbor  → Directly connected node.
Degree    → Number of incident edges.
Indegree  → Incoming edges.
Outdegree → Outgoing edges.
Path      → Sequence of connected nodes.
Cycle     → Closed path.
Component → Connected group.
```

### Graph Construction

```text
Undirected → Add both directions.
Directed   → Add specified direction.
Weighted   → Store neighbor and weight.
Unweighted → Store neighbor.
```

### DFS vs BFS

```text
DFS → Explore deeply.
BFS → Explore level by level.

DFS → Stack / Recursion.
BFS → Queue.

DFS → Connected regions and paths.
BFS → Minimum equal-cost distance and spreading.
```

### Visited Rules

```text
Recursive DFS:
    Mark before exploring neighbors.

BFS:
    Mark when adding to queue.

Clone Graph:
    Store clone before exploring neighbors.

Backtracking:
    Mark before exploring.
    Undo when returning, if required.
```

### Connected Components

```text
Discover unvisited vertex.
Increment count.
Explore entire component.
Continue outer traversal.
```

### Matrix Traversal

```text
Up    → (r-1, c)
Down  → (r+1, c)
Left  → (r, c-1)
Right → (r, c+1)
```

```python
directions = [(-1,0), (1,0), (0,-1), (0,1)]
```

### Multi-Source BFS

```text
Collect all sources first.
Initialize queue with all sources.
Capture current queue size.
Process one complete level.
Mark newly reached cells immediately.
Increment elapsed time.
```

### Graph Cloning

```text
Already cloned → Return existing clone.

New node:
    Create clone.
    Store mapping.
    Explore neighbors.
    Connect cloned neighbors.
    Return clone.
```

### Graph Algorithm Identification

```text
Explore Entire Region       → DFS
Minimum Equal-Cost Steps    → BFS
Multiple Starting Points    → Multi-Source BFS
Count Separate Groups       → Connected Components
All Possible Paths          → DFS + Backtracking
Copy Graph Structure        → DFS/BFS + HashMap
Course Dependencies         → Topological Sort
Dynamic Connectivity        → Union Find
Minimum Non-Negative Cost   → Dijkstra
Minimum Connection Cost     → MST
Two-Group Partitioning      → Bipartite Graph
Common Star Endpoint        → Graph Properties
```

### Complexity Memory Trick

```text
Explicit Graph Traversal → O(V + E)
Matrix Traversal         → O(M × N)

Adjacency List Space     → O(V + E)
Adjacency Matrix Space   → O(V²)

Recursive DFS Stack      → O(V)
BFS Queue                → O(V)
```

### Pattern Connection

```text
LC 102 – Binary Tree Level Order Traversal
    → Process nodes one level at a time.

LC 200 – Number of Islands
    → Apply DFS to connected matrix regions.

LC 994 – Rotting Oranges
    → Combine matrix traversal with Multi-Source BFS.

LC 133 – Clone Graph
    → Combine graph traversal with object mapping.

LC 1791 – Find Center of Star Graph
    → Use structural graph properties to avoid traversal.

LC 207 – Course Schedule
    → Apply directed graph concepts and cycle detection.

LC 684 – Redundant Connection
    → Apply connectivity tracking using Union Find.

LC 743 – Network Delay Time
    → Apply weighted shortest-path algorithms.

LC 1584 – Min Cost to Connect All Points
    → Apply Minimum Spanning Tree algorithms.
```

> **The most important skill in graph problems is identifying what represents a vertex, what represents an edge and what information must be maintained during traversal. Once these three things are clear, most fundamental graph problems become variations of standard BFS and DFS templates.**

