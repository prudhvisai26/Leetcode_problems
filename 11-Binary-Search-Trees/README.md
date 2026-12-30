# Pattern 11 – Binary Search Trees (BST)

## 1. Introduction

A Binary Search Tree (BST) is a binary tree that follows a specific ordering property at every node.

```text
Left Subtree < Root < Right Subtree
```

The ordering property allows us to eliminate unnecessary search paths and perform efficient searching, insertion and deletion operations.

Binary Search Trees combine concepts from two previously completed patterns.

- **Pattern 08 – Binary Search:** Eliminate unnecessary portions of the search space.
- **Pattern 10 – Binary Trees:** Recursive traversal, iterative traversal and subtree processing.

### Problems Covered

| LC | Problem | Difficulty | Pattern |
|---|---|---|---|
| 98 | [Validate Binary Search Tree](https://leetcode.com/problems/validate-binary-search-tree/) | Medium | Top-Down DFS + Boundaries |
| 230 | [Kth Smallest Element in a BST](https://leetcode.com/problems/kth-smallest-element-in-a-bst/) | Medium | Recursive and Iterative Inorder Traversal |

---

## 2. Binary Search Tree Fundamentals

Consider the following BST.

```text
                8
              /   \
             3     10
            / \      \
           1   6      14
              / \
             4   7
```

### Important Properties

- Every node has at most two children.
- All values in the left subtree must be smaller than the current node.
- All values in the right subtree must be greater than the current node.
- Both left and right subtrees must independently satisfy the BST property.
- Duplicate values are disallowed under the strict BST definition used in LC 98.
- Inorder traversal produces strictly increasing values.
- A BST is not necessarily balanced.

### Understanding the BST Property

For node 8:

```text
Left Subtree  = [3, 1, 6, 4, 7]
Root          = 8
Right Subtree = [10, 14]
```

For node 3:

```text
Left Subtree  = [1]
Root          = 3
Right Subtree = [6, 4, 7]
```

Every node satisfies the required ordering property.

### Binary Tree vs Binary Search Tree

| Property | Binary Tree | Binary Search Tree |
|---|---|---|
| Maximum children | 2 | 2 |
| Ordering property | No | Yes |
| Searching | O(n) | O(h) |
| Minimum element | Traverse entire tree | Leftmost node |
| Maximum element | Traverse entire tree | Rightmost node |
| Inorder traversal | Arbitrary order | Sorted order |
| Reverse inorder traversal | Arbitrary order | Descending order |
| Binary search logic | No | Yes |

### Balanced vs Skewed BST

#### Balanced BST

```text
              4
            /   \
           2     6
          / \   / \
         1   3 5   7
```

```text
Number of nodes = 7
Height in nodes = 3

Search Complexity = O(log n)
```

#### Skewed BST

```text
        1
         \
          2
           \
            3
             \
              4
               \
                5
                 \
                  6
                   \
                    7
```

```text
Number of nodes = 7
Height in nodes = 7

Search Complexity = O(n)
```

### Important Observation

A BST guarantees ordering but does not guarantee balanced height.

```text
Search Complexity = O(h)

Balanced BST → O(log n)
Skewed BST   → O(n)
```

---

## 3. How to Identify BST Patterns

| Keywords / Requirements | Recommended Approach |
|---|---|
| Search for a target in BST | BST ordering |
| Find minimum element | Leftmost node |
| Find maximum element | Rightmost node |
| Find kth smallest element | Inorder traversal |
| Find kth largest element | Reverse inorder traversal |
| Validate Binary Search Tree | DFS + Lower and Upper Boundaries |
| Check strictly increasing order | Inorder traversal |
| Find next greater element in BST | Inorder successor |
| Find previous smaller element in BST | Inorder predecessor |
| Lowest common ancestor in BST | BST ordering |
| Minimum absolute difference | Consecutive inorder values |
| Range sum of BST | DFS + Pruning |
| Construct balanced BST from sorted array | Binary Search + Recursion |
| Insert a node | BST ordering |
| Delete a node | BST ordering + Successor or Predecessor |
| Repeated kth smallest queries | Augmented BST + Subtree Sizes |

### Decision-Making Framework

```text
Do I need to search for a particular value?
    → Use BST ordering.

Do I need elements in ascending order?
    → Inorder traversal.

Do I need elements in descending order?
    → Reverse inorder traversal.

Do I need to validate the entire BST?
    → DFS with lower and upper boundaries.

Do I need only the first k elements?
    → Inorder traversal with early termination.

Do I need to find the smallest or largest value?
    → Move continuously left or right.

Do I need to handle frequent rank queries and updates?
    → Maintain subtree sizes.
```

### Important Pattern Connection

| Previous Pattern | BST Application |
|---|---|
| Binary Search | Eliminate one subtree while searching |
| Binary Trees | Recursive and iterative traversal |
| Stack | Iterative inorder traversal |
| Top-Down DFS | Pass valid boundaries to children |
| Inorder DFS | Retrieve sorted values |

---

## 4. BST Operations and Universal Templates

### 4.1 Searching in a BST

Consider the following tree.

```text
                8
              /   \
             3     10
            / \      \
           1   6      14
              / \
             4   7
```

```text
Target = 7
```

### Approach

1. Start from the root.
2. If the current value equals the target, return the current node.
3. If the target is smaller, move towards the left subtree.
4. If the target is greater, move towards the right subtree.
5. Return None if the target does not exist.

### Iterative Search Template

```python
def searchBST(root, target):
    while root:
        if root.val == target:
            return root

        if target < root.val:
            root = root.left
        else:
            root = root.right

    return None
```

### Recursive Search Template

```python
def searchBST(root, target):
    if not root or root.val == target:
        return root

    if target < root.val:
        return searchBST(root.left, target)

    return searchBST(root.right, target)
```

### Dry Run

| Current Node | Target | Comparison | Direction |
|---:|---:|---|---|
| 8 | 7 | 7 < 8 | Left |
| 3 | 7 | 7 > 3 | Right |
| 6 | 7 | 7 > 6 | Right |
| 7 | 7 | 7 == 7 | Found |

```text
Search Path = 8 → 3 → 6 → 7

Output: Node 7
```

### Complexity

| Approach | Time | Auxiliary Space |
|---|---|---|
| Iterative Search | O(h) | O(1) |
| Recursive Search | O(h) | O(h) |

### Binary Search Array vs BST Search

| Binary Search Array | BST Search |
|---|---|
| `nums[mid] == target` | `root.val == target` |
| `target < nums[mid]` | `target < root.val` |
| `right = mid - 1` | `root = root.left` |
| `left = mid + 1` | `root = root.right` |

---

### 4.2 Finding the Minimum Element

The minimum element in a BST is always the leftmost node.

```python
def findMin(root):
    if not root:
        return None

    while root.left:
        root = root.left

    return root.val
```

```text
Search Path = 8 → 3 → 1

Minimum = 1
```

**Time Complexity:** O(h)

**Auxiliary Space:** O(1)

---

### 4.3 Finding the Maximum Element

The maximum element in a BST is always the rightmost node.

```python
def findMax(root):
    if not root:
        return None

    while root.right:
        root = root.right

    return root.val
```

```text
Search Path = 8 → 10 → 14

Maximum = 14
```

**Time Complexity:** O(h)

**Auxiliary Space:** O(1)

---

### 4.4 Recursive Inorder Traversal

**Order:** Left → Root → Right

```python
def inorder(root):
    ans = []

    def dfs(node):
        if not node:
            return

        dfs(node.left)
        ans.append(node.val)
        dfs(node.right)

    dfs(root)
    return ans
```

### Example

```text
              5
            /   \
           3     7
          / \   / \
         2   4 6   8
```

### Dry Run

| Step | Current Node | Result |
|---|---:|---|
| 1 | 2 | [2] |
| 2 | 3 | [2, 3] |
| 3 | 4 | [2, 3, 4] |
| 4 | 5 | [2, 3, 4, 5] |
| 5 | 6 | [2, 3, 4, 5, 6] |
| 6 | 7 | [2, 3, 4, 5, 6, 7] |
| 7 | 8 | [2, 3, 4, 5, 6, 7, 8] |

```text
Output: [2,3,4,5,6,7,8]
```

**Time Complexity:** O(n)

**Auxiliary Space:** O(h)

**Output Space:** O(n)

---

### 4.5 Iterative Inorder Traversal

An explicit stack can replace the implicit recursion stack.

### Algorithm

1. Initialize an empty stack.
2. Start from the root.
3. Keep moving left while pushing every visited node.
4. When the current node becomes None, pop the top node.
5. Process the popped node.
6. Move towards its right subtree.
7. Repeat until both the stack and current node are empty.

### Universal Template

```python
def inorder(root):
    stack = []
    curr = root
    ans = []

    while curr or stack:

        # Reach the leftmost node
        while curr:
            stack.append(curr)
            curr = curr.left

        curr = stack.pop()
        ans.append(curr.val)

        # Explore the right subtree
        curr = curr.right

    return ans
```

### Dry Run

```text
              5
            /   \
           3     7
          / \   / \
         2   4 6   8
```

| Step | Operation | Stack After Operation | Output |
|---|---|---|---|
| 1 | Push 5 | [5] | [] |
| 2 | Push 3 | [5, 3] | [] |
| 3 | Push 2 | [5, 3, 2] | [] |
| 4 | Pop 2 | [5, 3] | [2] |
| 5 | Pop 3 | [5] | [2, 3] |
| 6 | Push 4 | [5, 4] | [2, 3] |
| 7 | Pop 4 | [5] | [2, 3, 4] |
| 8 | Pop 5 | [] | [2, 3, 4, 5] |
| 9 | Push 7 | [7] | [2, 3, 4, 5] |
| 10 | Push 6 | [7, 6] | [2, 3, 4, 5] |
| 11 | Pop 6 | [7] | [2, 3, 4, 5, 6] |
| 12 | Pop 7 | [] | [2, 3, 4, 5, 6, 7] |
| 13 | Push 8 | [8] | [2, 3, 4, 5, 6, 7] |
| 14 | Pop 8 | [] | [2, 3, 4, 5, 6, 7, 8] |

```text
Output: [2,3,4,5,6,7,8]
```

### Why `while curr or stack`?

There are two situations where traversal must continue.

- The current node exists and its subtree needs to be explored.
- The current node is None, but the stack contains previously visited ancestors waiting to be processed.

Using `AND` would terminate the traversal prematurely.

### Memory Trick

```text
Push Left → Pop and Process → Move Right
```

**Time Complexity:** O(n)

**Auxiliary Space:** O(h)

---

### 4.6 Reverse Inorder Traversal

**Order:** Right → Root → Left

```python
def reverseInorder(root):
    ans = []

    def dfs(node):
        if not node:
            return

        dfs(node.right)
        ans.append(node.val)
        dfs(node.left)

    dfs(root)
    return ans
```

```text
Output: [8,7,6,5,4,3,2]
```

### Important Comparison

| Traversal | Order | Result |
|---|---|---|
| Inorder | Left → Root → Right | Ascending |
| Reverse Inorder | Right → Root → Left | Descending |

---

### 4.7 BST Validation Using Boundaries

Every node must satisfy the boundaries inherited from its ancestors.

```python
def validate(node, lower, upper):
    if not node:
        return True

    if not lower < node.val < upper:
        return False

    return (
        validate(node.left, lower, node.val)
        and validate(node.right, node.val, upper)
    )
```

### Important Formulas

```text
Initial Boundaries:
(-∞, +∞)

Current Node:
lower < node.val < upper

Left Subtree:
(lower, node.val)

Right Subtree:
(node.val, upper)
```

### Memory Trick

```text
Going Left  → Update Upper Boundary.
Going Right → Update Lower Boundary.
```

---

### 4.8 Insertion in a BST

### Approach

1. Start from the root.
2. Move left if the new value is smaller.
3. Move right if the new value is greater.
4. Create a new node when an empty position is reached.
5. Return the updated root.

The following implementation ignores duplicate values.

```python
def insertBST(root, val):
    if not root:
        return TreeNode(val)

    if val < root.val:
        root.left = insertBST(root.left, val)

    elif val > root.val:
        root.right = insertBST(root.right, val)

    return root
```

### Example

```text
Original Tree:

              5
            /   \
           3     7
          / \
         2   4

Insert = 6
```

```text
6 > 5 → Move Right
6 < 7 → Move Left
Empty position found → Insert 6
```

```text
Updated Tree:

              5
            /   \
           3     7
          / \   /
         2   4 6
```

**Time Complexity:** O(h)

**Auxiliary Space:** O(h)

---

### 4.9 Deletion in a BST

BST deletion has three possible cases.

| Case | Operation |
|---|---|
| Node has no children | Remove the node |
| Node has one child | Replace the node with its child |
| Node has two children | Replace with inorder successor or predecessor and remove the original replacement node |

### Inorder Successor

The smallest value greater than the current node.

When the right subtree exists, the successor is its leftmost node.

### Inorder Predecessor

The largest value smaller than the current node.

When the left subtree exists, the predecessor is its rightmost node.

### Example

```text
              5
            /   \
           3     7
          / \   / \
         2   4 6   8
```

```text
Inorder = [2,3,4,5,6,7,8]

Current Node = 5

Successor   = 6
Predecessor = 4
```

### Deletion Template

```python
def deleteNode(root, key):
    if not root:
        return None

    if key < root.val:
        root.left = deleteNode(root.left, key)

    elif key > root.val:
        root.right = deleteNode(root.right, key)

    else:
        if not root.left:
            return root.right

        if not root.right:
            return root.left

        # Find inorder successor
        successor = root.right

        while successor.left:
            successor = successor.left

        root.val = successor.val

        root.right = deleteNode(root.right, successor.val)

    return root
```

**Time Complexity:** O(h)

**Auxiliary Space:** O(h)

---

## 5. Python Implementation and Important Concepts

### 5.1 TreeNode Definition

```python
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
```

### 5.2 Initializing Boundaries

```python
lower = float("-inf")
upper = float("inf")
```

Using infinity allows every valid integer node value to satisfy the initial boundaries.

### 5.3 Chained Comparisons

```python
if not lower < node.val < upper:
    return False
```

Equivalent to:

```python
if node.val <= lower or node.val >= upper:
    return False
```

### 5.4 Short-Circuit Evaluation

```python
return (
    dfs(node.left, lower, node.val)
    and dfs(node.right, node.val, upper)
)
```

If the left subtree returns False, Python immediately returns False without evaluating the right subtree.

### 5.5 Maintaining a Shared Counter

```python
count = 0

def dfs(node):
    nonlocal count

    if not node:
        return

    count += 1
```

`nonlocal` allows all recursive calls to update the same variable defined in the enclosing function.

### 5.6 Checking Against None

```python
if left is not None:
    return left
```

Avoid relying on truthiness when the answer can be zero.

| Value | `if value` | `if value is not None` |
|---|---|---|
| None | False | False |
| 0 | False | True |
| 1 | True | True |
| -5 | True | True |

### 5.7 Propagating Recursive Results

```python
left = dfs(node.left)

if left is not None:
    return left
```

When a recursive call finds an answer, all previous recursive calls must propagate it upwards.

### 5.8 Returning the Right Subtree Result

```python
return dfs(node.right)
```

Calling a recursive function without returning or storing its result discards that result.

### 5.9 Recursive vs Iterative Inorder

| Recursive Approach | Iterative Approach |
|---|---|
| Implicit recursion stack | Explicit stack |
| Recursive calls | While loops |
| Shared counter using `nonlocal` | Local counter |
| Early return propagation | Direct return |
| Can encounter recursion depth limits | Avoids recursion depth limits |
| O(h) auxiliary space | O(h) auxiliary space |

---

## 6. Problems Practiced

# 6.1 LC 98 – Validate Binary Search Tree

**Problem:** [LeetCode 98](https://leetcode.com/problems/validate-binary-search-tree/)

**Difficulty:** Medium

**Pattern:** BST + Top-Down DFS + Boundaries

### Problem Statement

Given the root of a binary tree, determine whether it is a valid Binary Search Tree.

A valid BST must satisfy the following conditions.

- All values in the left subtree must be strictly smaller than the current node.
- All values in the right subtree must be strictly greater than the current node.
- Both subtrees must independently satisfy the BST property.

### Example 1

```text
Input: root = [2,1,3]

              2
            /   \
           1     3

Output: True
```

### Example 2

```text
Input: root = [5,1,4,null,null,3,6]

              5
            /   \
           1     4
                / \
               3   6

Output: False
```

Node 4 belongs to the right subtree of node 5 and must be greater than 5.

### Example 3 – Important Interview Test Case

```text
Input: root = [10,5,15,null,null,6,20]

              10
             /  \
            5    15
                /  \
               6    20

Output: False
```

| Parent | Child | Comparison | Valid |
|---:|---:|---|---|
| 10 | 5 | 5 < 10 | Yes |
| 10 | 15 | 15 > 10 | Yes |
| 15 | 6 | 6 < 15 | Yes |
| 15 | 20 | 20 > 15 | Yes |

Every immediate parent-child relationship satisfies the ordering property.

However, node 6 belongs to the right subtree of node 10.

Therefore, its valid range is:

```text
10 < node.val < 15
```

```text
10 < 6 < 15 → False
```

Checking only immediate children is insufficient.

---

### Approach 1 – Brute Force Using Inorder Traversal + Array

#### Intuition

Inorder traversal of a valid BST produces a strictly increasing sequence.

We can collect every value and verify that each element is greater than the previous element.

#### Algorithm

1. Initialize an empty array.
2. Perform inorder traversal.
3. Store every node's value in the array.
4. Traverse the array starting from the second element.
5. Return False if any value is smaller than or equal to its previous value.
6. Return True if all comparisons are valid.

#### Important Formula

```python
if inorder[i] <= inorder[i - 1]:
    return False
```

#### Code

```python
class Solution:
    def isValidBST(self, root: TreeNode | None) -> bool:
        inorder = []

        def dfs(node):
            if not node:
                return

            dfs(node.left)
            inorder.append(node.val)
            dfs(node.right)

        dfs(root)

        for i in range(1, len(inorder)):
            if inorder[i] <= inorder[i - 1]:
                return False

        return True
```

#### Dry Run

```text
Input: root = [10,5,15,null,null,6,20]

              10
             /  \
            5    15
                /  \
               6    20
```

**Inorder Traversal**

```text
[5,10,6,15,20]
```

| Index | Previous | Current | Condition | Result |
|---|---:|---:|---|---|
| 1 | 5 | 10 | 10 > 5 | Valid |
| 2 | 10 | 6 | 6 > 10 | Invalid |

```text
Output: False
```

#### Complexity

- **Time Complexity:** O(n)
- **Auxiliary Space:** O(n)
- **Recursion Stack:** O(h)

**Bottleneck:** Additional storage for the entire inorder traversal.

---

### Approach 2 – Optimized Inorder Using Previous Value

#### Intuition

We only need the previously visited value to check whether the current value is strictly greater.

Storing the complete inorder array is unnecessary.

#### Algorithm

1. Initialize the previous value to negative infinity.
2. Recursively validate the left subtree.
3. Compare the current node with the previously visited value.
4. Return False if the current value is smaller than or equal to the previous value.
5. Update the previous value.
6. Recursively validate the right subtree.

#### Code

```python
class Solution:
    def isValidBST(self, root: TreeNode | None) -> bool:
        prev = float("-inf")

        def dfs(node):
            nonlocal prev

            if not node:
                return True

            if not dfs(node.left):
                return False

            # Inorder values must be strictly increasing
            if node.val <= prev:
                return False

            prev = node.val

            return dfs(node.right)

        return dfs(root)
```

#### Dry Run

```text
Input: root = [10,5,15,null,null,6,20]

Initially:
prev = -inf
```

| Current Node | Previous Value | Condition | Updated Previous |
|---:|---:|---|---|
| 5 | -∞ | 5 > -∞ | 5 |
| 10 | 5 | 10 > 5 | 10 |
| 6 | 10 | 6 > 10 | Invalid |

The traversal stops immediately after discovering the violation.

```text
Output: False
```

#### Complexity

- **Time Complexity:** O(n)
- **Auxiliary Space:** O(h)

---

### Approach 3 – Optimal DFS With Lower and Upper Boundaries

#### Intuition

Every node must satisfy the valid range inherited from its ancestors.

While moving towards the left subtree, the current node becomes the new upper boundary.

While moving towards the right subtree, the current node becomes the new lower boundary.

This is a Top-Down DFS approach because information is passed from the parent to its children.

#### Algorithm

1. Initialize the lower boundary to negative infinity.
2. Initialize the upper boundary to positive infinity.
3. Return True if the current node is None.
4. Return False if the current value violates either boundary.
5. Recursively validate the left subtree with the updated upper boundary.
6. Recursively validate the right subtree with the updated lower boundary.
7. Return True only when both subtrees are valid.

#### Important Formulas

```text
Initial Boundaries:
(-∞, +∞)

Current Node:
lower < node.val < upper

Left Subtree:
(lower, node.val)

Right Subtree:
(node.val, upper)
```

#### Optimal Code

```python
class Solution:
    def isValidBST(self, root: TreeNode | None) -> bool:

        def dfs(node, lower, upper):
            if not node:
                return True

            # Validate inherited ancestor boundaries
            if not lower < node.val < upper:
                return False

            return (
                dfs(node.left, lower, node.val)
                and dfs(node.right, node.val, upper)
            )

        return dfs(root, float("-inf"), float("inf"))
```

#### Dry Run 1 – Valid BST

```text
Input: root = [2,1,3]

              2
            /   \
           1     3
```

### Recursive Call Flow

```text
dfs(2, -inf, inf)

    -inf < 2 < inf → True

    dfs(1, -inf, 2)

        -inf < 1 < 2 → True

        dfs(None, -inf, 1) → True
        dfs(None, 1, 2)    → True

        return True and True
        return True

    dfs(3, 2, inf)

        2 < 3 < inf → True

        dfs(None, 2, 3)   → True
        dfs(None, 3, inf) → True

        return True and True
        return True

    return True and True
    return True
```

| Node | Lower | Upper | Validation | Result |
|---:|---:|---:|---|---|
| 2 | -∞ | +∞ | -∞ < 2 < +∞ | True |
| 1 | -∞ | 2 | -∞ < 1 < 2 | True |
| 3 | 2 | +∞ | 2 < 3 < +∞ | True |

```text
Output: True
```

#### Dry Run 2 – Invalid BST

```text
Input: root = [10,5,15,null,null,6,20]

                10
               /  \
              5    15
                  /  \
                 6    20
```

### Boundary Propagation

```text
                  10 (-∞, +∞)
                 /            \
          5 (-∞, 10)       15 (10, +∞)
                           /          \
                     6 (10, 15)     20 (15, +∞)
```

### Recursive Call Flow

```text
dfs(10, -inf, inf)

    -inf < 10 < inf → True

    dfs(5, -inf, 10)

        -inf < 5 < 10 → True

        dfs(None, -inf, 5) → True
        dfs(None, 5, 10)   → True

        return True

    dfs(15, 10, inf)

        10 < 15 < inf → True

        dfs(6, 10, 15)

            10 < 6 < 15 → False
            return False

        Right subtree skipped due to AND short-circuit.

        return False

    return True and False

    return False
```

| Node | Lower | Upper | Validation | Result |
|---:|---:|---:|---|---|
| 10 | -∞ | +∞ | -∞ < 10 < +∞ | True |
| 5 | -∞ | 10 | -∞ < 5 < 10 | True |
| 15 | 10 | +∞ | 10 < 15 < +∞ | True |
| 6 | 10 | 15 | 10 < 6 < 15 | False |
| 20 | 15 | +∞ | Skipped | — |

```text
Output: False
```

#### Dry Run 3 – Duplicate Values

```text
Input: root = [2,2,3]

             2
            / \
           2   3
```

```text
dfs(2, -inf, inf)

    -inf < 2 < inf → True

    dfs(2, -inf, 2)

        -inf < 2 < 2 → False

    return False
```

```text
Output: False
```

### Why Return True for an Empty Node?

An empty subtree contains no node that can violate the BST property.

Therefore, an empty subtree is valid.

### Why Use AND Instead of OR?

Both subtrees must independently satisfy the BST property.

| Left Subtree | Right Subtree | Valid BST |
|---|---|---|
| True | True | True |
| True | False | False |
| False | True | False |
| False | False | False |

### Complexity Comparison

| Approach | Time | Auxiliary Space |
|---|---|---|
| Inorder + Array | O(n) | O(n) |
| Inorder + Previous Value | O(n) | O(h) |
| DFS + Boundaries | O(n) | O(h) |
| DFS on Balanced Tree | O(n) | O(log n) |
| DFS on Skewed Tree | O(n) | O(n) |

### Edge Cases

| Input | Output | Reason |
|---|---|---|
| `[1]` | True | Single node |
| `[2,1,3]` | True | Valid BST |
| `[2,2,3]` | False | Duplicate value |
| `[-2,-3,-1]` | True | Valid negative values |
| `[3,2,null,1]` | True | Left-skewed BST |
| `[1,null,2,null,3]` | True | Right-skewed BST |
| `[5,1,4,null,null,3,6]` | False | Right subtree violation |
| `[10,5,15,null,null,6,20]` | False | Ancestor boundary violation |
| `[2147483647]` | True | Maximum allowed integer |
| `[-2147483648]` | True | Minimum allowed integer |

### Key Takeaways

- Checking only immediate children is insufficient.
- Every node must satisfy all inherited ancestor boundaries.
- Strict comparisons prevent duplicate values.
- Empty subtrees are valid BSTs.
- AND ensures both subtrees are valid.
- Short-circuit evaluation avoids unnecessary traversal.
- Passing boundaries from parent to children indicates Top-Down DFS.
- Inorder traversal provides an alternative validation approach.

### Memory Trick

```text
Going Left  → Update Upper Boundary.
Going Right → Update Lower Boundary.

Empty Node     → True.
Boundary Issue → False.
Both Valid     → AND.
```

---

# 6.2 LC 230 – Kth Smallest Element in a BST

**Problem:** [LeetCode 230](https://leetcode.com/problems/kth-smallest-element-in-a-bst/)

**Difficulty:** Medium

**Pattern:** BST + Inorder Traversal + Early Termination

### Problem Statement

Given the root of a Binary Search Tree and an integer `k`, return the kth smallest value among all nodes.

The value of `k` is 1-indexed.

### Example 1

```text
Input: root = [3,1,4,null,2], k = 1

              3
            /   \
           1     4
            \
             2

Inorder = [1,2,3,4]

Output: 1
```

### Example 2

```text
Input: root = [5,3,6,2,4,null,null,1], k = 3

               5
             /   \
            3     6
           / \
          2   4
         /
        1

Inorder = [1,2,3,4,5,6]

Output: 3
```

| Position | Value |
|---|---:|
| 1st smallest | 1 |
| 2nd smallest | 2 |
| 3rd smallest | 3 |
| 4th smallest | 4 |
| 5th smallest | 5 |
| 6th smallest | 6 |

### Important Observation

Inorder traversal of a BST produces values in ascending order.

Therefore, the kth node processed during inorder traversal is the kth smallest element.

---

### Approach 1 – Brute Force Using Inorder Traversal + Array

#### Algorithm

1. Initialize an empty array.
2. Perform inorder traversal.
3. Store all node values in the array.
4. Since the values are sorted, return the element at index `k - 1`.

#### Important Formula

```python
return arr[k - 1]
```

#### Code

```python
class Solution:
    def kthSmallest(self, root: TreeNode | None, k: int) -> int:
        arr = []

        def dfs(node):
            if not node:
                return

            dfs(node.left)
            arr.append(node.val)
            dfs(node.right)

        dfs(root)

        return arr[k - 1]
```

#### Dry Run

```text
Input: root = [5,3,6,2,4,null,null,1]
k = 3

               5
             /   \
            3     6
           / \
          2   4
         /
        1
```

| Step | Current Node | Array |
|---|---:|---|
| 1 | 1 | [1] |
| 2 | 2 | [1, 2] |
| 3 | 3 | [1, 2, 3] |
| 4 | 4 | [1, 2, 3, 4] |
| 5 | 5 | [1, 2, 3, 4, 5] |
| 6 | 6 | [1, 2, 3, 4, 5, 6] |

```text
arr = [1,2,3,4,5,6]

k = 3

arr[k - 1] = arr[2] = 3

Output: 3
```

#### Complexity

- **Time Complexity:** O(n)
- **Auxiliary Space:** O(n)
- **Recursion Stack:** O(h)

**Bottleneck:** Traversing the entire tree and storing every value, even when the kth smallest element can be found early.

---

### Approach 2 – Optimal Recursive Inorder Traversal

#### Intuition

We only need to know how many nodes have been processed in ascending order.

Maintain a shared counter and stop traversal immediately when the counter reaches `k`.

#### Algorithm

1. Initialize a shared counter to zero.
2. Define a recursive helper function.
3. Return None when the current node is empty.
4. Recursively traverse the left subtree.
5. If the left subtree already found the answer, return it immediately.
6. Increment the counter and check whether it equals `k`.
7. Otherwise, recursively traverse the right subtree and return its result.

### Important Conditions

```python
if left is not None:
    return left
```

```python
count += 1

if count == k:
    return node.val
```

### Optimal Recursive Code

```python
class Solution:
    def kthSmallest(self, root: TreeNode | None, k: int) -> int:
        count = 0

        def dfs(node):
            nonlocal count

            if not node:
                return None

            left = dfs(node.left)

            # Propagate the answer if already found
            if left is not None:
                return left

            count += 1

            if count == k:
                return node.val

            return dfs(node.right)

        return dfs(root)
```

### Dry Run 1 – Answer in Left Subtree

```text
Input: root = [5,3,6,2,4,null,null,1]
k = 3

               5
             /   \
            3     6
           / \
          2   4
         /
        1

Initially:
count = 0
```

### Step-by-Step Recursive Execution

#### Step 1 – dfs(5)

```text
left = dfs(3)

Pause dfs(5).

Stack = [5]
```

#### Step 2 – dfs(3)

```text
left = dfs(2)

Pause dfs(3).

Stack = [5,3]
```

#### Step 3 – dfs(2)

```text
left = dfs(1)

Pause dfs(2).

Stack = [5,3,2]
```

#### Step 4 – dfs(1)

```text
left = dfs(None)
left = None

count = 1

count == 3 → False

return dfs(None)
return None
```

#### Step 5 – Resume dfs(2)

```text
left = None

count = 2

count == 3 → False

return dfs(None)
return None
```

#### Step 6 – Resume dfs(3)

```text
left = None

count = 3

count == 3 → True

return 3
```

#### Step 7 – Resume dfs(5)

```text
left = 3

left is not None → True

return 3
```

### Complete Recursive Call Flow

```text
dfs(5)
    left = dfs(3)
        left = dfs(2)
            left = dfs(1)
                dfs(None) → None

                count = 1
                count != 3

                return dfs(None) → None

            left = None
            count = 2
            count != 3

            return dfs(None) → None

        left = None
        count = 3
        count == k

        return 3

    left = 3
    left is not None

    return 3
```

### Iteration Table

| Node | Count | Count == k | Action |
|---:|---:|---|---|
| 1 | 1 | False | Continue |
| 2 | 2 | False | Continue |
| 3 | 3 | True | Return 3 |
| 4 | — | — | Skipped |
| 5 | — | — | Propagate answer |
| 6 | — | — | Skipped |

### Recursion Stack

| Step | Operation | Stack |
|---|---|---|
| 1 | Call dfs(5) | [5] |
| 2 | Call dfs(3) | [5, 3] |
| 3 | Call dfs(2) | [5, 3, 2] |
| 4 | Call dfs(1) | [5, 3, 2, 1] |
| 5 | Return None from 1 | [5, 3, 2] |
| 6 | Return None from 2 | [5, 3] |
| 7 | Return 3 from 3 | [5] |
| 8 | Return 3 from 5 | [] |

```text
Output: 3
```

Nodes 4 and 6 are never visited. Node 5 is entered but never counted.

---

### Dry Run 2 – Answer in Right Subtree

```text
Input: root = [3,1,4,null,2]
k = 4

              3
            /   \
           1     4
            \
             2
```

```text
dfs(3)
    left = dfs(1)

        dfs(None) → None

        count = 1

        return dfs(2)
            dfs(None) → None

            count = 2

            return dfs(None) → None

    left = None

    count = 3

    return dfs(4)
        dfs(None) → None

        count = 4
        count == k

        return 4
```

| Node | Count | Action |
|---:|---:|---|
| 1 | 1 | Continue |
| 2 | 2 | Continue |
| 3 | 3 | Continue |
| 4 | 4 | Return 4 |

```text
Output: 4
```

### Why Do We Need `return dfs(node.right)`?

```python
# Incorrect
dfs(node.right)
```

```python
# Correct
return dfs(node.right)
```

If the answer is found inside the right subtree, the result must be returned to the previous recursive call.

Otherwise, the current function implicitly returns None.

### Why Do We Need `left is not None`?

Consider the following example.

```text
Input: root = [1,0,2]
k = 1

              1
            /   \
           0     2

Expected Output: 0
```

The left subtree returns zero.

```python
# Incorrect
if left:
    return left
```

Python evaluates zero as False, so the answer would be ignored.

```python
# Correct
if left is not None:
    return left
```

This correctly distinguishes a valid zero from a missing result.

### Why Do We Need `nonlocal count`?

Every recursive function call must update the same counter.

```python
count = 0

def dfs(node):
    nonlocal count
```

Without `nonlocal`, assigning to `count` inside the nested function makes it a local variable and can result in an `UnboundLocalError`.

### Why Is the Time Complexity O(h + k)?

- Reaching the leftmost node initially requires at most O(h) operations.
- Processing the first k nodes requires O(k) amortized work.
- At most O(h) additional ancestors can remain on the recursion stack.

```text
Time Complexity = O(h + k)

Balanced BST = O(log n + k)
Worst Case   = O(n)
```

### Recursive Complexity

- **Time Complexity:** O(h + k)
- **Auxiliary Space:** O(h)
- **Balanced Tree Space:** O(log n)
- **Skewed Tree Space:** O(n)

---

### Approach 3 – Optimal Iterative Inorder Traversal Using Stack

#### Intuition

Recursive inorder traversal uses the implicit function call stack.

We can perform the same traversal using an explicit stack and directly return the kth processed node.

This avoids:

- Recursion depth limitations.
- A nested helper function.
- A shared counter using `nonlocal`.
- Propagating recursive return values.

### Algorithm

1. Initialize an empty stack and set the current node to the root.
2. Continue while the current node exists or the stack is non-empty.
3. Keep moving left while pushing nodes onto the stack.
4. Pop the top node when the leftmost position is reached.
5. Decrement `k` because the next smallest element has been processed.
6. If `k` becomes zero, return the popped node's value.
7. Otherwise, move towards the right subtree and repeat.

### Important Formula

```python
k -= 1

if k == 0:
    return curr.val
```

### Optimal Iterative Code

```python
class Solution:
    def kthSmallest(self, root: TreeNode | None, k: int) -> int:
        stack = []
        curr = root

        while curr or stack:

            # Reach the leftmost node
            while curr:
                stack.append(curr)
                curr = curr.left

            curr = stack.pop()

            k -= 1

            if k == 0:
                return curr.val

            curr = curr.right
```

LeetCode guarantees that `k` is valid, so the answer will be found before traversal finishes.

### Dry Run 1 – Answer Found Early

```text
Input: root = [5,3,6,2,4,null,null,1]
k = 3

               5
             /   \
            3     6
           / \
          2   4
         /
        1

Initially:

stack = []
curr = 5
k = 3
```

### Step 1 – Move Towards the Leftmost Node

```text
Push 5

stack = [5]
curr = 3

Push 3

stack = [5,3]
curr = 2

Push 2

stack = [5,3,2]
curr = 1

Push 1

stack = [5,3,2,1]
curr = None
```

### Step 2 – Process Node 1

```text
curr = stack.pop()

curr = 1
stack = [5,3,2]

k = 3 - 1 = 2

k == 0 → False

curr = curr.right
curr = None
```

### Step 3 – Process Node 2

```text
curr = stack.pop()

curr = 2
stack = [5,3]

k = 2 - 1 = 1

k == 0 → False

curr = curr.right
curr = None
```

### Step 4 – Process Node 3

```text
curr = stack.pop()

curr = 3
stack = [5]

k = 1 - 1 = 0

k == 0 → True

return 3
```

### Complete Iterative Dry Run Table

| Step | Operation | Stack | Current Node After Step | Remaining k |
|---|---|---|---|---:|
| 1 | Push 5 | [5] | 3 | 3 |
| 2 | Push 3 | [5, 3] | 2 | 3 |
| 3 | Push 2 | [5, 3, 2] | 1 | 3 |
| 4 | Push 1 | [5, 3, 2, 1] | None | 3 |
| 5 | Pop 1 | [5, 3, 2] | None | 2 |
| 6 | Pop 2 | [5, 3] | None | 1 |
| 7 | Pop 3 | [5] | 3 | 0 |

```text
Output: 3
```

### Dry Run 2 – Exploring Right Subtrees

```text
Input: root = [5,3,6,2,4,null,null,1]
k = 5

               5
             /   \
            3     6
           / \
          2   4
         /
        1
```

| Step | Operation | Stack | Current Node After Step | Remaining k |
|---|---|---|---|---:|
| 1 | Push 5 | [5] | 3 | 5 |
| 2 | Push 3 | [5, 3] | 2 | 5 |
| 3 | Push 2 | [5, 3, 2] | 1 | 5 |
| 4 | Push 1 | [5, 3, 2, 1] | None | 5 |
| 5 | Pop 1 | [5, 3, 2] | None | 4 |
| 6 | Pop 2 | [5, 3] | None | 3 |
| 7 | Pop 3 | [5] | 4 | 2 |
| 8 | Push 4 | [5, 4] | None | 2 |
| 9 | Pop 4 | [5] | None | 1 |
| 10 | Pop 5 | [] | 5 | 0 |

```text
Output: 5
```

### Why Do We Push All Left Nodes First?

The smallest value in any BST subtree is its leftmost node.

By repeatedly pushing left children, the smallest unprocessed node becomes available at the top of the stack.

### Why Do We Move Right After Popping?

Inorder traversal follows:

```text
Left → Root → Right
```

Once the current node is popped:

- Its left subtree has already been processed.
- The current node is processed.
- Its right subtree must be explored next.

### Why Use `while curr or stack`?

Consider a situation where:

```text
curr = None
stack = [5,3,2]
```

Although the current node is empty, the stack still contains nodes waiting to be processed.

Using OR ensures the traversal continues.

### Why Decrement k Instead of Maintaining a Counter?

Both approaches are equivalent.

```python
count += 1

if count == k:
    return curr.val
```

```python
k -= 1

if k == 0:
    return curr.val
```

Decrementing `k` directly removes the need for an additional counter variable.

### Iterative Complexity

- **Time Complexity:** O(h + k)
- **Auxiliary Space:** O(h)
- **Balanced Tree Time:** O(log n + k)
- **Worst-Case Time:** O(n)

---

### Recursive vs Iterative Comparison

| Property | Recursive DFS | Iterative DFS |
|---|---|---|
| Traversal | Inorder | Inorder |
| Stack | Implicit | Explicit |
| Counter | `nonlocal count` | Decrement k |
| Left traversal | Recursive call | Inner while loop |
| Current node processing | After left call | After stack pop |
| Right traversal | Recursive call | Move to right child |
| Termination | Propagate answer upwards | Direct return |
| Time Complexity | O(h + k) | O(h + k) |
| Auxiliary Space | O(h) | O(h) |
| Recursion depth limitation | Yes | No |

### Complete Complexity Comparison

| Approach | Time | Auxiliary Space |
|---|---|---|
| Inorder + Array | O(n) | O(n) |
| Recursive Inorder + Counter | O(h + k) | O(h) |
| Iterative Inorder + Stack | O(h + k) | O(h) |

### Edge Cases

| Input | k | Output |
|---|---:|---:|
| `[1]` | 1 | 1 |
| `[3,1,4,null,2]` | 1 | 1 |
| `[3,1,4,null,2]` | 4 | 4 |
| `[1,0,2]` | 1 | 0 |
| `[3,2,null,1]` | 2 | 2 |
| `[1,null,2,null,3]` | 3 | 3 |
| `[5,3,6,2,4,null,null,1]` | 3 | 3 |

### Key Takeaways

- Kth smallest immediately suggests inorder traversal.
- Kth largest immediately suggests reverse inorder traversal.
- Increment the counter only after completing the left subtree.
- Stop traversal immediately when the answer is found.
- Use `is not None` because zero is a valid answer.
- Always propagate recursive return values.
- Iterative inorder traversal requires an explicit stack.
- The iterative approach is particularly useful for deep, skewed trees.

### Memory Trick

```text
Recursive Inorder:

Left  → Explore smaller elements.
Root  → Increment count and check k.
Right → Explore larger elements.

Iterative Inorder:

Push Left → Pop → Decrement k → Move Right.
```

---

## 7. Important Python Tricks

### 7.1 Chained Comparisons

```python
lower < node.val < upper
```

Equivalent to:

```python
lower < node.val and node.val < upper
```

### 7.2 Boundary Validation

```python
if not lower < node.val < upper:
    return False
```

### 7.3 Positive and Negative Infinity

```python
lower = float("-inf")
upper = float("inf")
```

Useful when valid node values can include minimum and maximum integer limits.

### 7.4 Shared Counter Using `nonlocal`

```python
count = 0

def dfs(node):
    nonlocal count
    count += 1
```

### 7.5 Explicit None Checks

```python
if result is not None:
    return result
```

Use this when zero is a valid result.

### 7.6 Short-Circuit Evaluation

```python
return dfs(node.left) and dfs(node.right)
```

The right function is evaluated only when the left function returns a truthy result.

### 7.7 Stack Operations

```python
stack = []

stack.append(node)
node = stack.pop()
```

| Operation | Time Complexity |
|---|---|
| `append()` | O(1) amortized |
| `pop()` | O(1) amortized |
| `stack[-1]` | O(1) |
| `len(stack)` | O(1) |

### 7.8 Recursive Early Termination

```python
left = dfs(node.left)

if left is not None:
    return left
```

Prevents unnecessary traversal after finding the required answer.

### 7.9 Iterative Early Termination

```python
k -= 1

if k == 0:
    return curr.val
```

### 7.10 Avoid Recursion Depth Issues

A highly skewed BST can have a height proportional to the number of nodes.

Python's recursion limit may be reached for sufficiently deep trees.

An iterative stack-based traversal avoids this limitation.

---

## 8. Common Mistakes

### Mistake 1 – Checking Only Immediate Children

```python
# Incorrect
if node.left and node.left.val >= node.val:
    return False

if node.right and node.right.val <= node.val:
    return False
```

This misses violations involving ancestors.

```python
# Correct
if not lower < node.val < upper:
    return False
```

---

### Mistake 2 – Using Non-Strict Comparisons

```python
# Incorrect
lower <= node.val <= upper
```

```python
# Correct
lower < node.val < upper
```

LC 98 does not allow duplicate values.

---

### Mistake 3 – Losing Ancestor Boundaries

```python
# Incorrect
dfs(node.left, float("-inf"), node.val)
dfs(node.right, node.val, float("inf"))
```

Resetting boundaries loses restrictions inherited from previous ancestors.

```python
# Correct
dfs(node.left, lower, node.val)
dfs(node.right, node.val, upper)
```

---

### Mistake 4 – Updating the Wrong Boundary

```python
# Incorrect
dfs(node.left, node.val, upper)
dfs(node.right, lower, node.val)
```

```python
# Correct
dfs(node.left, lower, node.val)
dfs(node.right, node.val, upper)
```

---

### Mistake 5 – Returning False for an Empty Subtree

```python
# Incorrect for BST validation
if not node:
    return False
```

```python
# Correct
if not node:
    return True
```

An empty subtree cannot violate the BST property.

---

### Mistake 6 – Combining Subtrees Using OR

```python
# Incorrect
return dfs(node.left, lower, node.val) or dfs(
    node.right, node.val, upper
)
```

```python
# Correct
return dfs(node.left, lower, node.val) and dfs(
    node.right, node.val, upper
)
```

Both subtrees must be valid.

---

### Mistake 7 – Using the Wrong Array Index

```python
# Incorrect
return arr[k]
```

```python
# Correct
return arr[k - 1]
```

The problem uses 1-based ranking, while Python arrays use zero-based indexing.

---

### Mistake 8 – Incrementing Count Before Left Traversal

```python
# Incorrect
count += 1
dfs(node.left)
```

```python
# Correct
dfs(node.left)
count += 1
```

The counter must represent inorder processing order.

---

### Mistake 9 – Incorrect Left Subtree Result Condition

```python
# Incorrect
left = dfs(node.left)

if not left:
    return node.val
```

```python
# Correct
left = dfs(node.left)

if left is not None:
    return left
```

A missing result means traversal should continue.

---

### Mistake 10 – Using Truthiness When Zero Is Valid

```python
# Incorrect
if left:
    return left
```

```python
# Correct
if left is not None:
    return left
```

Zero is a valid answer in LC 230.

---

### Mistake 11 – Missing Return During Recursion

```python
# Incorrect
dfs(node.right)
```

```python
# Correct
return dfs(node.right)
```

The answer must propagate back to the original function call.

---

### Mistake 12 – Incorrect Iterative Loop Condition

```python
# Incorrect
while curr and stack:
```

```python
# Correct
while curr or stack:
```

The traversal must continue while either the current node or the stack contains remaining work.

---

### Mistake 13 – Forgetting to Move Right

```python
curr = stack.pop()
k -= 1

if k == 0:
    return curr.val

curr = curr.right
```

After processing a node, its right subtree must be explored.

---

### Mistake 14 – Assuming Every BST Operation Takes O(log n)

```text
Balanced BST → O(log n)
Skewed BST   → O(n)
```

Searching, insertion and deletion depend on the tree height.

---

## 9. Important Edge Cases

| Edge Case | What to Verify |
|---|---|
| Empty subtree | Correct recursive base case |
| Single node | Valid BST and correct kth element |
| Left-skewed BST | Recursion depth and left traversal |
| Right-skewed BST | Right subtree result propagation |
| Duplicate values | Strict boundary validation |
| Negative values | Correct comparisons |
| Zero as an answer | Explicit None checks |
| Maximum integer | Infinity boundaries |
| Minimum integer | Infinity boundaries |
| Invalid descendant | Preserve ancestor restrictions |
| k = 1 | Return the minimum element |
| k = n | Return the maximum element |
| Deeply skewed BST | Consider iterative traversal |
| Answer in left subtree | Early termination |
| Answer in right subtree | Return recursive result |

### Important Invalid BST Examples

```text
Example 1:

          5
         / \
        1   4

Invalid because 4 < 5.
```

```text
Example 2:

          10
         /  \
        5    15
            /  \
           6    20

Invalid because 6 belongs to the right subtree of 10.
```

```text
Example 3:

          8
         / \
        4   12
       / \
      2   6
           \
            9

Invalid because 9 belongs to the left subtree of 8.
```

```text
Example 4:

          5
         / \
        5   7

Invalid because duplicate values are disallowed.
```

---

## 10. Time and Space Complexity

### BST Operations Complexity

| Operation | Balanced BST | Skewed BST |
|---|---|---|
| Search | O(log n) | O(n) |
| Insert | O(log n) | O(n) |
| Delete | O(log n) | O(n) |
| Find Minimum | O(log n) worst case | O(n) worst case |
| Find Maximum | O(log n) worst case | O(n) worst case |
| Full Inorder Traversal | O(n) | O(n) |
| Validate BST | O(n) | O(n) |
| Kth Smallest with Early Termination | O(log n + k) | O(n) worst case |

### Problems Complexity Summary

| LC | Approach | Time | Auxiliary Space |
|---|---|---|---|
| 98 | Inorder + Array | O(n) | O(n) |
| 98 | Inorder + Previous Value | O(n) | O(h) |
| 98 | DFS + Boundaries | O(n) | O(h) |
| 230 | Inorder + Array | O(n) | O(n) |
| 230 | Recursive Inorder + Counter | O(h + k) | O(h) |
| 230 | Iterative Inorder + Stack | O(h + k) | O(h) |

### Why Does BST Validation Take O(n)?

To guarantee that the entire tree is valid, every node may need to be checked.

The BST property cannot be assumed before validation.

```text
Number of nodes = n
Work per node = O(1)

Total Time = O(n)
```

### Why Does Kth Smallest Take O(h + k)?

The traversal initially requires reaching the leftmost node.

```text
Initial descent = O(h)
Processing k elements = O(k) amortized

Total = O(h + k)
```

### Why Does Iterative Inorder Take O(h) Auxiliary Space?

The stack contains ancestors waiting to be processed.

The maximum number of such ancestors is bounded by the height of the tree.

```text
Balanced BST → O(log n)
Skewed BST   → O(n)
```

---

## 11. Important Formulas and Cheat Sheet

### BST Ordering Property

```text
All Left Values < Root < All Right Values
```

### BST Search

```python
if target < node.val:
    node = node.left

elif target > node.val:
    node = node.right

else:
    return node
```

### Minimum and Maximum

```python
# Minimum
while node.left:
    node = node.left
```

```python
# Maximum
while node.right:
    node = node.right
```

### BST Validation

```python
lower = float("-inf")
upper = float("inf")
```

```python
if not lower < node.val < upper:
    return False
```

```python
# Left subtree
dfs(node.left, lower, node.val)

# Right subtree
dfs(node.right, node.val, upper)
```

### Inorder Validation

```python
if node.val <= prev:
    return False

prev = node.val
```

### Kth Smallest

```text
Left → Root → Right
```

```python
count += 1

if count == k:
    return node.val
```

### Kth Largest

```text
Right → Root → Left
```

```python
count += 1

if count == k:
    return node.val
```

### Recursive Early Termination

```python
left = dfs(node.left)

if left is not None:
    return left
```

### Iterative Inorder Template

```python
stack = []
curr = root

while curr or stack:
    while curr:
        stack.append(curr)
        curr = curr.left

    curr = stack.pop()

    # Process current node

    curr = curr.right
```

### BST Quick Reference

| Requirement | Formula / Technique |
|---|---|
| Search smaller | Move left |
| Search greater | Move right |
| Minimum | Leftmost node |
| Maximum | Rightmost node |
| Ascending order | Left → Root → Right |
| Descending order | Right → Root → Left |
| Validate current node | `lower < node.val < upper` |
| Move left | `(lower, node.val)` |
| Move right | `(node.val, upper)` |
| Both subtrees valid | `left and right` |
| Kth smallest using array | `arr[k - 1]` |
| Kth largest using ascending array | `arr[-k]` |
| Counter termination | `count == k` |
| Remaining rank termination | `k == 0` |
| Recursive answer found | `result is not None` |
| Iterative traversal condition | `while curr or stack` |

---

## 12. Interview Follow-Up Questions

### Q1. Why does inorder traversal of a BST produce sorted values?

Inorder traversal visits the left subtree, the current node and then the right subtree.

Since all left subtree values are smaller and all right subtree values are greater, this naturally produces ascending order.

### Q2. Can we validate a BST by checking only its immediate children?

No.

A descendant may satisfy its immediate parent's ordering requirement while violating a restriction inherited from an earlier ancestor.

We must maintain valid boundaries or verify the complete inorder ordering.

### Q3. Why do we initialize boundaries using infinity?

Infinity allows every valid integer value to be processed without accidentally excluding minimum or maximum integer values.

### Q4. Why do we use strict comparisons in LC 98?

The problem requires all left subtree values to be strictly smaller and all right subtree values to be strictly greater.

Duplicate values violate this definition.

### Q5. Why is an empty subtree considered valid?

An empty subtree contains no values that can violate the BST property.

Therefore, its validation result is True.

### Q6. Can we validate a BST without storing an inorder array?

Yes.

Maintain only the previously processed value during inorder traversal.

If the current value is smaller than or equal to the previous value, the BST is invalid.

### Q7. Why do we use AND when validating subtrees?

A valid BST requires both subtrees to satisfy the ordering property.

If either subtree is invalid, the entire tree is invalid.

### Q8. Can we find the kth largest element using the same approach?

Yes. Reverse the inorder traversal order.

```text
Kth Smallest → Left → Root → Right

Kth Largest  → Right → Root → Left
```

### Recursive Kth Largest Template

```python
def kthLargest(root, k):
    count = 0

    def dfs(node):
        nonlocal count

        if not node:
            return None

        right = dfs(node.right)

        if right is not None:
            return right

        count += 1

        if count == k:
            return node.val

        return dfs(node.left)

    return dfs(root)
```

### Q9. Why do we use `is not None` instead of checking truthiness?

Zero is a valid answer.

A truthiness check treats zero as False, while an explicit None check correctly identifies whether an answer was found.

### Q10. Why does iterative inorder traversal require two loops?

The inner loop reaches the leftmost unprocessed node.

The outer loop continues processing nodes and exploring right subtrees until traversal is complete.

### Q11. Which approach is preferable for a deeply skewed BST?

Iterative traversal is generally preferable in Python because it avoids recursion depth limitations.

Both approaches require O(h) auxiliary space.

### Q12. Can we perform inorder traversal using O(1) auxiliary space?

Yes. Morris Traversal temporarily creates links between nodes to avoid an explicit stack or recursion.

```text
Time Complexity = O(n)
Auxiliary Space = O(1)
```

Morris Traversal requires careful restoration of all temporary links before returning.

### Q13. What if the BST is frequently modified and we need repeated kth smallest queries?

We can augment every node with the size of its subtree.

```python
class TreeNode:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None
        self.size = 1
```

### Important Formula

```text
Subtree Size = 1 + Left Subtree Size + Right Subtree Size

Current Node Rank = Left Subtree Size + 1
```

### Example

```text
                 5(6)
                /    \
             3(4)    6(1)
             /  \
          2(2)  4(1)
          /
       1(1)
```

The number inside parentheses represents subtree size.

Suppose `k = 3`.

| Current Node | Left Size | Current Rank | Action |
|---:|---:|---:|---|
| 5 | 4 | 5 | Move left |
| 3 | 2 | 3 | Return 3 |

### Search Logic

```python
def kthSmallest(root, k):
    while root:
        leftSize = root.left.size if root.left else 0
        rank = leftSize + 1

        if k == rank:
            return root.val

        if k < rank:
            root = root.left
        else:
            k -= rank
            root = root.right

    return None
```

### Complexity Comparison

| Operation | Normal BST with Inorder | Augmented BST |
|---|---|---|
| Kth smallest query | O(h + k) | O(h) |
| Balanced tree query | O(log n + k) | O(log n) |
| Insert | O(h) | O(h) |
| Delete | O(h) | O(h) |
| Additional metadata | None | Subtree size per node |

Subtree sizes must be updated after every insertion and deletion.

Maintaining a balanced augmented BST provides efficient repeated rank queries.

### Q14. How is LCA in a BST different from LCA in a Binary Tree?

A normal binary tree requires searching both subtrees in the worst case.

A BST allows us to eliminate one subtree using its ordering property.

```python
def lowestCommonAncestor(root, p, q):
    while root:
        if p.val < root.val and q.val < root.val:
            root = root.left

        elif p.val > root.val and q.val > root.val:
            root = root.right

        else:
            return root

    return None
```

Assuming both target nodes exist:

| Target Positions | Action |
|---|---|
| Both smaller than root | Move left |
| Both greater than root | Move right |
| Targets split across subtrees | Return root |
| Current node equals a target | Return root |

**Time Complexity:** O(h)

**Auxiliary Space:** O(1)

---

## 13. Practice Tracker

### Core Problems

- [x] [98. Validate Binary Search Tree](https://leetcode.com/problems/validate-binary-search-tree/) – DFS + Boundaries
- [x] [230. Kth Smallest Element in a BST](https://leetcode.com/problems/kth-smallest-element-in-a-bst/) – Recursive Inorder + Counter

### Alternative Approaches for Revision

- [ ] LC 98 – Inorder traversal using an array.
- [ ] LC 98 – Inorder traversal using the previous value.
- [ ] LC 230 – Inorder traversal using an array.
- [ ] LC 230 – Iterative inorder traversal using an explicit stack.
- [ ] LC 230 – Augmented BST with subtree sizes.
- [ ] Kth largest element using reverse inorder traversal.

### Additional Revision Problems

| LC | Problem | Difficulty | Pattern |
|---|---|---|---|
| 235 | [Lowest Common Ancestor of a Binary Search Tree](https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-search-tree/) | Medium | BST Ordering |
| 173 | [Binary Search Tree Iterator](https://leetcode.com/problems/binary-search-tree-iterator/) | Medium | Iterative Inorder + Stack |
| 701 | [Insert into a Binary Search Tree](https://leetcode.com/problems/insert-into-a-binary-search-tree/) | Medium | BST Insertion |
| 450 | [Delete Node in a BST](https://leetcode.com/problems/delete-node-in-a-bst/) | Medium | BST Deletion |
| 99 | [Recover Binary Search Tree](https://leetcode.com/problems/recover-binary-search-tree/) | Medium | Inorder Violations |
| 1008 | [Construct Binary Search Tree from Preorder Traversal](https://leetcode.com/problems/construct-binary-search-tree-from-preorder-traversal/) | Medium | DFS + Boundaries |
| 1382 | [Balance a Binary Search Tree](https://leetcode.com/problems/balance-a-binary-search-tree/) | Medium | Inorder + Binary Search |
| 669 | [Trim a Binary Search Tree](https://leetcode.com/problems/trim-a-binary-search-tree/) | Medium | DFS + Pruning |
| 1038 | [Binary Search Tree to Greater Sum Tree](https://leetcode.com/problems/binary-search-tree-to-greater-sum-tree/) | Medium | Reverse Inorder |
| 1373 | [Maximum Sum BST in Binary Tree](https://leetcode.com/problems/maximum-sum-bst-in-binary-tree/) | Hard | Postorder DFS + Boundaries |

---

## 14. Quick Revision Before Interviews

### LC 98 – Validate Binary Search Tree

**How to explain the brute-force approach**

> My initial approach would be to perform an inorder traversal and store all the node values in an array. Since inorder traversal of a valid BST produces strictly increasing values, I can traverse the array and verify that every element is greater than its previous element. This takes O(n) time and O(n) space.

**How to explain the optimal approach**

> I would use recursive DFS with lower and upper boundaries. Every node must satisfy the restrictions inherited from its ancestors. When moving left, I update the upper boundary to the current node's value. When moving right, I update the lower boundary. If any node violates its range, I immediately return False. This takes O(n) time and O(h) auxiliary space.

### LC 230 – Kth Smallest Element in a BST

**How to explain the brute-force approach**

> Since inorder traversal of a BST produces sorted values, I can store the entire inorder traversal in an array and return the element at index k minus one. This takes O(n) time and O(n) space.

**How to explain the recursive approach**

> I can optimize the solution by maintaining a counter during inorder traversal. After completing the left subtree, I increment the counter and check whether it equals k. Once I find the kth element, I immediately propagate the answer through the recursive calls. This avoids traversing unnecessary nodes and takes O(h + k) time and O(h) space.

**How to explain the iterative approach**

> I would use an explicit stack to simulate inorder traversal. First, I move towards the leftmost node while pushing every encountered node onto the stack. Then I pop a node, decrement k and check whether it reaches zero. If the answer has not been found, I move to the right subtree and repeat. This takes O(h + k) time and O(h) auxiliary space.

### Quick Comparison

| Problem | Main Observation | Important Condition |
|---|---|---|
| LC 98 | Every node has an inherited valid range | `lower < node.val < upper` |
| LC 98 Alternative | Inorder must be strictly increasing | `node.val > prev` |
| LC 230 Recursive | Count nodes in sorted order | `count == k` |
| LC 230 Iterative | Pop nodes in sorted order | `k == 0` |

### Five Questions Before Solving Any BST Problem

1. Can I eliminate one subtree using the ordering property?
2. Does the problem require ascending or descending values?
3. Can I use inorder traversal instead of sorting?
4. Do I need to maintain ancestor boundaries?
5. Can I terminate traversal before visiting every node?

### Additional Questions for Advanced Problems

- Are duplicate values allowed?
- Is the tree guaranteed to be balanced?
- Will there be repeated queries?
- Will the tree be frequently modified?
- Can subtree metadata improve query performance?
- Can iterative traversal avoid recursion depth limitations?

---

## 15. Final Memory Tricks

### BST Property

```text
Left Subtree < Root < Right Subtree
```

### BST Search

```text
Smaller → Go Left.
Greater → Go Right.
Equal   → Answer Found.
```

### Minimum and Maximum

```text
Minimum → Keep moving Left.
Maximum → Keep moving Right.
```

### Traversal Identification

```text
Ascending Order  → Left → Root → Right.
Descending Order → Right → Root → Left.

Kth Smallest → Inorder.
Kth Largest  → Reverse Inorder.
```

### BST Validation

```text
Initial Range = (-∞, +∞)

Current Node:
    lower < node.val < upper

Going Left:
    (lower, node.val)

Going Right:
    (node.val, upper)

Empty Node:
    True

Boundary Violation:
    False

Combine Results:
    Left AND Right
```

### Recursive Inorder

```text
1. Explore Left.
2. Propagate previously found answer.
3. Process Current Node.
4. Check termination condition.
5. Return Right Subtree Result.
```

### Iterative Inorder

```text
1. Push all left nodes.
2. Pop the top node.
3. Process the current node.
4. Move towards the right subtree.
5. Repeat until traversal finishes.
```

### Recursive Return Values

```text
LC 98:

None             → True
Invalid Boundary → False
Both Valid       → True

LC 230:

None             → None
Answer in Left   → Return Left
Current is kth   → Return node.val
Otherwise        → Return Right Result
```

### Complexity Memory Trick

```text
Search One Path       → O(h)
Traverse Entire Tree  → O(n)
Process First k Nodes → O(h + k)

Balanced Height → O(log n)
Skewed Height   → O(n)
```

### Pattern Connection

```text
Pattern 07 – Stack
    → Iterative inorder traversal.

Pattern 08 – Binary Search
    → Eliminate unnecessary subtrees.

Pattern 10 – Binary Trees
    → DFS, recursion and tree traversal.

Pattern 11 – Binary Search Trees
    → Apply ordering properties to tree traversal.
```

> **The most important observation in BST problems is that inorder traversal provides sorted values for free. Before performing a complete traversal, always check whether the BST ordering property allows you to eliminate unnecessary work or terminate early.**

---

## Pattern Completion Summary

| Metric | Status |
|---|---|
| Pattern | 11 – Binary Search Trees |
| Core Problems Completed | 2/2 |
| Medium Problems | 2 |
| BST Fundamentals | ✅ Completed |
| BST Ordering Property | ✅ Completed |
| Top-Down DFS + Boundaries | ✅ Completed |
| Recursive Inorder Traversal | ✅ Completed |
| Recursive Early Termination | ✅ Completed |
| Iterative Inorder Traversal | 📝 Documented for Revision |
| Augmented BST | 📝 Advanced Revision |
| Pattern Status | ✅ Core Problems Completed |

**Next Pattern:** Pattern 12 – Trie (Prefix Tree)
