# Pattern 10 – Binary Trees

## 1. Introduction

A Binary Tree is a hierarchical data structure in which each node can have a maximum of two children.

- Left Child
- Right Child

Every subtree is itself a binary tree, which makes recursion particularly useful for solving tree problems.

Most binary tree problems can be solved using two fundamental traversal techniques.

- **Depth First Search (DFS)** – Explore individual branches and subtrees.
- **Breadth First Search (BFS)** – Explore nodes level by level.

### Problems Covered

| LC | Problem | Difficulty | Pattern |
|---|---|---|---|
| 102 | [Binary Tree Level Order Traversal](https://leetcode.com/problems/binary-tree-level-order-traversal/) | Medium | BFS + Queue |
| 199 | [Binary Tree Right Side View](https://leetcode.com/problems/binary-tree-right-side-view/) | Medium | BFS / DFS |
| 236 | [Lowest Common Ancestor of a Binary Tree](https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-tree/) | Medium | Bottom-Up DFS |
| 124 | [Binary Tree Maximum Path Sum](https://leetcode.com/problems/binary-tree-maximum-path-sum/) | Hard | Postorder DFS + Kadane's Concept |

---

## 2. Binary Tree Fundamentals

Consider the following binary tree.

```text
              1
            /   \
           2     3
          / \   / \
         4   5 6   7
            / \
           8   9
```

### Tree Terminology

| Term | Definition | Example |
|---|---|---|
| Root | Topmost node | 1 |
| Node | Individual element in a tree | 1, 2, 3, ... |
| Edge | Connection between two nodes | 1 → 2 |
| Parent | Immediate upper node | 2 is parent of 5 |
| Children | Directly connected lower nodes | 4, 5 |
| Siblings | Nodes having the same parent | 4, 5 |
| Leaf Node | Node without children | 4, 6, 7, 8, 9 |
| Internal Node | Node with at least one child | 1, 2, 3, 5 |
| Ancestors | Nodes above a particular node on its path to the root | Ancestors of 9 = [5, 2, 1] |
| Descendants | All nodes below a particular node | Descendants of 5 = [8, 9] |
| Subtree | A node and all its descendants | [5, 8, 9] |
| Depth | Number of edges from root to current node | Depth of 9 = 3 |
| Height | Longest downward distance to a leaf | Height of 5 = 1 |
| Level | Horizontal layer of a tree | Level 2 = [4, 5, 6, 7] |
| Width | Number of nodes at a particular level | Width of level 2 = 4 |

### Height vs Depth

| Node | Depth | Height |
|---|---:|---:|
| 1 | 0 | 3 |
| 2 | 1 | 2 |
| 3 | 1 | 1 |
| 4 | 2 | 0 |
| 5 | 2 | 1 |
| 6 | 2 | 0 |
| 7 | 2 | 0 |
| 8 | 3 | 0 |
| 9 | 3 | 0 |

### Memory Trick

- Depth → Distance from the root.
- Height → Distance to the deepest leaf below.
- Level → Horizontal position in the hierarchy.
- Width → Number of nodes at a level.

> Some LeetCode problems measure height using nodes instead of edges. Always verify the problem definition.

### Types of Binary Trees

| Type | Identification |
|---|---|
| Binary Tree | Every node has at most two children |
| Full Binary Tree | Every node has either zero or two children |
| Complete Binary Tree | All levels except possibly the last are full, and the last is filled from left to right |
| Perfect Binary Tree | All internal nodes have two children and all leaves are at the same level |
| Balanced Binary Tree | Left and right subtree heights differ by at most one at every node |
| Left-Skewed Tree | Every internal node has only a left child |
| Right-Skewed Tree | Every internal node has only a right child |
| Binary Search Tree | All left subtree values < Root < All right subtree values, assuming distinct values |

### Important Properties

Assume height is measured in edges and the root starts at level 0.

| Property | Formula |
|---|---|
| Total edges | `n - 1` |
| Maximum nodes at level L | `2^L` |
| Maximum nodes for height H | `2^(H+1) - 1` |
| Minimum nodes for height H | `H + 1` |
| Maximum height for n nodes | `n - 1` |
| Minimum height for n nodes | `floor(log₂ n)` |
| Leaf nodes in a perfect tree | `2^H` |
| Leaf nodes in a full tree | `internal nodes + 1` |
| Balanced tree condition | `abs(leftHeight - rightHeight) <= 1` |

---

## 3. How to Identify Binary Tree Patterns

| Keywords / Requirements | Recommended Approach |
|---|---|
| Level-by-level traversal | BFS |
| Process each level separately | BFS |
| Right-side view | BFS / Right-first DFS |
| Left-side view | BFS / Left-first DFS |
| Minimum depth | BFS |
| Zigzag traversal | BFS |
| Maximum width | BFS with positional indices |
| Average of each level | BFS |
| Root-to-leaf paths | Top-Down DFS |
| All possible root-to-leaf paths | DFS + Backtracking |
| Parent information required by children | Top-Down DFS |
| Children's information required by parent | Bottom-Up DFS |
| Maximum depth | DFS / BFS |
| Diameter of a tree | Postorder DFS |
| Balanced binary tree | Postorder DFS |
| Lowest common ancestor | Bottom-Up DFS |
| Maximum path sum | Postorder DFS + Global Maximum |
| Subtree calculations | Postorder DFS |
| Sorted values in BST | Inorder DFS |
| Kth smallest in BST | Inorder DFS |

### Decision-Making Framework

```text
Do I need to process nodes level by level?
    → BFS

Do I need to explore individual paths or subtrees?
    → DFS

Does the child need information from the parent?
    → Top-Down DFS

Does the parent need information from the children?
    → Bottom-Up DFS

Do I need sorted values from a BST?
    → Inorder DFS

Does the final answer differ from the value
returned to the parent?
    → DFS Helper + Shared Answer
```

---

## 4. Tree Traversals and Universal Templates

Consider the following tree for all traversals.

```text
              1
            /   \
           2     3
          / \   / \
         4   5 6   7
```

| Traversal | Order | Output |
|---|---|---|
| Preorder | Root → Left → Right | [1, 2, 4, 5, 3, 6, 7] |
| Inorder | Left → Root → Right | [4, 2, 5, 1, 6, 3, 7] |
| Postorder | Left → Right → Root | [4, 5, 2, 6, 7, 3, 1] |
| Level Order | Level by level | [1, 2, 3, 4, 5, 6, 7] |

### 4.1 Recursive DFS Universal Template

```python
def dfs(node):
    if not node:
        return

    # Preorder processing

    dfs(node.left)

    # Inorder processing

    dfs(node.right)

    # Postorder processing
```

The recursive calls remain the same. The position of the processing logic determines the traversal.

### 4.2 Preorder Traversal

**Order:** Root → Left → Right

```python
def preorder(node):
    if not node:
        return

    print(node.val)

    preorder(node.left)
    preorder(node.right)
```

**Output**

```text
[1, 2, 4, 5, 3, 6, 7]
```

**When to Use**

- Processing parent before children.
- Copying a tree.
- Serializing a tree.
- Root-to-leaf path calculations.
- Passing information from parent to children.

### 4.3 Inorder Traversal

**Order:** Left → Root → Right

```python
def inorder(node):
    if not node:
        return

    inorder(node.left)

    print(node.val)

    inorder(node.right)
```

**Output**

```text
[4, 2, 5, 1, 6, 3, 7]
```

**When to Use**

- Binary Search Tree problems.
- Retrieving sorted values from a BST.
- Finding the kth smallest element.
- Validating a BST.

> Inorder traversal produces sorted values when the tree satisfies the BST ordering property.

### 4.4 Postorder Traversal

**Order:** Left → Right → Root

```python
def postorder(node):
    if not node:
        return

    postorder(node.left)
    postorder(node.right)

    print(node.val)
```

**Output**

```text
[4, 5, 2, 6, 7, 3, 1]
```

**When to Use**

- Maximum depth.
- Diameter of a binary tree.
- Balanced binary tree.
- Maximum path sum.
- Subtree calculations.
- Problems where the parent depends on children's results.

### 4.5 Recursive DFS Dry Run

```text
dfs(1)
    dfs(2)
        dfs(4)
            dfs(None) → return
            dfs(None) → return
        return to 2

        dfs(5)
            dfs(None) → return
            dfs(None) → return
        return to 2

    return to 1

    dfs(3)
        dfs(6)
            dfs(None) → return
            dfs(None) → return
        return to 3

        dfs(7)
            dfs(None) → return
            dfs(None) → return
        return to 3

    return to 1
End
```

### Recursion Stack

| Step | Operation | Active Stack |
|---|---|---|
| 1 | Call dfs(1) | [1] |
| 2 | Call dfs(2) | [1, 2] |
| 3 | Call dfs(4) | [1, 2, 4] |
| 4 | Return from 4 | [1, 2] |
| 5 | Call dfs(5) | [1, 2, 5] |
| 6 | Return from 5 | [1, 2] |
| 7 | Return from 2 | [1] |
| 8 | Call dfs(3) | [1, 3] |
| 9 | Call dfs(6) | [1, 3, 6] |
| 10 | Return from 6 | [1, 3] |
| 11 | Call dfs(7) | [1, 3, 7] |
| 12 | Return from 7 | [1, 3] |
| 13 | Return from 3 | [1] |
| 14 | Return from 1 | [] |

Temporary `None` calls are omitted for readability.

**Key Observation**

Every recursive call remembers where it paused and resumes from the next instruction after its child returns.

| Moment | Traversal |
|---|---|
| Entering the current node | Preorder |
| Returning from the left subtree | Inorder |
| Returning from the right subtree | Postorder |

### 4.6 Iterative DFS Using Stack

```python
def dfs(root):
    if not root:
        return []

    stack = [root]
    ans = []

    while stack:
        node = stack.pop()
        ans.append(node.val)

        # Push right first so left is processed first
        if node.right:
            stack.append(node.right)

        if node.left:
            stack.append(node.left)

    return ans
```

**Output**

```text
[1, 2, 4, 5, 3, 6, 7]
```

**Time Complexity:** O(n)

**Auxiliary Space:** O(h)

### 4.7 BFS Universal Template

```python
from collections import deque

def bfs(root):
    if not root:
        return []

    q = deque([root])
    ans = []

    while q:
        size = len(q)
        level = []

        for _ in range(size):
            node = q.popleft()
            level.append(node.val)

            if node.left:
                q.append(node.left)

            if node.right:
                q.append(node.right)

        ans.append(level)

    return ans
```

**Output**

```text
[[1], [2, 3], [4, 5, 6, 7]]
```

### Why Do We Need `size = len(q)`?

Suppose the current queue is:

```text
q = [2, 3]
size = 2
```

After processing node 2:

```text
q = [3, 4, 5]
```

The queue now contains nodes belonging to two different levels.

- Node 3 belongs to the current level.
- Nodes 4 and 5 belong to the next level.

Capturing the queue size before processing ensures that only the current level's nodes are processed.

### BFS Dry Run

| Level | Size | Removed | Queue After Processing | Current Level |
|---|---:|---:|---|---|
| 0 | 1 | 1 | [2, 3] | [1] |
| 1 | 2 | 2 | [3, 4, 5] | [2] |
| 1 | 2 | 3 | [4, 5, 6, 7] | [2, 3] |
| 2 | 4 | 4 | [5, 6, 7] | [4] |
| 2 | 4 | 5 | [6, 7] | [4, 5] |
| 2 | 4 | 6 | [7] | [4, 5, 6] |
| 2 | 4 | 7 | [] | [4, 5, 6, 7] |

**Memory Trick**

```text
While loop → Controls levels.
For loop   → Controls nodes within each level.
```

### 4.8 DFS vs BFS

| Property | DFS | BFS |
|---|---|---|
| Processing | Depth-wise | Level-wise |
| Data Structure | Stack | Queue |
| Principle | LIFO | FIFO |
| Implementation | Recursion / Explicit Stack | Deque |
| Time Complexity | O(n) | O(n) |
| Auxiliary Space | O(h) | O(w) |
| Best Suited For | Paths and subtrees | Levels and distances |

Where:

- `n` = Number of nodes.
- `h` = Height of the tree measured in nodes.
- `w` = Maximum number of nodes at any level.

---

## 5. Python Implementation and Recursion Concepts

### 5.1 TreeNode Definition

```python
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
```

### Creating a Binary Tree

```python
root = TreeNode(1)

root.left = TreeNode(2)
root.right = TreeNode(3)

root.left.left = TreeNode(4)
root.left.right = TreeNode(5)
```

```text
          1
        /   \
       2     3
      / \
     4   5
```

### Accessing Nodes

```python
root.val              # 1
root.left.val         # 2
root.right.val        # 3
root.left.left.val    # 4
root.left.right.val   # 5
root.right.left       # None
```

| Expression | Returns |
|---|---|
| `root` | Current node object |
| `root.val` | Current node value |
| `root.left` | Left child object |
| `root.right` | Right child object |

### 5.2 Important Node Conditions

```python
# Empty node
if not node:
    return

# Leaf node
if not node.left and not node.right:
    pass

# Both children exist
if node.left and node.right:
    pass

# At least one child exists
if node.left or node.right:
    pass
```

### 5.3 Top-Down DFS

Information flows from parent to children through function arguments.

```python
def dfs(node, currSum):
    if not node:
        return

    currSum += node.val

    if not node.left and not node.right:
        print(currSum)
        return

    dfs(node.left, currSum)
    dfs(node.right, currSum)
```

**Use Cases**

- Root-to-leaf path sum.
- Tracking current depth.
- Constructing paths.
- Passing ancestor information.
- Validating BST boundaries.

### 5.4 Bottom-Up DFS

Information flows from children to parent through return values.

```python
def dfs(node):
    if not node:
        return 0

    left = dfs(node.left)
    right = dfs(node.right)

    return 1 + max(left, right)
```

**Use Cases**

- Maximum depth.
- Diameter.
- Balanced binary tree.
- Maximum path sum.
- Lowest common ancestor.

### Top-Down vs Bottom-Up

| Property | Top-Down | Bottom-Up |
|---|---|---|
| Information Flow | Parent → Children | Children → Parent |
| Information Transfer | Arguments | Return values |
| Common Traversal | Preorder | Postorder |
| Example | Root-to-leaf sum | Maximum depth |

### 5.5 Recursive Return Values

The most important part of solving recursive tree problems is defining what each recursive call should return.

| Problem | Recursive Function Returns |
|---|---|
| Maximum Depth | Height of current subtree |
| Count Nodes | Number of nodes in current subtree |
| Sum of Nodes | Sum of current subtree |
| Balanced Tree | Subtree height or failure indicator |
| Lowest Common Ancestor | Target node or LCA |
| Maximum Path Sum | Maximum extendable contribution |

### 5.6 Understanding `nonlocal`

When a nested function needs to reassign a variable defined inside its enclosing function, use `nonlocal`.

```python
def solve(root):
    maxSum = float('-inf')

    def dfs(node):
        nonlocal maxSum

        if not node:
            return

        maxSum = max(maxSum, node.val)

        dfs(node.left)
        dfs(node.right)

    dfs(root)
    return maxSum
```

Without `nonlocal`, Python treats an assigned variable as local to the nested function by default.

Reading that local variable before assignment causes:

```text
UnboundLocalError
```

| Operation | Requires nonlocal? |
|---|---|
| `print(maxSum)` | No |
| `maxSum = 10` to update an enclosing variable | Yes |
| `maxSum += 1` to update an enclosing variable | Yes |
| `ans.append(value)` | No |
| `ans[0] = value` | No |
| `self.maxSum = value` | No |

---

## 6. Problems Practiced

# 6.1 LC 102 – Binary Tree Level Order Traversal

**Problem:** [LeetCode 102](https://leetcode.com/problems/binary-tree-level-order-traversal/)

**Difficulty:** Medium

**Pattern:** BFS + Queue

### Problem Statement

Given the root of a binary tree, return its node values grouped by level from left to right.

### Example

```text
Input: root = [3,9,20,null,null,15,7]

              3
            /   \
           9     20
                /  \
               15   7

Output: [[3],[9,20],[15,7]]
```

### Approach 1 – Brute Force

1. Calculate the height of the binary tree.
2. Iterate through every level.
3. Recursively traverse the tree for each required level.
4. Collect nodes belonging to that level.
5. Append the collected values to the answer.

```python
class Solution:
    def levelOrder(self, root: TreeNode | None) -> list[list[int]]:

        def height(node):
            if not node:
                return 0

            return 1 + max(height(node.left), height(node.right))

        def collect(node, depth, level):
            if not node:
                return

            if depth == 0:
                level.append(node.val)
                return

            collect(node.left, depth - 1, level)
            collect(node.right, depth - 1, level)

        ans = []

        for depth in range(height(root)):
            level = []
            collect(root, depth, level)
            ans.append(level)

        return ans
```

**Time Complexity:** O(n²) worst case.

**Auxiliary Space:** O(h).

**Bottleneck:** Repeatedly visiting the same nodes for different levels.

### Approach 2 – Optimal BFS

1. Initialize a queue with the root node.
2. Capture the current queue size.
3. Process exactly those many nodes.
4. Enqueue their left and right children.
5. Append the completed level to the answer.

### Important Formula

```python
size = len(q)
```

### Optimal Code

```python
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
```

### Dry Run

```text
Input: root = [3,9,20,null,null,15,7]

Initial Queue = [3]
ans = []
```

| Level | Size | Pop | Queue After Processing | Current Level |
|---|---:|---:|---|---|
| 0 | 1 | 3 | [9, 20] | [3] |
| 1 | 2 | 9 | [20] | [9] |
| 1 | 2 | 20 | [15, 7] | [9, 20] |
| 2 | 2 | 15 | [7] | [15] |
| 2 | 2 | 7 | [] | [15, 7] |

```text
After Level 0: [[3]]
After Level 1: [[3],[9,20]]
After Level 2: [[3],[9,20],[15,7]]

Output: [[3],[9,20],[15,7]]
```

### Complexity

| Approach | Time | Auxiliary Space |
|---|---|---|
| Brute Force | O(n²) | O(h) |
| BFS | O(n) | O(w) |

### Edge Cases

| Input | Output |
|---|---|
| `[]` | `[]` |
| `[1]` | `[[1]]` |
| `[1,null,2]` | `[[1],[2]]` |
| `[1,1,1]` | `[[1],[1,1]]` |
| `[-1,-2,-3]` | `[[-1],[-2,-3]]` |

### Key Takeaways

- Level-wise processing immediately suggests BFS.
- Store node objects in the queue.
- Store node values in the result.
- Capture the queue size before processing a level.
- Create a fresh level array during every outer iteration.
- Append the completed level after the inner loop.

### Memory Trick

```text
While loop → Levels
For loop   → Nodes within a level
```

---

# 6.2 LC 199 – Binary Tree Right Side View

**Problem:** [LeetCode 199](https://leetcode.com/problems/binary-tree-right-side-view/)

**Difficulty:** Medium

**Pattern:** BFS + Queue / Right-First DFS

### Problem Statement

Given the root of a binary tree, return the values visible when viewing the tree from its right side, ordered from top to bottom.

### Example

```text
Input: root = [1,2,3,null,5,null,4]

              1
            /   \
           2     3
            \     \
             5     4

Output: [1,3,4]
```

### Important Test Case

```text
Input: root = [1,2,3,4,null,null,null,5]

              1
            /   \
           2     3
          /
         4
        /
       5

Output: [1,3,4,5]
```

Following only right child pointers fails when the left subtree extends deeper than the right subtree.

### Approach 1 – BFS With Level Array

1. Perform normal level-order traversal.
2. Store values belonging to the current level.
3. Extract the last value from the current level.
4. Append that value to the answer.
5. Repeat until all levels are processed.

```python
from collections import deque

class Solution:
    def rightSideView(self, root: TreeNode | None) -> list[int]:
        if not root:
            return []

        q = deque([root])
        ans = []

        while q:
            level = []

            for _ in range(len(q)):
                node = q.popleft()
                level.append(node.val)

                if node.left:
                    q.append(node.left)

                if node.right:
                    q.append(node.right)

            ans.append(level[-1])

        return ans
```

**Time Complexity:** O(n)

**Auxiliary Space:** O(w)

**Bottleneck:** Unnecessary storage of all values belonging to the current level.

### Approach 2 – Optimized BFS Without Level Array

1. Initialize a queue with the root.
2. Capture the current level size.
3. Process each node from left to right.
4. Append the value only when processing the last node of the level.
5. Enqueue children for the next level.

### Important Formulas

```python
# Right Side View
i == size - 1

# Left Side View
i == 0
```

These conditions assume left children are enqueued before right children.

### Optimal BFS Code

```python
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
```

### BFS Dry Run

```text
Input: root = [1,2,3,null,5,null,4]

Initial Queue = [1]
ans = []
```

| Level | Size | i | Node | Queue After Processing | Answer |
|---|---:|---:|---:|---|---|
| 0 | 1 | 0 | 1 | [2, 3] | [1] |
| 1 | 2 | 0 | 2 | [3, 5] | [1] |
| 1 | 2 | 1 | 3 | [5, 4] | [1, 3] |
| 2 | 2 | 0 | 5 | [4] | [1, 3] |
| 2 | 2 | 1 | 4 | [] | [1, 3, 4] |

```text
Output: [1,3,4]
```

### Approach 3 – Recursive DFS

**Alternative approach for revision.**

Instead of normal preorder traversal, visit the right subtree before the left subtree.

```text
Normal Preorder: Root → Left → Right

Modified Preorder: Root → Right → Left
```

The first node encountered at each depth is the rightmost visible node.

1. Initialize an empty result array.
2. Start DFS from the root at depth 0.
3. If the current depth equals the answer length, append the node.
4. Recursively visit the right child.
5. Recursively visit the left child.

### Important Formula

```python
if depth == len(ans):
    ans.append(node.val)
```

### DFS Code

```python
class Solution:
    def rightSideView(self, root: TreeNode | None) -> list[int]:
        ans = []

        def dfs(node, depth):
            if not node:
                return

            # First node encountered at this depth
            if depth == len(ans):
                ans.append(node.val)

            dfs(node.right, depth + 1)
            dfs(node.left, depth + 1)

        dfs(root, 0)
        return ans
```

### DFS Dry Run

```text
              1
            /   \
           2     3
          / \     \
         4   5     6
        /
       7
```

| Node | Depth | Answer Length Before | First Visit? | Answer |
|---|---:|---:|---|---|
| 1 | 0 | 0 | Yes | [1] |
| 3 | 1 | 1 | Yes | [1, 3] |
| 6 | 2 | 2 | Yes | [1, 3, 6] |
| 2 | 1 | 3 | No | [1, 3, 6] |
| 5 | 2 | 3 | No | [1, 3, 6] |
| 4 | 2 | 3 | No | [1, 3, 6] |
| 7 | 3 | 3 | Yes | [1, 3, 6, 7] |

```text
Output: [1,3,6,7]
```

### Complexity

| Approach | Time | Auxiliary Space |
|---|---|---|
| BFS with level array | O(n) | O(w) |
| Optimized BFS | O(n) | O(w) |
| Recursive DFS | O(n) | O(h) |

### Edge Cases

| Input | Output |
|---|---|
| `[]` | `[]` |
| `[1]` | `[1]` |
| `[1,2,null,3]` | `[1,2,3]` |
| `[1,null,2,null,3]` | `[1,2,3]` |
| `[1,2,3,4]` | `[1,3,4]` |
| `[1,1,1]` | `[1,1]` |

### Key Takeaways

- BFS collects the last node of every level.
- Right-first DFS collects the first node of every depth.
- A deeper left subtree can also contribute to the right-side view.
- A separate level array is unnecessary when only one node is required.

### Memory Trick

```text
LC 102 → Collect every node of each level.
LC 199 → Collect the last node of each level.

BFS → Last node at each level.
DFS → First node at each depth, visiting right first.
```

---

# 6.3 LC 236 – Lowest Common Ancestor of a Binary Tree

**Problem:** [LeetCode 236](https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-tree/)

**Difficulty:** Medium

**Pattern:** Bottom-Up DFS

### Problem Statement

Given a binary tree and two nodes `p` and `q`, return their lowest common ancestor.

The lowest common ancestor is the deepest node that contains both target nodes in its subtree.

A node can be an ancestor of itself.

### Example

```text
Input: root = [3,5,1,6,2,0,8,null,null,7,4]

               3
             /   \
            5     1
           / \   / \
          6   2 0   8
             / \
            7   4
```

| p | q | LCA | Reason |
|---:|---:|---:|---|
| 5 | 1 | 3 | Targets belong to different subtrees |
| 5 | 4 | 5 | Node 5 is an ancestor of 4 |
| 6 | 4 | 5 | Both targets belong to the subtree rooted at 5 |
| 7 | 4 | 2 | Both nodes share the same parent |
| 0 | 8 | 1 | Both targets belong to the subtree rooted at 1 |

### Approach 1 – Parent Dictionary + HashSet

1. Traverse the tree and store the parent of every node.
2. Start from node `p` and move towards the root.
3. Store all ancestors of `p`, including itself, in a HashSet.
4. Start from node `q` and move towards the root.
5. Return the first node found in the ancestor set.

### Code

```python
class Solution:
    def lowestCommonAncestor(
        self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode'
    ) -> 'TreeNode':

        parent = {root: None}
        stack = [root]

        while stack:
            node = stack.pop()

            if node.left:
                parent[node.left] = node
                stack.append(node.left)

            if node.right:
                parent[node.right] = node
                stack.append(node.right)

        ancestors = set()

        while p:
            ancestors.add(p)
            p = parent[p]

        # First common ancestor encountered from q
        while q not in ancestors:
            q = parent[q]

        return q
```

### Dry Run

```text
p = 6
q = 4
```

**Parent Dictionary**

```text
{
    3: None,
    5: 3,
    1: 3,
    6: 5,
    2: 5,
    0: 1,
    8: 1,
    7: 2,
    4: 2
}
```

Node values are displayed for readability. The implementation stores node objects.

**Collect ancestors of p**

| Current Node | Parent | Ancestor Set |
|---:|---|---|
| 6 | 5 | {6} |
| 5 | 3 | {6, 5} |
| 3 | None | {6, 5, 3} |

**Traverse upwards from q**

| Current Node | Present in Set? | Action |
|---:|---|---|
| 4 | No | Move to 2 |
| 2 | No | Move to 5 |
| 5 | Yes | Return 5 |

```text
Output: 5
```

**Time Complexity:** O(n)

**Auxiliary Space:** O(n)

**Bottleneck:** Additional memory required for the parent dictionary and ancestor set.

### Approach 2 – Optimal Recursive DFS

1. Return `None` when the current node is empty.
2. Return the current node if it equals `p` or `q`.
3. Recursively search the left and right subtrees.
4. If both subtrees return a node, the current node is the LCA.
5. Otherwise, propagate the non-empty result upwards.

### Important Conditions

| Left Result | Right Result | Return |
|---|---|---|
| None | None | None |
| Found | None | Left |
| None | Found | Right |
| Found | Found | Current node |

### Important Formula

```python
if left and right:
    return root

return left or right
```

### Optimal Code

```python
class Solution:
    def lowestCommonAncestor(
        self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode'
    ) -> 'TreeNode':

        if not root or root == p or root == q:
            return root

        left = self.lowestCommonAncestor(root.left, p, q)
        right = self.lowestCommonAncestor(root.right, p, q)

        # Targets found in different subtrees
        if left and right:
            return root

        # Propagate the result upwards
        return left or right
```

### Dry Run 1 – Targets in Different Subtrees

```text
Input: root = [3,5,1,6,2,0,8,null,null,7,4]
p = 5
q = 1

               3
             /   \
            5     1
           / \   / \
          6   2 0   8
             / \
            7   4
```

### Recursive Call Flow

```text
LCA(3)
    left = LCA(5)
        root == p
        return 5

    right = LCA(1)
        root == q
        return 1

    left = 5
    right = 1

    Both sides returned a node.
    return 3
```

| Step | Operation | Recursion Stack |
|---|---|---|
| 1 | Call LCA(3) | [3] |
| 2 | Call LCA(5) | [3, 5] |
| 3 | Return 5 | [3] |
| 4 | Call LCA(1) | [3, 1] |
| 5 | Return 1 | [3] |
| 6 | Return 3 | [] |

```text
Output: 3
```

### Dry Run 2 – Both Targets in the Same Subtree

```text
p = 6
q = 4
```

```text
LCA(3)
    left = LCA(5)
        left = LCA(6)
            return 6

        right = LCA(2)
            left = LCA(7)
                LCA(None) → None
                LCA(None) → None
                return None

            right = LCA(4)
                return 4

            left = None, right = 4
            return 4

        left = 6, right = 4
        return 5

    right = LCA(1)
        left = LCA(0)
            return None

        right = LCA(8)
            return None

        return None

    left = 5, right = None
    return 5
```

| Current Node | Left Result | Right Result | Returns |
|---:|---|---|---|
| 6 | — | — | 6 |
| 7 | None | None | None |
| 4 | — | — | 4 |
| 2 | None | 4 | 4 |
| 5 | 6 | 4 | **5** |
| 0 | None | None | None |
| 8 | None | None | None |
| 1 | None | None | None |
| 3 | 5 | None | 5 |

```text
Output: 5
```

### Dry Run 3 – One Target Is an Ancestor of the Other

```text
p = 5
q = 4

LCA(3)
    left = LCA(5)
        root == p
        return 5

    right = LCA(1)
        return None

    left = 5
    right = None

    return 5
```

**Why can we immediately return 5 without searching for 4?**

Both targets are guaranteed to exist.

- If node 4 lies below node 5, node 5 is already their LCA.
- If node 4 lies elsewhere, a higher ancestor will receive both results and become the LCA.

Therefore, searching deeper after finding a target is unnecessary.

### Complexity

| Approach | Time | Auxiliary Space |
|---|---|---|
| Parent Dictionary + HashSet | O(n) | O(n) |
| Recursive DFS | O(n) | O(h) |
| Recursive DFS on balanced tree | O(n) | O(log n) |
| Recursive DFS on skewed tree | O(n) | O(n) |

### Edge Cases

| Scenario | Expected Result |
|---|---|
| Both targets in different subtrees | Current common ancestor |
| Both targets in the same subtree | LCA returned from that subtree |
| One target is the root | Root |
| One target is an ancestor of the other | Ancestor node |
| Targets are siblings | Their parent |

### Important Interview Follow-Up

What happens if one of the target nodes does not exist?

The standard recursive solution may return the existing target. Additional verification is required when the problem does not guarantee the existence of both targets.

### Key Takeaways

- Parent depends on children's results, indicating Bottom-Up DFS.
- Return node objects instead of node values.
- A node can be an ancestor of itself.
- The first recursive merge receiving both target branches identifies the LCA.
- A previously discovered LCA is propagated upwards.

### Memory Trick

```text
Found target     → Return current node.
Found both sides → Return current node.
Found one side   → Return that side.
Found nothing    → Return None.
```

---

# 6.4 LC 124 – Binary Tree Maximum Path Sum

**Problem:** [LeetCode 124](https://leetcode.com/problems/binary-tree-maximum-path-sum/)

**Difficulty:** Hard

**Pattern:** Bottom-Up DFS + Kadane's Concept

### Problem Statement

Given the root of a binary tree, return the maximum sum of any non-empty path.

### Important Conditions

- A path can start and end at any node.
- A path does not have to pass through the root.
- A path does not have to end at a leaf.
- A node cannot appear more than once.
- A path cannot branch.
- A single node is a valid path.
- Node values can be negative.

### Example 1

```text
Input: root = [1,2,3]

              1
            /   \
           2     3

Maximum Path = 2 → 1 → 3

Output: 6
```

### Example 2

```text
Input: root = [-10,9,20,null,null,15,7]

              -10
              / \
             9   20
                /  \
               15   7

Maximum Path = 15 → 20 → 7

Output: 42
```

### Example 3

```text
Input: root = [-3,-2,-5]

              -3
             /  \
           -2   -5

Maximum Path = -2

Output: -2
```

### Approach 1 – Brute Force

1. Consider every node as the highest point of a possible path.
2. Calculate the maximum downward contribution from its left subtree.
3. Calculate the maximum downward contribution from its right subtree.
4. Ignore negative contributions.
5. Update the maximum complete path sum for every node.

### Brute Force Code

```python
class Solution:
    def maxPathSum(self, root: TreeNode | None) -> int:
        maxSum = float("-inf")

        def gain(node):
            if not node:
                return 0

            left = gain(node.left)
            right = gain(node.right)

            return node.val + max(0, left, right)

        def dfs(node):
            nonlocal maxSum

            if not node:
                return

            left = max(0, gain(node.left))
            right = max(0, gain(node.right))

            maxSum = max(maxSum, node.val + left + right)

            dfs(node.left)
            dfs(node.right)

        dfs(root)
        return maxSum
```

**Time Complexity:** O(n²) worst case.

**Auxiliary Space:** O(h).

**Bottleneck:** Repeatedly calculating the maximum contribution of the same subtrees.

### Approach 2 – Optimal Postorder DFS

This problem combines two previously learned concepts.

| Previous Problem | Concept Applied |
|---|---|
| LC 53 – Maximum Subarray | Ignore negative contributions |
| LC 236 – Lowest Common Ancestor | Collect information from both subtrees |

### Core Intuition

Consider the following tree.

```text
              10
             /
            20
           /  \
          15   7
```

At node 20:

```text
Left contribution = 15
Right contribution = 7
```

The maximum complete path through node 20 is:

```text
15 → 20 → 7

Sum = 15 + 20 + 7 = 42
```

However, node 10 cannot extend this entire path because including all four nodes would create a branch at node 20.

The maximum extendable path from node 20 is:

```text
15 → 20

Sum = 15 + 20 = 35
```

Node 10 can extend this path.

```text
15 → 20 → 10

Sum = 15 + 20 + 10 = 45
```

This requires maintaining two different values.

| Value | Purpose |
|---|---|
| Global Maximum | Best complete path discovered anywhere in the tree |
| Recursive Return Value | Best single branch that the parent can extend |

### Optimal Approach

1. Initialize the global maximum to negative infinity.
2. Return zero for empty nodes.
3. Recursively calculate left and right contributions.
4. Discard negative contributions and update the global maximum.
5. Return the current value plus the larger contribution to the parent.

### Important Formulas

#### Ignore Negative Contributions

```python
left = max(0, dfs(node.left))
right = max(0, dfs(node.right))
```

#### Calculate Maximum Complete Path

```python
maxSum = max(maxSum, node.val + left + right)
```

#### Return Maximum Extendable Path

```python
return node.val + max(left, right)
```

### Optimal Code

```python
class Solution:
    def maxPathSum(self, root: TreeNode | None) -> int:
        maxSum = float("-inf")

        def dfs(node):
            nonlocal maxSum

            if not node:
                return 0

            # Ignore negative contributions
            left = max(0, dfs(node.left))
            right = max(0, dfs(node.right))

            # Calculate the complete path using both branches
            maxSum = max(maxSum, node.val + left + right)

            # Return only one extendable branch
            return node.val + max(left, right)

        dfs(root)
        return maxSum
```

### Dry Run 1 – Understanding the Return Value

```text
Input: root = [1,2,3]

              1
            /   \
           2     3

Initially:
maxSum = -inf
```

### Recursive Call Flow

```text
dfs(1)
    left = dfs(2)
        left = 0
        right = 0

        maxSum = max(-inf, 2+0+0)
               = 2

        return 2 + max(0,0)
               = 2

    right = dfs(3)
        left = 0
        right = 0

        maxSum = max(2, 3+0+0)
               = 3

        return 3 + max(0,0)
               = 3

    left = 2
    right = 3

    maxSum = max(3, 1+2+3)
           = 6

    return 1 + max(2,3)
           = 4
```

| Node | Left | Right | Complete Path | Global Maximum | Returns |
|---:|---:|---:|---:|---:|---:|
| 2 | 0 | 0 | 2 | 2 | 2 |
| 3 | 0 | 0 | 3 | 3 | 3 |
| 1 | 2 | 3 | 6 | 6 | 4 |

### Why Does DFS Return 4 When the Answer Is 6?

```python
dfs(root)       # Returns 4, which is ignored
return maxSum   # Returns 6
```

Every recursive call follows the same rule of returning the maximum contribution that its parent could extend.

The root has no parent, so its returned contribution is discarded.

```text
Global Maximum = 6
DFS Return Value = 4

Final Output = 6
```

### Dry Run 2 – Maximum Path Excludes the Root

```text
Input: root = [-10,9,20,null,null,15,7]

              -10
              / \
             9   20
                /  \
               15   7

Initially:
maxSum = -inf
```

| Node | Left | Right | Complete Path | Global Maximum | Returns |
|---:|---:|---:|---:|---:|---:|
| 9 | 0 | 0 | 9 | 9 | 9 |
| 15 | 0 | 0 | 15 | 15 | 15 |
| 7 | 0 | 0 | 7 | 15 | 7 |
| 20 | 15 | 7 | 42 | 42 | 35 |
| -10 | 9 | 35 | 34 | 42 | 25 |

**At node 20**

```text
left = 15
right = 7

maxSum = max(15, 20 + 15 + 7)
       = 42

return 20 + max(15, 7)
       = 35
```

**At node -10**

```text
left = 9
right = 35

maxSum = max(42, -10 + 9 + 35)
       = 42

return -10 + max(9, 35)
       = 25
```

```text
Maximum Path = 15 → 20 → 7

Output: 42
```

### Dry Run 3 – All Negative Values

```text
Input: root = [-3,-2,-5]

              -3
             /  \
           -2   -5

Initially:
maxSum = -inf
```

| Node | Left | Right | Complete Path | Global Maximum | Returns |
|---:|---:|---:|---:|---:|---:|
| -2 | 0 | 0 | -2 | -2 | -2 |
| -5 | 0 | 0 | -5 | -2 | -5 |
| -3 | 0 | 0 | -3 | -2 | -3 |

```text
Output: -2
```

At the root, both negative child contributions are discarded.

The global maximum still contains the largest individual node value.

Initializing `maxSum` to zero would incorrectly return zero for an all-negative tree.

### Why Do We Need a Helper Function?

The recursive function and the main function have different responsibilities.

| Function | Responsibility |
|---|---|
| `dfs(node)` | Return the maximum contribution to the parent |
| `maxPathSum(root)` | Return the maximum complete path in the tree |

A nested helper function allows these two responsibilities to remain separate.

### Why Do We Need `nonlocal maxSum`?

```python
maxSum = float("-inf")

def dfs(node):
    nonlocal maxSum
```

All recursive calls need to update the same maximum value.

Using `nonlocal` allows the nested function to reassign the variable belonging to its enclosing function.

### Complexity

| Approach | Time | Auxiliary Space |
|---|---|---|
| Brute Force | O(n²) | O(h) |
| Optimal Postorder DFS | O(n) | O(h) |
| Balanced Tree | O(n) | O(log n) |
| Skewed Tree | O(n) | O(n) |

### Edge Cases

| Input | Output |
|---|---:|
| `[5]` | 5 |
| `[-3]` | -3 |
| `[-3,-2,-5]` | -2 |
| `[1,2,3]` | 6 |
| `[1,-2,3]` | 4 |
| `[0,0,0]` | 0 |
| `[1,null,2,null,3]` | 6 |
| `[-10,9,20,null,null,15,7]` | 42 |

### Key Takeaways

- Use Postorder DFS when both subtree results are required.
- Ignore negative child contributions using Kadane's concept.
- Initialize the maximum to negative infinity.
- Update the global maximum using both branches.
- Return only one branch to the parent.
- The maximum path can exist entirely inside a subtree.
- The value returned by the root's DFS call can differ from the final answer.

### Memory Trick

```text
Calculate using BOTH branches.
Return using only ONE branch.

Global Answer = node.val + left + right

Parent Return = node.val + max(left, right)
```

---

## 7. Important Python Tricks

### 7.1 Use Deque for BFS

```python
from collections import deque

q = deque([root])

q.append(node)
node = q.popleft()
```

| Operation | Time Complexity |
|---|---|
| `deque.append()` | O(1) |
| `deque.popleft()` | O(1) |
| `list.append()` | O(1) amortized |
| `list.pop(0)` | O(n) |

### 7.2 Capture Current Level Size

```python
size = len(q)

for _ in range(size):
    node = q.popleft()
```

Newly inserted children remain available for the next level.

### 7.3 Return the Non-Empty Result

```python
return left or right
```

| Left | Right | Result |
|---|---|---|
| None | None | None |
| Node | None | Left node |
| None | Node | Right node |
| Node A | Node B | Node A |

For LC 236, handle the case where both children return nodes before using this shortcut.

### 7.4 Initialize Maximum and Minimum

```python
maximum = float("-inf")
minimum = float("inf")
```

Useful when values can be negative or positive.

### 7.5 Discard Negative Contributions

```python
left = max(0, dfs(node.left))
right = max(0, dfs(node.right))
```

Useful when including a negative subtree is optional.

### 7.6 Shared Variable Using `nonlocal`

```python
def solve(root):
    ans = float("-inf")

    def dfs(node):
        nonlocal ans

        if not node:
            return

        ans = max(ans, node.val)

        dfs(node.left)
        dfs(node.right)

    dfs(root)
    return ans
```

### 7.7 Shared Variable Using `self`

```python
self.maxSum = float("-inf")

def dfs(node):
    if not node:
        return

    self.maxSum = max(self.maxSum, node.val)

    dfs(node.left)
    dfs(node.right)
```

Reset instance variables at the beginning of every public method call.

### 7.8 Avoid Recursion Depth Issues

Highly skewed trees can exceed Python's recursion limit.

For deep trees, consider:

- Iterative DFS with an explicit stack.
- BFS when suitable.
- Iterative postorder traversal for bottom-up calculations.

---

## 8. Common Mistakes

### Mistake 1 – Forgetting the Empty Tree Condition

```python
# Incorrect
q = deque([root])

while q:
    node = q.popleft()
    print(node.val)
```

```python
# Correct
if not root:
    return []

q = deque([root])
```

### Mistake 2 – Storing Values Instead of Nodes

```python
# Incorrect
q.append(node.left.val)
```

```python
# Correct
q.append(node.left)
```

The node object is required to access its children.

### Mistake 3 – Mixing Different Levels

```python
# Incorrect
while q:
    level = []

    while q:
        node = q.popleft()

        if node.left:
            q.append(node.left)

        if node.right:
            q.append(node.right)

        level.append(node.val)
```

```python
# Correct
while q:
    level = []
    size = len(q)

    for _ in range(size):
        node = q.popleft()

        if node.left:
            q.append(node.left)

        if node.right:
            q.append(node.right)

        level.append(node.val)
```

### Mistake 4 – Appending the Level Inside the Inner Loop

```python
# Incorrect
for _ in range(size):
    node = q.popleft()
    level.append(node.val)
    ans.append(level)
```

```python
# Correct
for _ in range(size):
    node = q.popleft()
    level.append(node.val)

ans.append(level)
```

### Mistake 5 – Following Only Right Pointers

```python
# Incorrect for Right Side View
while root:
    ans.append(root.val)
    root = root.right
```

A deeper left subtree may contain visible nodes.

### Mistake 6 – Returning Node Values in LCA

```python
# Incorrect
if root == p or root == q:
    return root.val
```

```python
# Correct
if root == p or root == q:
    return root
```

### Mistake 7 – Initializing Maximum Path Sum to Zero

```python
# Incorrect
maxSum = 0
```

```python
# Correct
maxSum = float("-inf")
```

An all-negative tree requires selecting a negative node.

### Mistake 8 – Returning Both Branches to the Parent

```python
# Incorrect
return node.val + left + right
```

```python
# Correct
return node.val + max(left, right)
```

A valid path cannot branch.

### Mistake 9 – Returning the DFS Result Instead of the Global Maximum

```python
# Incorrect for LC 124
return dfs(root)
```

```python
# Correct
dfs(root)
return maxSum
```

### Mistake 10 – Forgetting `nonlocal`

```python
# Incorrect
maxSum = float("-inf")

def dfs(node):
    maxSum = max(maxSum, node.val)
```

```python
# Correct
maxSum = float("-inf")

def dfs(node):
    nonlocal maxSum
    maxSum = max(maxSum, node.val)
```

---

## 9. Important Edge Cases

| Edge Case | What to Verify |
|---|---|
| Empty tree | Correct base case |
| Single node | Root is processed correctly |
| Left-skewed tree | Recursion depth and missing right children |
| Right-skewed tree | Recursion depth and missing left children |
| Balanced tree | Both subtrees are processed correctly |
| Duplicate values | Compare node objects when identity matters |
| All negative values | Initialize maximum to negative infinity |
| All zero values | Avoid treating valid numerical zero as missing |
| Missing children | Check for `None` before accessing children |
| Target is the root | Handle target base case |
| Both targets in the same subtree | Propagate the recursive answer |
| Maximum path excludes the root | Maintain a shared maximum |
| Very deep tree | Consider iterative traversal |

---

## 10. Time and Space Complexity

### Traversal Complexity

| Traversal | Time | Auxiliary Space |
|---|---|---|
| Recursive Preorder | O(n) | O(h) |
| Recursive Inorder | O(n) | O(h) |
| Recursive Postorder | O(n) | O(h) |
| Iterative DFS | O(n) | O(h) for standard binary-tree DFS |
| BFS | O(n) | O(w) |

### Balanced vs Skewed Trees

| Tree Structure | Recursive DFS Space | BFS Space |
|---|---|---|
| Balanced Binary Tree | O(log n) | O(n) worst case |
| Perfect Binary Tree | O(log n) | O(n) |
| Skewed Binary Tree | O(n) | O(1) |

### Problems Complexity Summary

| LC | Problem | Approach | Time | Auxiliary Space |
|---|---|---|---|---|
| 102 | Level Order Traversal | Repeated DFS | O(n²) | O(h) |
| 102 | Level Order Traversal | BFS | O(n) | O(w) |
| 199 | Right Side View | BFS with level array | O(n) | O(w) |
| 199 | Right Side View | Optimized BFS | O(n) | O(w) |
| 199 | Right Side View | DFS | O(n) | O(h) |
| 236 | Lowest Common Ancestor | Dictionary + HashSet | O(n) | O(n) |
| 236 | Lowest Common Ancestor | Recursive DFS | O(n) | O(h) |
| 124 | Maximum Path Sum | Repeated subtree calculations | O(n²) | O(h) |
| 124 | Maximum Path Sum | Postorder DFS | O(n) | O(h) |

Output space is excluded from auxiliary space.

### Why Does DFS Take O(n) Despite Two Recursive Calls?

```python
left = dfs(node.left)
right = dfs(node.right)
```

The recursive calls process separate subtrees.

Each node is processed once, assuming constant work per node.

```text
Total work = Number of nodes × Constant work

Time Complexity = O(n)
```

### Why Does BFS Take O(n) Despite Nested Loops?

```python
while q:
    for _ in range(len(q)):
        node = q.popleft()
```

Every node enters and leaves the queue exactly once.

The total number of inner-loop iterations across all levels is `n`.

### Why Does Recursive DFS Take O(h) Space?

The recursion stack stores active function calls along the current traversal path.

Once a recursive call finishes, its stack frame is removed.

The maximum number of simultaneously active calls is proportional to the tree height.

---

## 11. Important Formulas and Cheat Sheet

### Tree Properties

```text
Total Edges              = n - 1
Maximum Nodes at Level L = 2^L
Maximum Nodes at Height H = 2^(H+1) - 1
Minimum Nodes at Height H = H + 1
Maximum Height           = n - 1
Minimum Height           = floor(log₂ n)
```

The above formulas use edge-based height for a non-empty tree.

### Recursive Formulas

Assume `L` and `R` represent the relevant subtree results.

| Problem | Formula | Base Case |
|---|---|---|
| Count Nodes | `1 + L + R` | `0` |
| Sum of Nodes | `node.val + L + R` | `0` |
| Maximum Depth | `1 + max(L, R)` | `0` |
| Maximum Value | `max(node.val, L, R)` | `-inf` |
| Minimum Value | `min(node.val, L, R)` | `inf` |
| Count Leaves | `L + R`, return 1 for leaf | `0` |
| Balanced Node Check | `abs(L - R) <= 1` | Height `0` |
| Diameter Through Node | `L + R` | Height `0` |
| Maximum Path Through Node | `node.val + L + R` | Contribution `0` |
| Maximum Extendable Path | `node.val + max(L, R)` | Contribution `0` |

For diameter and balance calculations, use node-based subtree heights.

For maximum path sum, discard negative child contributions first.

### BFS Formulas

```python
# Current level size
size = len(q)

# Leftmost node
i == 0

# Rightmost node
i == size - 1

# Average of current level
levelSum / size

# First node at a new depth during DFS
depth == len(ans)
```

### LCA Formula

```python
if not root or root == p or root == q:
    return root

left = dfs(root.left)
right = dfs(root.right)

if left and right:
    return root

return left or right
```

### Maximum Path Sum Formula

```python
left = max(0, dfs(node.left))
right = max(0, dfs(node.right))

maxSum = max(maxSum, node.val + left + right)

return node.val + max(left, right)
```

### Helper Function Identification

Consider using a helper function when:

- The recursive return value differs from the final answer.
- A shared maximum or minimum must be maintained.
- Extra parameters such as depth or running sum are required.
- Multiple recursive results need to be combined.

---

## 12. Interview Follow-Up Questions

### Q1. Why do we use a queue for level-order traversal?

A queue follows FIFO. Nodes discovered earlier are processed first, preserving level-wise traversal order.

### Q2. Why do we capture the queue size before processing a level?

Processing the current level adds children belonging to the next level. Capturing the size prevents newly added children from being processed prematurely.

### Q3. Can level-order traversal be implemented using DFS?

Yes. Pass the current depth as a recursive argument and store each node in the result array corresponding to its depth.

```python
def levelOrder(root):
    ans = []

    def dfs(node, depth):
        if not node:
            return

        if depth == len(ans):
            ans.append([])

        ans[depth].append(node.val)

        dfs(node.left, depth + 1)
        dfs(node.right, depth + 1)

    dfs(root, 0)
    return ans
```

### Q4. How can we modify Right Side View to obtain Left Side View?

For left-to-right BFS:

```python
if i == 0:
    ans.append(node.val)
```

For DFS, visit the left subtree before the right subtree and record the first node at each depth.

### Q5. Can DFS and BFS have different space complexities?

Yes.

- DFS space depends on tree height.
- BFS space depends on maximum tree width.
- DFS can be more memory-efficient for wide, balanced trees.
- BFS can be more memory-efficient for skewed trees.

### Q6. Why does LCA return immediately when a target is found?

A target can be an ancestor of the other target.

If the second target is outside the current subtree, a higher ancestor will combine the two results.

This relies on both targets being guaranteed to exist.

### Q7. What happens if one target does not exist in the LCA problem?

The standard recursive solution may return the existing target.

Additional validation or a recursive result tracking how many targets were found is required.

### Q8. Why does Maximum Path Sum ignore negative contributions?

A negative child contribution reduces the path sum.

Since including a child is optional, choosing zero produces an equal or better result.

### Q9. Why do we update the global maximum with both branches but return only one?

A complete path can connect the left subtree to the right subtree through the current node.

An extendable path must leave room for the connection to the parent, so it can include only one downward branch.

### Q10. Why initialize the maximum to negative infinity?

A valid path must contain at least one node.

For an all-negative tree, zero would represent an invalid empty path.

### Q11. Why is the DFS return value ignored at the root in LC 124?

The recursive function returns an extendable contribution.

The root has no parent, so its contribution is unnecessary. The shared maximum already stores the best complete path.

### Q12. Can we solve Maximum Path Sum without `nonlocal`?

Yes. Common alternatives include:

- Using an instance variable such as `self.maxSum`.
- Using a mutable container.
- Returning both the maximum subtree path and the maximum extendable contribution from each recursive call.

### Q13. What is the relationship between Kadane's Algorithm and Maximum Path Sum?

Both algorithms discard negative contributions that would reduce the current result.

| Kadane's Algorithm | Binary Tree Maximum Path Sum |
|---|---|
| Processes a linear array | Processes a hierarchical tree |
| Considers previous running sum | Considers child contributions |
| Discards negative running contributions | Discards negative subtree contributions |
| Maintains a global maximum | Maintains a global maximum |

### Q14. How can we avoid recursion depth issues?

Use an explicit stack for iterative DFS or a queue for BFS where appropriate.

For postorder-dependent problems, use an iterative postorder traversal that processes children before their parents.

---

## 13. Practice Tracker

### Core Problems

- [x] [102. Binary Tree Level Order Traversal](https://leetcode.com/problems/binary-tree-level-order-traversal/) – BFS
- [x] [199. Binary Tree Right Side View](https://leetcode.com/problems/binary-tree-right-side-view/) – BFS
- [x] [236. Lowest Common Ancestor of a Binary Tree](https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-tree/) – Bottom-Up DFS
- [x] [124. Binary Tree Maximum Path Sum](https://leetcode.com/problems/binary-tree-maximum-path-sum/) – Postorder DFS

### Alternative Approaches for Revision

- [ ] LC 102 – Recursive DFS using depth.
- [ ] LC 199 – Right-first recursive DFS.
- [ ] LC 236 – Parent dictionary and HashSet.
- [ ] LC 124 – DFS returning two values without `nonlocal`.

### Additional Revision Problems

| LC | Problem | Difficulty | Pattern |
|---|---|---|---|
| 103 | [Binary Tree Zigzag Level Order Traversal](https://leetcode.com/problems/binary-tree-zigzag-level-order-traversal/) | Medium | BFS |
| 113 | [Path Sum II](https://leetcode.com/problems/path-sum-ii/) | Medium | DFS + Backtracking |
| 129 | [Sum Root to Leaf Numbers](https://leetcode.com/problems/sum-root-to-leaf-numbers/) | Medium | Top-Down DFS |
| 437 | [Path Sum III](https://leetcode.com/problems/path-sum-iii/) | Medium | Prefix Sum + DFS |
| 105 | [Construct Binary Tree from Preorder and Inorder Traversal](https://leetcode.com/problems/construct-binary-tree-from-preorder-and-inorder-traversal/) | Medium | Recursive Construction |
| 114 | [Flatten Binary Tree to Linked List](https://leetcode.com/problems/flatten-binary-tree-to-linked-list/) | Medium | DFS + Pointer Manipulation |
| 662 | [Maximum Width of Binary Tree](https://leetcode.com/problems/maximum-width-of-binary-tree/) | Medium | BFS + Indexing |
| 863 | [All Nodes Distance K in Binary Tree](https://leetcode.com/problems/all-nodes-distance-k-in-binary-tree/) | Medium | Parent Mapping + BFS |
| 297 | [Serialize and Deserialize Binary Tree](https://leetcode.com/problems/serialize-and-deserialize-binary-tree/) | Hard | DFS / BFS |
| 987 | [Vertical Order Traversal of a Binary Tree](https://leetcode.com/problems/vertical-order-traversal-of-a-binary-tree/) | Hard | Traversal + Sorting |

---

## 14. Quick Revision Before Interviews

### LC 102 – Binary Tree Level Order Traversal

**How to explain**

> Since the problem requires processing nodes level by level, I would use BFS with a queue. At the beginning of each iteration, I capture the queue size so that I process only the nodes belonging to the current level. While processing them, I enqueue their children for the next level. Every node is processed once, giving O(n) time and O(w) auxiliary space.

### LC 199 – Binary Tree Right Side View

**How to explain**

> I would use level-order traversal because I need one visible node from each level. Since I enqueue the left child before the right child, the last node processed at each level is the rightmost visible node. I can directly append that value without maintaining a separate level array.

### LC 236 – Lowest Common Ancestor

**How to explain**

> I would use Bottom-Up DFS. Each recursive call returns a target node, an already discovered common ancestor, or None. If both subtrees return a node, the current node is the lowest common ancestor. Otherwise, I propagate the non-empty result to the parent.

### LC 124 – Binary Tree Maximum Path Sum

**How to explain**

> I would use Postorder DFS to calculate the maximum contribution from both children. I discard negative contributions because including them would reduce the path sum. At each node, I update the global maximum using both branches. When returning to the parent, I include only the larger branch because a valid path cannot branch.

### Quick Comparison

| Problem | Main Observation | Important Condition |
|---|---|---|
| LC 102 | Process each level separately | `size = len(q)` |
| LC 199 | Collect the last node of each level | `i == size - 1` |
| LC 236 | Combine results from both subtrees | `if left and right` |
| LC 124 | Complete path vs extendable path | `left + right` vs `max(left, right)` |

### Five Questions Before Solving Any Tree Problem

1. Does the problem require level-wise processing?
2. Should information travel from parent to children or children to parent?
3. What should each recursive function return?
4. What should the base case return?
5. How should the left and right subtree results be combined?

### Additional Question for Advanced Problems

Does the value returned to the parent differ from the final answer?

If yes, consider maintaining a separate answer variable or returning multiple values.

---

## 15. Final Memory Tricks

### Traversal Memory Trick

```text
PRE  → Process root BEFORE children.
IN   → Process root IN BETWEEN children.
POST → Process root AFTER children.
BFS  → Process nodes LEVEL BY LEVEL.
```

### DFS Identification

```text
Parent gives information to children
    → Top-Down DFS
    → Function arguments
    → Usually Preorder

Children give information to parent
    → Bottom-Up DFS
    → Return values
    → Usually Postorder
```

### BFS Identification

```text
Each level separately → Capture queue size.

All nodes             → Collect every node.
Left Side View        → First node of each level.
Right Side View       → Last node of each level.
Maximum Depth         → Count levels.
Minimum Depth         → First encountered leaf.
Average of Levels     → Level sum / Level size.
```

### LCA Memory Trick

```text
Found target     → Return current node.
Found both sides → Return current node.
Found one side   → Return that side.
Found nothing    → Return None.
```

### Maximum Path Sum Memory Trick

```text
Negative contribution → Ignore.

Complete path:
    node.val + left + right

Extendable path:
    node.val + max(left, right)

Calculate with BOTH.
Return with ONE.
```

### Universal Recursive Thinking

```text
1. Define what dfs(node) should return.

2. Determine the base case.

3. Assume the left subtree returns the correct answer.

4. Assume the right subtree returns the correct answer.

5. Combine both results at the current node.

6. Return the required information to the parent.
```

> **The secret to solving recursive tree problems is to trust the recursive calls and focus on what the current node needs to do with the results returned by its children.**

---

## Pattern Completion Summary

| Metric | Status |
|---|---|
| Pattern | 10 – Binary Trees |
| Core Problems Completed | 4/4 |
| Medium Problems | 3 |
| Hard Problems | 1 |
| BFS | ✅ Completed |
| Recursive DFS | ✅ Completed |
| Bottom-Up DFS | ✅ Completed |
| Global Maximum with DFS | ✅ Completed |
| Pattern Status | ✅ Completed |

**Next Pattern:** Pattern 11 – Binary Search Trees (BST)
