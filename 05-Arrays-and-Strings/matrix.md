# Part 4 — Matrix Manipulation

## 🎯 Concepts Covered

- [x] Matrix Fundamentals
- [x] Two-Dimensional Array Traversal
- [x] Row and Column Indexing
- [x] Horizontal and Vertical Traversal
- [x] Forward and Reverse Traversal
- [x] Four Boundary Technique
- [x] Spiral Matrix Traversal
- [x] Layer-by-Layer Traversal
- [x] Boundary Shrinking
- [x] Single Row and Single Column Handling
- [x] Matrix Transposition
- [x] Main and Secondary Diagonals
- [x] Upper and Lower Triangular Matrix
- [x] In-Place Matrix Manipulation
- [x] Horizontal and Vertical Flipping
- [x] 90-Degree Clockwise Rotation
- [x] 90-Degree Anticlockwise Rotation
- [x] 180-Degree Rotation
- [x] Index Transformation
- [x] Python Tuple Unpacking
- [x] In-Place Reversal
- [x] Auxiliary Space Optimization

---

## 1. What is Matrix Manipulation?

Matrix Manipulation involves traversing, modifying, rotating,
transforming or extracting information from a two-dimensional
array.

A matrix consists of rows and columns, where each element
can be accessed using two indices.

### Example

```python
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]
```

### Matrix Representation

| Row / Column | Column 0 | Column 1 | Column 2 |
|--------------|----------|----------|----------|
| Row 0 | 1 | 2 | 3 |
| Row 1 | 4 | 5 | 6 |
| Row 2 | 7 | 8 | 9 |

### Accessing Elements

```python
matrix[0][0]  # 1

matrix[0][2]  # 3

matrix[1][1]  # 5

matrix[2][0]  # 7

matrix[2][2]  # 9
```

### General Formula

```python
matrix[row][column]
```

The first index represents the row.

The second index represents the column.

### Finding Matrix Dimensions

```python
rows = len(matrix)

cols = len(matrix[0])
```

For the above example:

```python
rows = 3

cols = 3
```

### Total Number of Elements

```python
total_elements = rows * cols
```

```text
3 × 3 = 9
```

### Standard Matrix Traversal

```python
rows = len(matrix)
cols = len(matrix[0])

for i in range(rows):
    for j in range(cols):
        print(matrix[i][j])
```

Output:

```text
1 2 3 4 5 6 7 8 9
```

### Complexity

| Operation | Time Complexity |
|-----------|-----------------|
| Access an element | O(1) |
| Update an element | O(1) |
| Traverse one row | O(n) |
| Traverse one column | O(m) |
| Traverse entire matrix | O(m × n) |
| Traverse square matrix | O(n²) |
| Traverse main diagonal | O(min(m, n)) |
| Create another matrix | O(m × n) |

Where:

- m = Number of rows
- n = Number of columns

### Core Intuition

Most matrix problems become easier when we understand
which index should remain fixed and which index should change.

```text
Horizontal Movement → Change Column

Vertical Movement → Change Row

Diagonal Movement → Change Both

Transpose → Swap Row and Column Indices

Rotation → Transform Row and Column Indices

Spiral Traversal → Shrink Boundaries
```

---

## 2. Square Matrix vs Rectangular Matrix

Understanding the dimensions of a matrix is important before
choosing an algorithm.

Some techniques work for both square and rectangular matrices,
while others require equal dimensions.

### Square Matrix

A matrix where the number of rows equals the number of columns.

```python
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]
```

```python
rows = 3
cols = 3
```

Since both dimensions are equal:

```python
n = len(matrix)
```

We can use a single variable to represent both dimensions.

### Rectangular Matrix

A matrix where the number of rows and columns may differ.

```python
matrix = [
    [1, 2, 3, 4],
    [5, 6, 7, 8],
    [9, 10, 11, 12]
]
```

```python
rows = 3
cols = 4
```

We must maintain separate variables for rows and columns.

```python
rows = len(matrix)
cols = len(matrix[0])
```

### Comparison

| Feature | Square Matrix | Non-Square Rectangular Matrix |
|---------|---------------|-------------------------------|
| Dimensions | n × n | m × n |
| Rows and Columns | Equal | Different |
| Total Elements | n² | m × n |
| Traversal Complexity | O(n²) | O(m × n) |
| Dimensions After Transpose | n × n | n × m |
| Dimensions After 90° Rotation | n × n | n × m |
| Standard In-Place Transpose | Supported | Requires different techniques |
| Spiral Traversal | Supported | Supported |
| Main Diagonal Length | n | min(m, n) |

### Why Does LC 48 Require a Square Matrix?

Consider a rectangular matrix.

```python
matrix = [
    [1, 2, 3],
    [4, 5, 6]
]
```

Original dimensions:

```text
2 × 3
```

After rotating 90 degrees clockwise:

```python
[
    [4, 1],
    [5, 2],
    [6, 3]
]
```

New dimensions:

```text
3 × 2
```

The dimensions change.

The standard in-place transpose technique used in LC 48
requires the original matrix to have equal dimensions so
that every position has a valid symmetric position.

### Important Rule

Use separate row and column variables unless the problem
explicitly guarantees a square matrix.

---

## 3. How to Identify Matrix Manipulation Patterns

Look for the following keywords in a problem.

| Problem Statement | Possible Technique |
|-------------------|--------------------|
| Traverse matrix in spiral order | Four Boundaries |
| Traverse layer by layer | Boundary Shrinking |
| Generate a spiral matrix | Four Boundaries + Counter |
| Rotate matrix 90 degrees | Transpose + Reverse |
| Rotate matrix 180 degrees | Reverse Rows + Reverse Columns |
| Modify matrix in-place | Index Manipulation |
| Convert rows into columns | Transpose |
| Reverse elements in each row | Horizontal Flip |
| Reverse order of rows | Vertical Flip |
| Traverse diagonally | Row and Column Relationships |
| Elements on the same diagonal | `row - col` |
| Elements on the same anti-diagonal | `row + col` |
| Search globally sorted matrix | Binary Search |
| Search row-wise and column-wise sorted matrix | Staircase Search |
| Connected cells | BFS / DFS |
| Number of islands | BFS / DFS |
| Shortest path in an unweighted grid | BFS |
| Multiple range sum queries | 2D Prefix Sum |
| Set complete rows and columns to zero | In-Place Marking |
| Rotate each matrix layer | Layer-by-Layer Traversal |
| Unique paths through a matrix | Dynamic Programming |

### Important Identification Questions

Before solving a matrix problem, ask yourself:

1. Is the matrix square or rectangular?
2. Do I need to visit every element?
3. Do I need to modify the original matrix?
4. Am I allowed to create an additional matrix?
5. Can the same cell be visited more than once?
6. Is the traversal direction fixed?
7. Do I need to maintain boundaries?
8. Can the problem be solved using index transformations?
9. Does the problem involve neighboring cells?
10. Can I eliminate an entire row or column after processing it?

### Matrix Traversal vs Graph Traversal

| Feature | Matrix Manipulation | Graph Traversal |
|---------|---------------------|-----------------|
| Main Objective | Transform or traverse elements | Explore connected cells |
| Traversal Order | Usually predetermined | Depends on connectivity |
| Visited Matrix | Often unnecessary | Sometimes necessary |
| Common Techniques | Boundaries, transpose, reversal | BFS, DFS |
| Direction Changes | Based on transformation rules | Based on valid neighbors |
| Example | Spiral Matrix | Number of Islands |

### Core Question to Ask Yourself

> Can I solve this problem by controlling the movement of
> row and column indices instead of storing additional information?

If yes, index manipulation or boundary tracking may be the
appropriate technique.

---

# 4. Important Matrix Manipulation Variations

## Variation 1 — Row-Wise Traversal

### When to Use

- Traverse a matrix from left to right.
- Calculate the sum of each row.
- Find the maximum element in each row.
- Process horizontal elements.
- Extract matrix rows.

### Core Intuition

Keep the row index fixed and change the column index.

### Template

```python
rows = len(matrix)
cols = len(matrix[0])

for i in range(rows):
    for j in range(cols):
        print(matrix[i][j])
```

### Example

```python
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]
```

| Fixed Row | Changing Columns | Elements |
|-----------|------------------|----------|
| 0 | 0, 1, 2 | 1, 2, 3 |
| 1 | 0, 1, 2 | 4, 5, 6 |
| 2 | 0, 1, 2 | 7, 8, 9 |

Output:

```python
[1, 2, 3, 4, 5, 6, 7, 8, 9]
```

### Calculate Row Sums

```python
for row in matrix:
    print(sum(row))
```

Output:

```text
6
15
24
```

### Reverse Row Traversal

```python
for i in range(rows):
    for j in range(cols - 1, -1, -1):
        print(matrix[i][j])
```

Output:

```python
[3, 2, 1, 6, 5, 4, 9, 8, 7]
```

Time Complexity: O(m × n)

Auxiliary Space Complexity: O(1)

---

## Variation 2 — Column-Wise Traversal

### When to Use

- Traverse a matrix from top to bottom.
- Calculate column sums.
- Find the maximum element in each column.
- Process vertical elements.
- Extract matrix columns.

### Core Intuition

Keep the column index fixed and change the row index.

### Template

```python
rows = len(matrix)
cols = len(matrix[0])

for j in range(cols):
    for i in range(rows):
        print(matrix[i][j])
```

### Example

```python
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]
```

| Fixed Column | Changing Rows | Elements |
|--------------|---------------|----------|
| 0 | 0, 1, 2 | 1, 4, 7 |
| 1 | 0, 1, 2 | 2, 5, 8 |
| 2 | 0, 1, 2 | 3, 6, 9 |

Output:

```python
[1, 4, 7, 2, 5, 8, 3, 6, 9]
```

### Calculate Column Sums

```python
for j in range(cols):
    curr_sum = 0

    for i in range(rows):
        curr_sum += matrix[i][j]

    print(curr_sum)
```

Output:

```text
12
15
18
```

### Reverse Column Traversal

```python
for j in range(cols):
    for i in range(rows - 1, -1, -1):
        print(matrix[i][j])
```

Output:

```python
[7, 4, 1, 8, 5, 2, 9, 6, 3]
```

### Row vs Column Traversal

| Traversal | Fixed Index | Changing Index |
|-----------|-------------|----------------|
| Left to Right | Row | Column increases |
| Right to Left | Row | Column decreases |
| Top to Bottom | Column | Row increases |
| Bottom to Top | Column | Row decreases |

Time Complexity: O(m × n)

Auxiliary Space Complexity: O(1)

---

## Variation 3 — Four Boundary Technique

### When to Use

- Spiral matrix traversal.
- Generating a spiral matrix.
- Processing matrix layers.
- Traversing an outer boundary before moving inward.
- Avoiding an additional visited matrix.

### Core Intuition

Maintain four boundaries representing the remaining
unvisited portion of the matrix.

```python
top = 0
bottom = rows - 1

left = 0
right = cols - 1
```

### Example

```python
matrix = [
    [ 1,  2,  3,  4],
    [ 5,  6,  7,  8],
    [ 9, 10, 11, 12],
    [13, 14, 15, 16]
]
```

### Initial Boundaries

| Boundary | Value | Represents |
|----------|-------|------------|
| `top` | 0 | First unvisited row |
| `bottom` | 3 | Last unvisited row |
| `left` | 0 | First unvisited column |
| `right` | 3 | Last unvisited column |

### Clockwise Traversal Order

| Direction | Fixed Position | Movement | Boundary Update |
|-----------|----------------|----------|-----------------|
| → Right | Top Row | Left to Right | `top += 1` |
| ↓ Down | Right Column | Top to Bottom | `right -= 1` |
| ← Left | Bottom Row | Right to Left | `bottom -= 1` |
| ↑ Up | Left Column | Bottom to Top | `left += 1` |

### Outer Loop Condition

```python
while top <= bottom and left <= right:
    pass  # Replace with traversal logic
```

The traversal continues as long as at least one unvisited
row and one unvisited column remain.

### Why Use `<=` Instead of `<`?

Consider:

```python
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]
```

After processing the outer layer:

```python
top = 1
bottom = 1

left = 1
right = 1
```

The remaining matrix contains:

```python
[[5]]
```

Using:

```python
top < bottom and left < right
```

would skip the center element.

Using:

```python
top <= bottom and left <= right
```

correctly includes the remaining element.

### General Template

```python
rows = len(matrix)
cols = len(matrix[0])

top, bottom = 0, rows - 1
left, right = 0, cols - 1

result = []

while top <= bottom and left <= right:

    # Left to Right
    for col in range(left, right + 1):
        result.append(matrix[top][col])
    top += 1

    # Top to Bottom
    for row in range(top, bottom + 1):
        result.append(matrix[row][right])
    right -= 1

    # Right to Left
    if top <= bottom:
        for col in range(right, left - 1, -1):
            result.append(matrix[bottom][col])
        bottom -= 1

    # Bottom to Top
    if left <= right:
        for row in range(bottom, top - 1, -1):
            result.append(matrix[row][left])
        left += 1
```

### Why Do We Shrink Boundaries?

Once a row or column has been completely traversed,
it should never be processed again.

Shrinking the boundary logically removes that row or column
from the remaining matrix.

The original matrix remains unchanged.

### Related Problems

- LC 54 — Spiral Matrix
- LC 59 — Spiral Matrix II

Time Complexity: O(m × n)

Auxiliary Space Complexity: O(1)

Output Space Complexity: O(m × n)

---

## Variation 4 — Direction Simulation

### When to Use

- Simulating movement inside a grid.
- Traversing cells in a specific direction.
- Changing direction after encountering an obstacle.
- Maintaining a visited matrix.
- Robot movement problems.

### Direction Representation

| Direction | Row Change | Column Change |
|-----------|------------|---------------|
| Right → | 0 | +1 |
| Down ↓ | +1 | 0 |
| Left ← | 0 | -1 |
| Up ↑ | -1 | 0 |

```python
directions = [
    (0, 1),
    (1, 0),
    (0, -1),
    (-1, 0)
]
```

### Moving to the Next Cell

```python
dr, dc = directions[direction]

next_row = row + dr
next_col = col + dc
```

### Changing Direction Clockwise

```python
direction = (direction + 1) % 4
```

### Why Modulo 4?

There are four directions.

| Current Direction | Calculation | Next Direction |
|-------------------|-------------|----------------|
| Right (0) | `(0 + 1) % 4` | Down (1) |
| Down (1) | `(1 + 1) % 4` | Left (2) |
| Left (2) | `(2 + 1) % 4` | Up (3) |
| Up (3) | `(3 + 1) % 4` | Right (0) |

Modulo allows us to cycle through directions repeatedly.

### Changing Direction Anticlockwise

Using the same direction array:

```python
direction = (direction - 1) % 4
```

### Boundary Validation

```python
if 0 <= next_row < rows and 0 <= next_col < cols:
    print("Valid position")
```

### Visited Matrix Initialization

```python
visited = [[False] * cols for _ in range(rows)]
```

### Template

```python
rows = len(matrix)
cols = len(matrix[0])

visited = [[False] * cols for _ in range(rows)]

directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]

row = col = direction = 0

result = []

for _ in range(rows * cols):
    result.append(matrix[row][col])

    visited[row][col] = True

    dr, dc = directions[direction]

    next_row = row + dr
    next_col = col + dc

    if (
        next_row < 0 or next_row >= rows
        or next_col < 0 or next_col >= cols
        or visited[next_row][next_col]
    ):
        direction = (direction + 1) % 4

    dr, dc = directions[direction]

    row += dr
    col += dc
```

### Direction Simulation vs Boundary Shrinking

| Feature | Direction Simulation | Boundary Shrinking |
|---------|----------------------|--------------------|
| Time Complexity | O(m × n) | O(m × n) |
| Auxiliary Space | O(m × n) | O(1) |
| Visited Matrix | Required in this implementation | Not required |
| Direction Array | Required | Not required |
| Boundary Tracking | Per-cell validation | Four boundaries |
| Best Application | General movement simulation | Regular spiral traversal |

---

## Variation 5 — Matrix Transposition

### When to Use

- Convert rows into columns.
- Convert columns into rows.
- Rotate a matrix.
- Reverse matrix orientation.
- Compare symmetric positions.

### Core Intuition

Transpose a matrix by interchanging its row and column indices.

### Formula

```text
(i, j) → (j, i)
```

```python
transposed[j][i] = matrix[i][j]
```

### Example

Original Matrix:

```python
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]
```

Transposed Matrix:

```python
[
    [1, 4, 7],
    [2, 5, 8],
    [3, 6, 9]
]
```

### Index Transformation

| Original Position | Value | New Position |
|-------------------|-------|--------------|
| `(0, 0)` | 1 | `(0, 0)` |
| `(0, 1)` | 2 | `(1, 0)` |
| `(0, 2)` | 3 | `(2, 0)` |
| `(1, 0)` | 4 | `(0, 1)` |
| `(1, 1)` | 5 | `(1, 1)` |
| `(1, 2)` | 6 | `(2, 1)` |
| `(2, 0)` | 7 | `(0, 2)` |
| `(2, 1)` | 8 | `(1, 2)` |
| `(2, 2)` | 9 | `(2, 2)` |

### Approach 1 — Using Additional Matrix

Works for both square and rectangular matrices.

```python
rows = len(matrix)
cols = len(matrix[0])

transposed = [[0] * rows for _ in range(cols)]

for i in range(rows):
    for j in range(cols):
        transposed[j][i] = matrix[i][j]
```

Time Complexity: O(m × n)

Space Complexity: O(m × n)

### Approach 2 — In-Place Transpose

For a square matrix, swap elements across the main diagonal.

```python
n = len(matrix)

for i in range(n):
    for j in range(i):
        matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]
```

Time Complexity: O(n²)

Space Complexity: O(1)

### Why Do We Traverse Only Half the Matrix?

Consider the following symmetric positions.

```python
matrix[0][1] = 2

matrix[1][0] = 4
```

First swap:

```python
matrix[0][1] = 4

matrix[1][0] = 2
```

If we visit the opposite position again:

```python
matrix[1][0] = 4

matrix[0][1] = 2
```

The second swap restores the original values.

Therefore, each symmetric pair must be swapped exactly once.

### Lower Triangle Traversal

```python
for i in range(n):
    for j in range(i):
        matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]
```

### Upper Triangle Traversal

```python
for i in range(n):
    for j in range(i + 1, n):
        matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]
```

Both implementations produce the same transposed matrix.

### Related Problems

- LC 867 — Transpose Matrix
- LC 48 — Rotate Image

---

## Variation 6 — Main Diagonal and Secondary Diagonal

### Main Diagonal

The main diagonal runs from the top-left corner to the
bottom-right corner.

```python
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]
```

Main diagonal elements:

```python
[1, 5, 9]
```

### Condition

```python
i == j
```

### Template

```python
n = len(matrix)

for i in range(n):
    print(matrix[i][i])
```

### Main Diagonal Positions

| Position | Value |
|----------|-------|
| `(0, 0)` | 1 |
| `(1, 1)` | 5 |
| `(2, 2)` | 9 |

---

### Secondary Diagonal

The secondary diagonal runs from the top-right corner
to the bottom-left corner of a square matrix.

```python
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]
```

Secondary diagonal elements:

```python
[3, 5, 7]
```

### Condition

```python
i + j == n - 1
```

### Formula

```python
j = n - 1 - i
```

### Template

```python
n = len(matrix)

for i in range(n):
    print(matrix[i][n - 1 - i])
```

### Secondary Diagonal Positions

| Position | Value |
|----------|-------|
| `(0, 2)` | 3 |
| `(1, 1)` | 5 |
| `(2, 0)` | 7 |

---

### Sum of Both Diagonals

```python
n = len(matrix)

total = 0

for i in range(n):
    total += matrix[i][i]

    total += matrix[i][n - 1 - i]

if n % 2 == 1:
    total -= matrix[n // 2][n // 2]
```

### Why Subtract the Center Element?

For an odd-sized square matrix, the center element belongs
to both diagonals.

```python
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]
```

```text
Main Diagonal Sum = 1 + 5 + 9 = 15

Secondary Diagonal Sum = 3 + 5 + 7 = 15

Combined Sum = 30

Center Element = 5

Final Sum = 30 - 5 = 25
```

### Important Diagonal Formulas

| Concept | Formula |
|---------|---------|
| Main Diagonal | `i == j` |
| Secondary Diagonal | `i + j == n - 1` |
| Above Main Diagonal | `i < j` |
| Below Main Diagonal | `i > j` |
| Above Secondary Diagonal | `i + j < n - 1` |
| Below Secondary Diagonal | `i + j > n - 1` |
| Center of Odd-Sized Matrix | `matrix[n // 2][n // 2]` |

### Related Problem

- LC 1572 — Matrix Diagonal Sum

Time Complexity: O(n)

Space Complexity: O(1)

---

## Variation 7 — Upper and Lower Triangular Matrix

### Core Intuition

The main diagonal divides a square matrix into two
triangular regions.

Consider:

```python
matrix = [
    [ 1,  2,  3,  4],
    [ 5,  6,  7,  8],
    [ 9, 10, 11, 12],
    [13, 14, 15, 16]
]
```

### Matrix Regions

| Row / Column | 0 | 1 | 2 | 3 |
|--------------|---|---|---|---|
| 0 | Diagonal | Upper | Upper | Upper |
| 1 | Lower | Diagonal | Upper | Upper |
| 2 | Lower | Lower | Diagonal | Upper |
| 3 | Lower | Lower | Lower | Diagonal |

### Lower Triangle

Condition:

```python
i > j
```

Elements:

```python
[5, 9, 10, 13, 14, 15]
```

### Template

```python
for i in range(n):
    for j in range(i):
        print(matrix[i][j])
```

### Dry Run

| i | `range(i)` | Elements |
|---|------------|----------|
| 0 | Empty | None |
| 1 | `[0]` | 5 |
| 2 | `[0, 1]` | 9, 10 |
| 3 | `[0, 1, 2]` | 13, 14, 15 |

---

### Upper Triangle

Condition:

```python
i < j
```

Elements:

```python
[2, 3, 4, 7, 8, 12]
```

### Template

```python
for i in range(n):
    for j in range(i + 1, n):
        print(matrix[i][j])
```

### Dry Run

| i | `range(i + 1, n)` | Elements |
|---|-------------------|----------|
| 0 | `[1, 2, 3]` | 2, 3, 4 |
| 1 | `[2, 3]` | 7, 8 |
| 2 | `[3]` | 12 |
| 3 | Empty | None |

### Number of Elements in Each Triangle

Excluding the main diagonal:

```text
n × (n - 1) / 2
```

For n = 4:

```text
4 × 3 / 2 = 6
```

Including the main diagonal:

```text
n × (n + 1) / 2
```

### Important Templates

| Region | Python Range |
|--------|--------------|
| Lower Triangle excluding diagonal | `range(i)` |
| Lower Triangle including diagonal | `range(i + 1)` |
| Upper Triangle excluding diagonal | `range(i + 1, n)` |
| Upper Triangle including diagonal | `range(i, n)` |

### Application in Transpose

When transposing a square matrix, we only need to traverse
one triangle and swap each element with its symmetric position.

Time Complexity: O(n²)

Space Complexity: O(1)

---

## Variation 8 — Horizontal and Vertical Flipping

### Horizontal Flip — Left to Right

Reverse the elements inside every row.

Original Matrix:

```python
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]
```

After horizontal flip:

```python
[
    [3, 2, 1],
    [6, 5, 4],
    [9, 8, 7]
]
```

### Index Transformation

```text
(i, j) → (i, cols - 1 - j)
```

The row remains unchanged.

The column is reversed.

### Python Implementation

```python
for row in matrix:
    row.reverse()
```

### Manual Two-Pointer Implementation

```python
rows = len(matrix)
cols = len(matrix[0])

for i in range(rows):
    left = 0
    right = cols - 1

    while left < right:
        matrix[i][left], matrix[i][right] = (
            matrix[i][right],
            matrix[i][left]
        )

        left += 1
        right -= 1
```

Time Complexity: O(m × n)

Space Complexity: O(1)

---

### Vertical Flip — Top to Bottom

Reverse the order of rows.

Original Matrix:

```python
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]
```

After vertical flip:

```python
[
    [7, 8, 9],
    [4, 5, 6],
    [1, 2, 3]
]
```

### Index Transformation

```text
(i, j) → (rows - 1 - i, j)
```

The column remains unchanged.

The row is reversed.

### Python Implementation

```python
matrix.reverse()
```

### Manual Two-Pointer Implementation

```python
top = 0
bottom = len(matrix) - 1

while top < bottom:
    matrix[top], matrix[bottom] = matrix[bottom], matrix[top]

    top += 1
    bottom -= 1
```

For a Python list of lists:

Time Complexity: O(m)

Space Complexity: O(1)

Python reverses references to rows without individually
moving every element inside them.

### Horizontal vs Vertical Flip

| Feature | Horizontal Flip | Vertical Flip |
|---------|-----------------|---------------|
| Direction | Left to Right | Top to Bottom |
| Changes | Column positions | Row positions |
| Fixed Index | Row | Column |
| Python Operation | `row.reverse()` | `matrix.reverse()` |
| Time in Python | O(m × n) | O(m) |
| Auxiliary Space | O(1) | O(1) |

---

## Variation 9 — Matrix Rotation

### When to Use

- Rotate an image.
- Transform matrix orientation.
- Rotate a square matrix in-place.
- Simulate clockwise or anticlockwise movement.
- Compare matrices under rotation.

### Original Matrix

```python
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]
```

---

### 90-Degree Clockwise Rotation

### Formula

```text
(i, j) → (j, n - 1 - i)
```

### Approach

1. Transpose the matrix.
2. Reverse each row.

### Step 1 — Transpose

```python
[
    [1, 4, 7],
    [2, 5, 8],
    [3, 6, 9]
]
```

### Step 2 — Reverse Each Row

```python
[
    [7, 4, 1],
    [8, 5, 2],
    [9, 6, 3]
]
```

### Implementation

```python
n = len(matrix)

for i in range(n):
    for j in range(i):
        matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]

for row in matrix:
    row.reverse()
```

### Alternative Order

We can also reverse the order of rows first and then transpose.

```python
n = len(matrix)

matrix.reverse()

for i in range(n):
    for j in range(i):
        matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]
```

Both produce a 90-degree clockwise rotation.

---

### 90-Degree Anticlockwise Rotation

### Formula

```text
(i, j) → (n - 1 - j, i)
```

### Approach

1. Transpose the matrix.
2. Reverse the order of rows.

### Step 1 — Transpose

```python
[
    [1, 4, 7],
    [2, 5, 8],
    [3, 6, 9]
]
```

### Step 2 — Reverse Row Order

```python
[
    [3, 6, 9],
    [2, 5, 8],
    [1, 4, 7]
]
```

### Implementation

```python
n = len(matrix)

for i in range(n):
    for j in range(i):
        matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]

matrix.reverse()
```

### Alternative Order

Reverse each row first and then transpose.

```python
n = len(matrix)

for row in matrix:
    row.reverse()

for i in range(n):
    for j in range(i):
        matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]
```

---

### 180-Degree Rotation

### Formula

```text
(i, j) → (n - 1 - i, n - 1 - j)
```

### Approach

1. Reverse the order of rows.
2. Reverse every individual row.

### Step 1 — Reverse Row Order

```python
[
    [7, 8, 9],
    [4, 5, 6],
    [1, 2, 3]
]
```

### Step 2 — Reverse Each Row

```python
[
    [9, 8, 7],
    [6, 5, 4],
    [3, 2, 1]
]
```

### Implementation

```python
matrix.reverse()

for row in matrix:
    row.reverse()
```

This technique also works for rectangular matrices.

---

### 270-Degree Clockwise Rotation

A 270-degree clockwise rotation is equivalent to a
90-degree anticlockwise rotation.

```python
n = len(matrix)

for i in range(n):
    for j in range(i):
        matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]

matrix.reverse()
```

---

### Rotation Comparison

| Rotation | First Operation | Second Operation |
|----------|-----------------|------------------|
| 90° Clockwise | Transpose | Reverse Each Row |
| 90° Anticlockwise | Transpose | Reverse Row Order |
| 180° | Reverse Row Order | Reverse Each Row |
| 270° Clockwise | Transpose | Reverse Row Order |
| 360° | No change required | No change required |

### Important Rotation Formulas

| Operation | Original Position | New Position |
|-----------|-------------------|--------------|
| Transpose | `(i, j)` | `(j, i)` |
| 90° Clockwise | `(i, j)` | `(j, n - 1 - i)` |
| 90° Anticlockwise | `(i, j)` | `(n - 1 - j, i)` |
| 180° Rotation | `(i, j)` | `(n - 1 - i, n - 1 - j)` |
| 270° Clockwise | `(i, j)` | `(n - 1 - j, i)` |
| Horizontal Flip | `(i, j)` | `(i, n - 1 - j)` |
| Vertical Flip | `(i, j)` | `(n - 1 - i, j)` |

These formulas assume a square matrix of size n × n.

### Related Problem

- LC 48 — Rotate Image

Time Complexity: O(n²)

Space Complexity: O(1)

---

## Variation 10 — Layer-by-Layer Rotation

### When to Use

- Rotate a square matrix in-place.
- Move four corresponding elements simultaneously.
- Rotate individual matrix layers.
- Avoid a separate transpose and reversal phase.

### Core Intuition

A square matrix can be divided into concentric layers.

Each layer contains four corresponding positions:

- Top
- Right
- Bottom
- Left

During clockwise rotation:

```text
Top → Right

Right → Bottom

Bottom → Left

Left → Top
```

### Example

```python
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]
```

### First Four-Way Rotation

Elements:

```python
top = 1

right = 3

bottom = 9

left = 7
```

Movement:

```text
1 → Position of 3

3 → Position of 9

9 → Position of 7

7 → Position of 1
```

Matrix after the first rotation:

```python
[
    [7, 2, 1],
    [4, 5, 6],
    [9, 8, 3]
]
```

### Second Four-Way Rotation

Elements:

```python
top = 2

right = 6

bottom = 8

left = 4
```

Final matrix:

```python
[
    [7, 4, 1],
    [8, 5, 2],
    [9, 6, 3]
]
```

### Position Formulas

For a square matrix with current layer boundaries
`left` and `right`:

| Position | Coordinates |
|----------|-------------|
| Top | `(left, left + offset)` |
| Right | `(left + offset, right)` |
| Bottom | `(right, right - offset)` |
| Left | `(right - offset, left)` |

### Template

```python
n = len(matrix)

left = 0
right = n - 1

while left < right:

    for offset in range(right - left):

        top = matrix[left][left + offset]

        # Left to Top
        matrix[left][left + offset] = matrix[right - offset][left]

        # Bottom to Left
        matrix[right - offset][left] = matrix[right][right - offset]

        # Right to Bottom
        matrix[right][right - offset] = matrix[left + offset][right]

        # Top to Right
        matrix[left + offset][right] = top

    left += 1
    right -= 1
```

### Why Use `range(right - left)`?

The last element of each side is also the first element
of the next side.

Processing every corner twice would rotate some elements
more than once.

### Why Use `left < right`?

A single remaining center element does not need to move
during rotation.

This differs from Spiral Matrix, where the center element
must still be added to the output.

### Comparison

| Feature | Transpose + Reverse | Layer-by-Layer Rotation |
|---------|---------------------|-------------------------|
| Time Complexity | O(n²) | O(n²) |
| Space Complexity | O(1) | O(1) |
| Readability | Simpler | More index calculations |
| Main Technique | Matrix transformation | Four-way cyclic movement |
| Boundary Tracking | Not required | Required |
| Interview Explanation | Straightforward | Requires coordinate reasoning |

---

## Variation 11 — Diagonal Grouping

### When to Use

- Traverse matrix diagonally.
- Group elements belonging to the same diagonal.
- Sort matrix diagonals.
- Zigzag diagonal traversal.

### Main-Diagonal Direction

Elements belonging to the same top-left to bottom-right
diagonal have the same difference between row and column.

### Formula

```python
key = row - col
```

### Example

```python
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]
```

| Row | Column | Value | Row - Column |
|-----|--------|-------|--------------|
| 0 | 0 | 1 | 0 |
| 1 | 1 | 5 | 0 |
| 2 | 2 | 9 | 0 |
| 0 | 1 | 2 | -1 |
| 1 | 2 | 6 | -1 |
| 1 | 0 | 4 | 1 |
| 2 | 1 | 8 | 1 |

### Template

```python
from collections import defaultdict

diagonals = defaultdict(list)

rows = len(matrix)
cols = len(matrix[0])

for i in range(rows):
    for j in range(cols):
        diagonals[i - j].append(matrix[i][j])
```

Result:

```python
{
    0: [1, 5, 9],
    -1: [2, 6],
    -2: [3],
    1: [4, 8],
    2: [7]
}
```

---

### Anti-Diagonal Direction

Elements belonging to the same top-right to bottom-left
diagonal have the same sum of row and column indices.

### Formula

```python
key = row + col
```

### Template

```python
from collections import defaultdict

diagonals = defaultdict(list)

for i in range(rows):
    for j in range(cols):
        diagonals[i + j].append(matrix[i][j])
```

Result:

```python
{
    0: [1],
    1: [2, 4],
    2: [3, 5, 7],
    3: [6, 8],
    4: [9]
}
```

### Number of Diagonals

For an m × n matrix, the number of distinct diagonals
in either direction is:

```text
m + n - 1
```

### Related Problems

- LC 498 — Diagonal Traverse
- LC 1329 — Sort the Matrix Diagonally
- LC 1424 — Diagonal Traverse II

Time Complexity: O(m × n)

Space Complexity: O(m × n) for grouping all elements

---

# 5. Important Python Concepts

## Matrix Initialization

### Correct Way

```python
rows = 3
cols = 4

matrix = [[0] * cols for _ in range(rows)]
```

Output:

```python
[
    [0, 0, 0, 0],
    [0, 0, 0, 0],
    [0, 0, 0, 0]
]
```

Each row is independently created.

### Incorrect Way

```python
matrix = [[0] * cols] * rows
```

This creates multiple references to the same inner list.

### Example

```python
matrix = [[0] * 3] * 3

matrix[0][0] = 5

print(matrix)
```

Output:

```python
[
    [5, 0, 0],
    [5, 0, 0],
    [5, 0, 0]
]
```

### Why Does This Happen?

All rows reference the same list object.

Changing one row affects every other reference.

### Correct Implementation

```python
matrix = [[0] * 3 for _ in range(3)]

matrix[0][0] = 5

print(matrix)
```

Output:

```python
[
    [5, 0, 0],
    [0, 0, 0],
    [0, 0, 0]
]
```

---

## Python range() Function

### Syntax

```python
range(start, stop, step)
```

The starting position is included.

The stopping position is excluded.

### Forward Traversal

```python
list(range(0, 4))
```

Output:

```python
[0, 1, 2, 3]
```

### Including the Ending Index

```python
left = 1
right = 4

list(range(left, right + 1))
```

Output:

```python
[1, 2, 3, 4]
```

### Reverse Traversal

```python
list(range(4, -1, -1))
```

Output:

```python
[4, 3, 2, 1, 0]
```

### Including the Left Boundary

```python
left = 1
right = 4

list(range(right, left - 1, -1))
```

Output:

```python
[4, 3, 2, 1]
```

### Why Subtract One from the Ending Boundary?

Consider:

```python
list(range(4, 1, -1))
```

Output:

```python
[4, 3, 2]
```

The value 1 is excluded.

To include it:

```python
list(range(4, 0, -1))
```

Output:

```python
[4, 3, 2, 1]
```

### Important Range Templates

| Requirement | Python Expression |
|-------------|-------------------|
| Traverse all rows | `range(rows)` |
| Traverse all columns | `range(cols)` |
| Left to Right inclusive | `range(left, right + 1)` |
| Right to Left inclusive | `range(right, left - 1, -1)` |
| Top to Bottom inclusive | `range(top, bottom + 1)` |
| Bottom to Top inclusive | `range(bottom, top - 1, -1)` |
| Lower Triangle | `range(i)` |
| Upper Triangle | `range(i + 1, n)` |
| Reverse Entire Array | `range(n - 1, -1, -1)` |

---

## Empty Range Behavior

Python automatically produces an empty range when the
starting and stopping conditions do not match the direction.

```python
list(range(3, 2))
```

Output:

```python
[]
```

```python
list(range(1, 3, -1))
```

Output:

```python
[]
```

### Application in Spiral Matrix

If the top boundary crosses the bottom boundary:

```python
top = 3
bottom = 2
```

Then:

```python
list(range(top, bottom + 1))
```

Output:

```python
[]
```

No elements are traversed.

However, explicit checks are still needed before traversing
the opposite row or column to prevent revisiting previously
processed elements.

---

## Python Negative Indexing

```python
nums = [10, 20, 30, 40]
```

```python
nums[-1]  # 40

nums[-2]  # 30

nums[-3]  # 20

nums[-4]  # 10
```

### Matrix Negative Indexing

```python
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]
```

```python
matrix[-1][-1]  # 9

matrix[-1][0]   # 7

matrix[0][-1]   # 3

matrix[-2][-2]  # 5
```

### Important Warning

A negative index in Python does not necessarily produce
an IndexError.

It may access an unintended element from the opposite end
of the matrix.

Always validate boundaries when calculating neighboring cells.

```python
if 0 <= row < rows and 0 <= col < cols:
    value = matrix[row][col]
```

---

## Tuple Unpacking for Swapping

### Traditional Approach

```python
temp = matrix[i][j]

matrix[i][j] = matrix[j][i]

matrix[j][i] = temp
```

### Python Approach

```python
matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]
```

Python evaluates both right-hand side expressions before
performing the assignments.

### Example

```python
a = 5
b = 10

a, b = b, a
```

Output:

```python
a = 10
b = 5
```

### Matrix Application

```python
matrix = [
    [1, 2],
    [3, 4]
]

matrix[0][1], matrix[1][0] = matrix[1][0], matrix[0][1]
```

Result:

```python
[
    [1, 3],
    [2, 4]
]
```

Time Complexity: O(1)

Auxiliary Space Complexity: O(1)

---

## reverse() vs [::-1] vs reversed()

### Using reverse()

```python
nums = [1, 2, 3, 4]

nums.reverse()
```

Result:

```python
[4, 3, 2, 1]
```

Properties:

- Modifies the original list.
- Returns None.
- Uses constant auxiliary space.

### Using Slicing

```python
nums = [1, 2, 3, 4]

result = nums[::-1]
```

Result:

```python
[4, 3, 2, 1]
```

Properties:

- Creates a new list.
- Original list remains unchanged.
- Requires O(n) additional space.

### Using reversed()

```python
nums = [1, 2, 3, 4]

result = reversed(nums)
```

This returns a reverse iterator.

```python
print(list(result))
```

Output:

```python
[4, 3, 2, 1]
```

### Comparison

| Operation | Modifies Original | Time | Additional Space |
|-----------|-------------------|------|------------------|
| `nums.reverse()` | Yes | O(n) | O(1) |
| `nums[::-1]` | No | O(n) | O(n) |
| `reversed(nums)` | No | O(1) to create iterator | O(1) |
| `list(reversed(nums))` | No | O(n) | O(n) |

### Important Interview Mistake

Incorrect:

```python
matrix[i] = matrix[i].reverse()
```

The `.reverse()` method returns None.

This replaces the row with None.

Correct:

```python
matrix[i].reverse()
```

---

## Reversing Rows vs Reversing Matrix

Consider:

```python
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]
```

### Reverse Each Row

```python
for row in matrix:
    row.reverse()
```

Result:

```python
[
    [3, 2, 1],
    [6, 5, 4],
    [9, 8, 7]
]
```

### Reverse the Matrix

Starting from the original matrix:

```python
matrix.reverse()
```

Result:

```python
[
    [7, 8, 9],
    [4, 5, 6],
    [1, 2, 3]
]
```

### Important Difference

```python
row.reverse()
```

Reverses individual elements inside a row.

```python
matrix.reverse()
```

Reverses the order of rows inside the matrix.

---

## append() vs extend()

### append()

Adds the entire object as one element.

```python
result = []

result.append([1, 2, 3])

print(result)
```

Output:

```python
[[1, 2, 3]]
```

### extend()

Adds each element from an iterable individually.

```python
result = []

result.extend([1, 2, 3])

print(result)
```

Output:

```python
[1, 2, 3]
```

### Spiral Matrix Application

Using individual elements:

```python
for col in range(left, right + 1):
    result.append(matrix[top][col])
```

Using slicing:

```python
result.extend(matrix[top][left:right + 1])
```

Both produce the same values.

However, slicing creates an additional temporary list.

Using index-based traversal maintains constant auxiliary
space excluding the output.

---

## zip() for Matrix Transposition

Python provides a convenient way to transpose a matrix
using `zip()` and unpacking.

```python
matrix = [
    [1, 2, 3],
    [4, 5, 6]
]

transposed = list(zip(*matrix))
```

Output:

```python
[
    (1, 4),
    (2, 5),
    (3, 6)
]
```

### Convert Tuples into Lists

```python
transposed = [list(row) for row in zip(*matrix)]
```

Output:

```python
[
    [1, 4],
    [2, 5],
    [3, 6]
]
```

### Clockwise Rotation Using zip()

```python
rotated = [list(row) for row in zip(*matrix[::-1])]
```

### Important Observation

This approach creates a new matrix.

It is useful for understanding transformations and solving
problems where additional space is permitted.

It does not satisfy the O(1) auxiliary space requirement
of LC 48.

---

## In-Place Modification vs Variable Reassignment

Consider:

```python
def modify(matrix):
    matrix = [[1, 2], [3, 4]]
```

This only reassigns the local variable.

The caller's original matrix remains unchanged.

### Correct In-Place Modification

```python
def modify(matrix):
    matrix[0][0] = 100
```

This changes the original matrix object.

### Slice Assignment

```python
matrix[:] = new_matrix
```

This preserves the outer list identity while replacing
its contents.

However, creating `new_matrix` may still require
O(m × n) additional space.

### Important Rule

Modifying the original matrix and using constant auxiliary
space are two separate requirements.

An implementation can modify the original matrix while
still using an additional matrix internally.

---

## Shallow Copy vs Independent Row Copy

### Shallow Copy

```python
copy_matrix = matrix[:]
```

The outer list is copied, but the inner rows are shared.

```python
copy_matrix[0][0] = 100
```

This also changes the corresponding element in the
original matrix.

### Independent Row Copy

```python
copy_matrix = [row[:] for row in matrix]
```

For a matrix containing integers, this creates independent
row lists.

### Using deepcopy()

```python
from copy import deepcopy

copy_matrix = deepcopy(matrix)
```

Useful when elements themselves contain nested mutable objects.

---

# 6. Problems Practiced

## Problem 1 — LC 54: Spiral Matrix

[LeetCode Problem](https://leetcode.com/problems/spiral-matrix/)

**Difficulty:** Medium

**Pattern:** Matrix Traversal + Four Boundary Technique

### Problem

Given an `m × n` matrix, return all elements of the matrix
in clockwise spiral order.

The traversal starts from the top-left corner and moves
through the outer layer before continuing toward the center.

### Example 1

```python
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]
```

Output:

```python
[1, 2, 3, 6, 9, 8, 7, 4, 5]
```

### Example 2

```python
matrix = [
    [1,  2,  3,  4],
    [5,  6,  7,  8],
    [9, 10, 11, 12]
]
```

Output:

```python
[1, 2, 3, 4, 8, 12, 11, 10, 9, 5, 6, 7]
```

### Example 3

```python
matrix = [
    [1, 2, 3, 4]
]
```

Output:

```python
[1, 2, 3, 4]
```

### Example 4

```python
matrix = [
    [1],
    [2],
    [3],
    [4]
]
```

Output:

```python
[1, 2, 3, 4]
```

---

### Brute Force — Visited Matrix and Direction Simulation

### Approach

1. Create a visited matrix with the same dimensions as the input.
2. Start traversal from the top-left corner.
3. Maintain four directions in clockwise order.
4. Change direction whenever the next cell is outside the matrix
   or has already been visited.
5. Continue until all elements have been visited.

### Direction Array

```python
directions = [
    (0, 1),   # Right
    (1, 0),   # Down
    (0, -1),  # Left
    (-1, 0)   # Up
]
```

### Visited Matrix

```python
visited = [[False] * cols for _ in range(rows)]
```

### Implementation

```python
class Solution:
    def spiralOrder(self, matrix: list[list[int]]) -> list[int]:
        rows, cols = len(matrix), len(matrix[0])

        visited = [[False] * cols for _ in range(rows)]

        directions = [
            (0, 1),
            (1, 0),
            (0, -1),
            (-1, 0)
        ]

        row = col = direction = 0

        result = []

        for _ in range(rows * cols):
            result.append(matrix[row][col])

            visited[row][col] = True

            dr, dc = directions[direction]

            next_row = row + dr
            next_col = col + dc

            # Change direction if the next cell is invalid
            if (
                next_row < 0 or next_row >= rows
                or next_col < 0 or next_col >= cols
                or visited[next_row][next_col]
            ):
                direction = (direction + 1) % 4

            dr, dc = directions[direction]

            row += dr
            col += dc

        return result
```

### Brute Force Dry Run

```python
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]
```

| Step | Position | Value | Current Direction | Next Action |
|------|----------|-------|-------------------|-------------|
| 1 | `(0, 0)` | 1 | Right | Continue |
| 2 | `(0, 1)` | 2 | Right | Continue |
| 3 | `(0, 2)` | 3 | Right | Turn Down |
| 4 | `(1, 2)` | 6 | Down | Continue |
| 5 | `(2, 2)` | 9 | Down | Turn Left |
| 6 | `(2, 1)` | 8 | Left | Continue |
| 7 | `(2, 0)` | 7 | Left | Turn Up |
| 8 | `(1, 0)` | 4 | Up | Turn Right |
| 9 | `(1, 1)` | 5 | Right | Complete |

Output:

```python
[1, 2, 3, 6, 9, 8, 7, 4, 5]
```

**Time Complexity:** O(m × n)

**Auxiliary Space Complexity:** O(m × n)

**Output Space Complexity:** O(m × n)

### Bottleneck

The traversal already visits every element exactly once.

However, we maintain an additional visited matrix to
remember which cells have been processed.

Since spiral traversal follows a predictable structure,
we can eliminate the additional visited matrix by maintaining
four boundaries.

---

### Optimal Approach — Four Boundary Technique

### Core Intuition

Instead of marking individual cells as visited, eliminate
an entire row or column after traversing it.

The four boundaries always represent the remaining
unvisited rectangular region.

### Boundary Initialization

```python
rows = len(matrix)
cols = len(matrix[0])

top = 0
bottom = rows - 1

left = 0
right = cols - 1
```

### Important Variables

| Variable | Purpose |
|----------|---------|
| `top` | First unvisited row |
| `bottom` | Last unvisited row |
| `left` | First unvisited column |
| `right` | Last unvisited column |
| `result` | Stores spiral traversal |

### Approach

1. Traverse the top row from left to right and increment top.
2. Traverse the right column from top to bottom and decrement right.
3. If rows remain, traverse the bottom row from right to left
   and decrement bottom.
4. If columns remain, traverse the left column from bottom to top
   and increment left.
5. Repeat until the boundaries cross.

---

### Step 1 — Traverse Left to Right

```python
for col in range(left, right + 1):
    result.append(matrix[top][col])

top += 1
```

- Keep the top row fixed.
- Increment the column index.
- Include both left and right boundaries.
- Eliminate the completed top row.

### Step 2 — Traverse Top to Bottom

```python
for row in range(top, bottom + 1):
    result.append(matrix[row][right])

right -= 1
```

- Keep the right column fixed.
- Increment the row index.
- Use the updated top boundary.
- Eliminate the completed right column.

### Step 3 — Traverse Right to Left

```python
if top <= bottom:
    for col in range(right, left - 1, -1):
        result.append(matrix[bottom][col])

    bottom -= 1
```

- Verify that an unvisited row remains.
- Keep the bottom row fixed.
- Decrement the column index.
- Eliminate the completed bottom row.

### Step 4 — Traverse Bottom to Top

```python
if left <= right:
    for row in range(bottom, top - 1, -1):
        result.append(matrix[row][left])

    left += 1
```

- Verify that an unvisited column remains.
- Keep the left column fixed.
- Decrement the row index.
- Eliminate the completed left column.

---

### Dry Run 1 — 4 × 4 Square Matrix

```python
matrix = [
    [ 1,  2,  3,  4],
    [ 5,  6,  7,  8],
    [ 9, 10, 11, 12],
    [13, 14, 15, 16]
]
```

Initially:

```python
rows = 4
cols = 4

top = 0
bottom = 3

left = 0
right = 3

result = []
```

---

### First Layer

#### Step 1 — Left to Right

```python
for col in range(0, 4):
    result.append(matrix[0][col])
```

Elements:

```python
[1, 2, 3, 4]
```

Update:

```python
top += 1

# top = 1
```

Result:

```python
[1, 2, 3, 4]
```

Remaining matrix:

```python
[
    [ 5,  6,  7,  8],
    [ 9, 10, 11, 12],
    [13, 14, 15, 16]
]
```

---

#### Step 2 — Top to Bottom

```python
for row in range(1, 4):
    result.append(matrix[row][3])
```

Elements:

```python
[8, 12, 16]
```

Update:

```python
right -= 1

# right = 2
```

Result:

```python
[1, 2, 3, 4, 8, 12, 16]
```

Remaining matrix:

```python
[
    [ 5,  6,  7],
    [ 9, 10, 11],
    [13, 14, 15]
]
```

---

#### Step 3 — Right to Left

Condition:

```python
top <= bottom

# 1 <= 3 → True
```

Traversal:

```python
for col in range(2, -1, -1):
    result.append(matrix[3][col])
```

Elements:

```python
[15, 14, 13]
```

Update:

```python
bottom -= 1

# bottom = 2
```

Result:

```python
[1, 2, 3, 4, 8, 12, 16, 15, 14, 13]
```

Remaining matrix:

```python
[
    [5,  6,  7],
    [9, 10, 11]
]
```

---

#### Step 4 — Bottom to Top

Condition:

```python
left <= right

# 0 <= 2 → True
```

Traversal:

```python
for row in range(2, 0, -1):
    result.append(matrix[row][0])
```

Elements:

```python
[9, 5]
```

Update:

```python
left += 1

# left = 1
```

Result:

```python
[1, 2, 3, 4, 8, 12, 16, 15, 14, 13, 9, 5]
```

Remaining matrix:

```python
[
    [ 6,  7],
    [10, 11]
]
```

### Boundaries After First Layer

```python
top = 1
bottom = 2

left = 1
right = 2
```

---

### Second Layer

#### Step 1 — Left to Right

```python
for col in range(1, 3):
    result.append(matrix[1][col])
```

Elements:

```python
[6, 7]
```

Update:

```python
top = 2
```

Result:

```python
[1, 2, 3, 4, 8, 12, 16, 15, 14, 13, 9, 5, 6, 7]
```

---

#### Step 2 — Top to Bottom

```python
for row in range(2, 3):
    result.append(matrix[row][2])
```

Elements:

```python
[11]
```

Update:

```python
right = 1
```

---

#### Step 3 — Right to Left

Condition:

```python
top <= bottom

# 2 <= 2 → True
```

Traversal:

```python
for col in range(1, 0, -1):
    result.append(matrix[2][col])
```

Elements:

```python
[10]
```

Update:

```python
bottom = 1
```

---

#### Step 4 — Bottom to Top

Condition:

```python
left <= right

# 1 <= 1 → True
```

However:

```python
list(range(1, 1, -1))

# []
```

No remaining row exists to traverse.

Update:

```python
left = 2
```

### Termination

```python
top = 2
bottom = 1

left = 2
right = 1
```

```python
top <= bottom and left <= right

# False
```

Terminate the outer loop.

### Final Output

```python
[1, 2, 3, 4, 8, 12, 16, 15, 14, 13, 9, 5, 6, 7, 11, 10]
```

---

### Complete Boundary Dry Run

| Layer | Direction | Elements | Top | Bottom | Left | Right |
|-------|-----------|----------|-----|--------|------|-------|
| Initial | — | — | 0 | 3 | 0 | 3 |
| 1 | Right | 1, 2, 3, 4 | 1 | 3 | 0 | 3 |
| 1 | Down | 8, 12, 16 | 1 | 3 | 0 | 2 |
| 1 | Left | 15, 14, 13 | 1 | 2 | 0 | 2 |
| 1 | Up | 9, 5 | 1 | 2 | 1 | 2 |
| 2 | Right | 6, 7 | 2 | 2 | 1 | 2 |
| 2 | Down | 11 | 2 | 2 | 1 | 1 |
| 2 | Left | 10 | 2 | 1 | 1 | 1 |
| 2 | Up | None | 2 | 1 | 2 | 1 |

---

### Dry Run 2 — Rectangular Matrix

```python
matrix = [
    [1,  2,  3,  4],
    [5,  6,  7,  8],
    [9, 10, 11, 12]
]
```

Initially:

```python
top = 0
bottom = 2

left = 0
right = 3
```

| Layer | Direction | Elements |
|-------|-----------|----------|
| 1 | Left to Right | 1, 2, 3, 4 |
| 1 | Top to Bottom | 8, 12 |
| 1 | Right to Left | 11, 10, 9 |
| 1 | Bottom to Top | 5 |
| 2 | Left to Right | 6, 7 |

Remaining elements after the first layer:

```python
[[6, 7]]
```

After processing the final row:

```python
top = 2
bottom = 1
```

The row boundaries have crossed.

Therefore, we skip the reverse bottom-row traversal.

Output:

```python
[1, 2, 3, 4, 8, 12, 11, 10, 9, 5, 6, 7]
```

---

### Dry Run 3 — Single Row

```python
matrix = [
    [1, 2, 3, 4]
]
```

Initially:

```python
top = 0
bottom = 0

left = 0
right = 3
```

After traversing the top row:

```python
result = [1, 2, 3, 4]

top = 1
```

Now:

```python
top <= bottom

# 1 <= 0 → False
```

There is no remaining bottom row.

If we blindly traverse backward, we would incorrectly
append previously visited elements.

Incorrect output without the boundary check:

```python
[1, 2, 3, 4, 3, 2, 1]
```

Correct output:

```python
[1, 2, 3, 4]
```

### Why Is This Check Required?

```python
if top <= bottom:
```

It prevents the same row from being traversed twice.

---

### Dry Run 4 — Single Column

```python
matrix = [
    [1],
    [2],
    [3],
    [4]
]
```

Initially:

```python
top = 0
bottom = 3

left = 0
right = 0
```

Top row traversal:

```python
result = [1]

top = 1
```

Right column traversal:

```python
result = [1, 2, 3, 4]

right = -1
```

Now:

```python
left <= right

# 0 <= -1 → False
```

There is no remaining left column.

Output:

```python
[1, 2, 3, 4]
```

### Why Is This Check Required?

```python
if left <= right:
```

It prevents the same column from being traversed twice.

---

### Dry Run 5 — Single Element

```python
matrix = [[7]]
```

Initially:

```python
top = 0
bottom = 0

left = 0
right = 0
```

The outer loop executes because:

```python
0 <= 0 and 0 <= 0

# True
```

The top row traversal adds 7.

The remaining traversals process no additional elements.

Output:

```python
[7]
```

---

### Why Do We Need Additional Boundary Checks?

The outer while-loop condition is evaluated only at the
beginning of each complete iteration.

However, boundaries change during that iteration.

After processing the top row, there may no longer be
a bottom row.

After processing the right column, there may no longer
be a left column.

Therefore, we must validate the remaining boundaries
before traversing in the opposite directions.

### Important Checks

```python
# Before traversing the bottom row
if top <= bottom:
```

```python
# Before traversing the left column
if left <= right:
```

---

### Why Is the Time Complexity O(m × n)?

The solution contains:

- One while loop.
- Four directional for loops.

Although the loops are nested, each element is added
to the result exactly once.

For a 4 × 4 matrix:

```text
Outer Layer:

4 + 3 + 3 + 2 = 12 elements

Inner Layer:

2 + 1 + 1 + 0 = 4 elements

Total:

12 + 4 = 16 elements
```

```text
4 × 4 = 16
```

For an m × n matrix:

```text
Total Elements Visited = m × n
```

Therefore:

```text
Time Complexity = O(m × n)
```

---

### Code — Optimal Approach

```python
class Solution:
    def spiralOrder(self, matrix: list[list[int]]) -> list[int]:
        rows, cols = len(matrix), len(matrix[0])

        top, bottom = 0, rows - 1
        left, right = 0, cols - 1

        result = []

        while top <= bottom and left <= right:

            # Traverse top row from left to right
            for col in range(left, right + 1):
                result.append(matrix[top][col])
            top += 1

            # Traverse right column from top to bottom
            for row in range(top, bottom + 1):
                result.append(matrix[row][right])
            right -= 1

            # Traverse bottom row from right to left
            if top <= bottom:
                for col in range(right, left - 1, -1):
                    result.append(matrix[bottom][col])
                bottom -= 1

            # Traverse left column from bottom to top
            if left <= right:
                for row in range(bottom, top - 1, -1):
                    result.append(matrix[row][left])
                left += 1

        return result
```

**Time Complexity:** O(m × n)

**Auxiliary Space Complexity:** O(1)

**Output Space Complexity:** O(m × n)

---

### Comparison of Both Approaches

| Feature | Visited Matrix | Four Boundaries |
|---------|----------------|-----------------|
| Time Complexity | O(m × n) | O(m × n) |
| Auxiliary Space | O(m × n) | O(1) |
| Output Space | O(m × n) | O(m × n) |
| Additional Matrix | Required | Not required |
| Direction Tracking | Direction array | Directional loops |
| Duplicate Prevention | Visited cells | Boundary shrinking |
| Input Modification | No | No |
| Rectangular Matrix | Supported | Supported |

### Key Takeaways

- Maintain four boundaries to represent unvisited elements.
- Keep the row fixed during horizontal traversal.
- Keep the column fixed during vertical traversal.
- Shrink each boundary immediately after processing it.
- Use `<=` to include the final remaining row, column or center.
- Check whether rows remain before traversing the bottom row.
- Check whether columns remain before traversing the left column.
- Avoid creating a visited matrix when boundaries are sufficient.
- Every element is processed exactly once.
- Exclude required output storage when discussing auxiliary space.

### Memory Trick

```text
RIGHT → DOWN → LEFT → UP
```

```text
TOP++ → RIGHT-- → BOTTOM-- → LEFT++
```

---

## Problem 2 — LC 48: Rotate Image

[LeetCode Problem](https://leetcode.com/problems/rotate-image/)

**Difficulty:** Medium

**Pattern:** Matrix Manipulation + Transpose + Reverse

### Problem

Given an `n × n` two-dimensional matrix representing an
image, rotate the image by 90 degrees clockwise.

The matrix must be modified in-place without allocating
another two-dimensional matrix.

### Example 1

```python
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]
```

Output:

```python
[
    [7, 4, 1],
    [8, 5, 2],
    [9, 6, 3]
]
```

### Example 2

```python
matrix = [
    [ 5,  1,  9, 11],
    [ 2,  4,  8, 10],
    [13,  3,  6,  7],
    [15, 14, 12, 16]
]
```

Output:

```python
[
    [15, 13,  2,  5],
    [14,  3,  4,  1],
    [12,  6,  8,  9],
    [16,  7, 10, 11]
]
```

### Example 3

```python
matrix = [[5]]
```

Output:

```python
[[5]]
```

---

### Brute Force — Additional Matrix

### Core Intuition

Calculate the new position of every element after rotating
the matrix by 90 degrees clockwise.

Store the elements in a separate matrix and copy the
result back into the original matrix.

### Rotation Formula

```text
(i, j) → (j, n - 1 - i)
```

```python
rotated[j][n - 1 - i] = matrix[i][j]
```

### How Do We Derive This Formula?

Consider:

```python
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]
```

After clockwise rotation:

```python
[
    [7, 4, 1],
    [8, 5, 2],
    [9, 6, 3]
]
```

Observe the movement of the first row.

| Element | Original Position | New Position |
|---------|-------------------|--------------|
| 1 | `(0, 0)` | `(0, 2)` |
| 2 | `(0, 1)` | `(1, 2)` |
| 3 | `(0, 2)` | `(2, 2)` |

The original first row becomes the last column.

Observe the second row.

| Element | Original Position | New Position |
|---------|-------------------|--------------|
| 4 | `(1, 0)` | `(0, 1)` |
| 5 | `(1, 1)` | `(1, 1)` |
| 6 | `(1, 2)` | `(2, 1)` |

The original second row becomes the middle column.

Observe the third row.

| Element | Original Position | New Position |
|---------|-------------------|--------------|
| 7 | `(2, 0)` | `(0, 0)` |
| 8 | `(2, 1)` | `(1, 0)` |
| 9 | `(2, 2)` | `(2, 0)` |

The original last row becomes the first column.

### Observation

```text
New Row = Original Column

New Column = n - 1 - Original Row
```

Therefore:

```python
new_row = j

new_col = n - 1 - i
```

### Complete Index Mapping

| Element | Original `(i, j)` | New `(j, n-1-i)` |
|---------|-------------------|-------------------|
| 1 | `(0, 0)` | `(0, 2)` |
| 2 | `(0, 1)` | `(1, 2)` |
| 3 | `(0, 2)` | `(2, 2)` |
| 4 | `(1, 0)` | `(0, 1)` |
| 5 | `(1, 1)` | `(1, 1)` |
| 6 | `(1, 2)` | `(2, 1)` |
| 7 | `(2, 0)` | `(0, 0)` |
| 8 | `(2, 1)` | `(1, 0)` |
| 9 | `(2, 2)` | `(2, 0)` |

---

### Brute Force Approach

1. Create a new matrix of size n × n.
2. Traverse every element of the original matrix.
3. Calculate the new position using the rotation formula.
4. Store each element at its corresponding new position.
5. Copy the rotated values back into the original matrix.

### Implementation

```python
class Solution:
    def rotate(self, matrix: list[list[int]]) -> None:
        n = len(matrix)

        rotated = [[0] * n for _ in range(n)]

        # Calculate rotated positions
        for i in range(n):
            for j in range(n):
                rotated[j][n - 1 - i] = matrix[i][j]

        # Copy values back into the original matrix
        for i in range(n):
            for j in range(n):
                matrix[i][j] = rotated[i][j]
```

### Brute Force Dry Run

```python
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]
```

Initially:

```python
rotated = [
    [0, 0, 0],
    [0, 0, 0],
    [0, 0, 0]
]
```

After processing row 0:

```python
[
    [0, 0, 1],
    [0, 0, 2],
    [0, 0, 3]
]
```

After processing row 1:

```python
[
    [0, 4, 1],
    [0, 5, 2],
    [0, 6, 3]
]
```

After processing row 2:

```python
[
    [7, 4, 1],
    [8, 5, 2],
    [9, 6, 3]
]
```

**Time Complexity:** O(n²)

**Space Complexity:** O(n²)

### Bottleneck

The brute-force solution requires an additional matrix
to store the rotated elements.

Although copying the result back modifies the original matrix,
the extra matrix violates the problem's in-place requirement.

We need to perform the transformation using constant
auxiliary space.

---

### Optimal Approach 1 — Transpose and Reverse

### Core Intuition

A 90-degree clockwise rotation can be decomposed into
two simpler matrix operations.

1. Transpose the matrix.
2. Reverse every individual row.

Both operations can be performed in-place.

### Mathematical Intuition

Original position:

```text
(i, j)
```

After transposition:

```text
(i, j) → (j, i)
```

After reversing each row:

```text
(j, i) → (j, n - 1 - i)
```

Final transformation:

```text
(i, j) → (j, n - 1 - i)
```

This is exactly the mathematical formula for a 90-degree
clockwise rotation.

---

### Step 1 — Transpose the Matrix

Original matrix:

```python
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]
```

Transpose formula:

```python
matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]
```

We swap positions across the main diagonal.

### Elements That Remain Unchanged During Transpose

```python
matrix[0][0]  # 1

matrix[1][1]  # 5

matrix[2][2]  # 9
```

These elements already satisfy:

```python
i == j
```

### Elements That Need Swapping

| Position 1 | Position 2 | Values |
|------------|------------|--------|
| `(1, 0)` | `(0, 1)` | 4 and 2 |
| `(2, 0)` | `(0, 2)` | 7 and 3 |
| `(2, 1)` | `(1, 2)` | 8 and 6 |

### Implementation

```python
n = len(matrix)

for i in range(n):
    for j in range(i):
        matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]
```

---

### Step 2 — Reverse Each Row

After transposing:

```python
matrix = [
    [1, 4, 7],
    [2, 5, 8],
    [3, 6, 9]
]
```

Reverse every row.

```python
for row in matrix:
    row.reverse()
```

Result:

```python
[
    [7, 4, 1],
    [8, 5, 2],
    [9, 6, 3]
]
```

The original matrix has now been rotated 90 degrees clockwise.

---

### Complete Dry Run — 3 × 3 Matrix

```python
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

n = 3
```

---

### Phase 1 — Transpose

#### Iteration 1

```python
i = 0

j in range(0)
```

There are no elements below the diagonal in the first row.

No swaps are required.

Matrix remains:

```python
[
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]
```

---

#### Iteration 2

```python
i = 1
j = 0
```

Swap:

```python
matrix[1][0], matrix[0][1] = matrix[0][1], matrix[1][0]
```

Values:

```text
4 ↔ 2
```

Updated matrix:

```python
[
    [1, 4, 3],
    [2, 5, 6],
    [7, 8, 9]
]
```

---

#### Iteration 3

```python
i = 2
j = 0
```

Swap:

```python
matrix[2][0], matrix[0][2] = matrix[0][2], matrix[2][0]
```

Values:

```text
7 ↔ 3
```

Updated matrix:

```python
[
    [1, 4, 7],
    [2, 5, 6],
    [3, 8, 9]
]
```

---

#### Iteration 4

```python
i = 2
j = 1
```

Swap:

```python
matrix[2][1], matrix[1][2] = matrix[1][2], matrix[2][1]
```

Values:

```text
8 ↔ 6
```

Updated matrix:

```python
[
    [1, 4, 7],
    [2, 5, 8],
    [3, 6, 9]
]
```

Transpose completed.

### Transpose Summary

| i | j | First Position | Second Position | Swapped Values |
|---|---|----------------|-----------------|----------------|
| 0 | — | — | — | None |
| 1 | 0 | `(1, 0)` | `(0, 1)` | 4 ↔ 2 |
| 2 | 0 | `(2, 0)` | `(0, 2)` | 7 ↔ 3 |
| 2 | 1 | `(2, 1)` | `(1, 2)` | 8 ↔ 6 |

Total swaps:

```text
n × (n - 1) / 2

3 × 2 / 2 = 3
```

---

### Phase 2 — Reverse Each Row

Current matrix:

```python
[
    [1, 4, 7],
    [2, 5, 8],
    [3, 6, 9]
]
```

#### Reverse Row 0

```python
matrix[0].reverse()
```

```text
[1, 4, 7] → [7, 4, 1]
```

Updated matrix:

```python
[
    [7, 4, 1],
    [2, 5, 8],
    [3, 6, 9]
]
```

#### Reverse Row 1

```python
matrix[1].reverse()
```

```text
[2, 5, 8] → [8, 5, 2]
```

Updated matrix:

```python
[
    [7, 4, 1],
    [8, 5, 2],
    [3, 6, 9]
]
```

#### Reverse Row 2

```python
matrix[2].reverse()
```

```text
[3, 6, 9] → [9, 6, 3]
```

### Final Matrix

```python
[
    [7, 4, 1],
    [8, 5, 2],
    [9, 6, 3]
]
```

The matrix is successfully rotated 90 degrees clockwise.

---

### Dry Run 2 — 4 × 4 Matrix

Original Matrix:

```python
matrix = [
    [ 5,  1,  9, 11],
    [ 2,  4,  8, 10],
    [13,  3,  6,  7],
    [15, 14, 12, 16]
]
```

### Transpose Operations

| i | j | Values Swapped |
|---|---|----------------|
| 1 | 0 | 2 ↔ 1 |
| 2 | 0 | 13 ↔ 9 |
| 2 | 1 | 3 ↔ 8 |
| 3 | 0 | 15 ↔ 11 |
| 3 | 1 | 14 ↔ 10 |
| 3 | 2 | 12 ↔ 7 |

After transpose:

```python
[
    [ 5,  2, 13, 15],
    [ 1,  4,  3, 14],
    [ 9,  8,  6, 12],
    [11, 10,  7, 16]
]
```

After reversing every row:

```python
[
    [15, 13,  2,  5],
    [14,  3,  4,  1],
    [12,  6,  8,  9],
    [16,  7, 10, 11]
]
```

---

### Dry Run 3 — Single Element

```python
matrix = [[5]]
```

```python
n = 1
```

Transpose:

```python
i = 0

j in range(0)
```

No swaps are required.

Reverse:

```python
[5] → [5]
```

Output:

```python
[[5]]
```

---

### Dry Run 4 — 2 × 2 Matrix

Original matrix:

```python
[
    [1, 2],
    [3, 4]
]
```

After transpose:

```python
[
    [1, 3],
    [2, 4]
]
```

After reversing each row:

```python
[
    [3, 1],
    [4, 2]
]
```

---

### Why Do We Use `range(i)`?

Consider:

```python
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]
```

If we traverse the entire matrix:

```python
for i in range(n):
    for j in range(n):
        matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]
```

At position `(0, 1)`:

```text
2 ↔ 4
```

When we later reach position `(1, 0)`:

```text
4 ↔ 2
```

The second swap undoes the first swap.

After completing the entire traversal, the matrix returns
to its original arrangement.

### Correct Approach

Traverse only one triangular region.

```python
for i in range(n):
    for j in range(i):
        matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]
```

This guarantees that every symmetric pair is swapped
exactly once.

---

### Why Reverse Each Row After Transposing?

Original element:

```python
matrix[i][j]
```

After transpose:

```text
(i, j) → (j, i)
```

The original row index has become the new column index.

Reversing the row transforms that column index into:

```python
n - 1 - i
```

Therefore:

```text
(i, j) → (j, n - 1 - i)
```

This completes a clockwise rotation.

---

### Why Not Use `matrix.reverse()` After Transpose?

Consider the transposed matrix:

```python
[
    [1, 4, 7],
    [2, 5, 8],
    [3, 6, 9]
]
```

Using:

```python
matrix.reverse()
```

Produces:

```python
[
    [3, 6, 9],
    [2, 5, 8],
    [1, 4, 7]
]
```

This is a 90-degree anticlockwise rotation.

For clockwise rotation, reverse the elements within
each individual row.

```python
for row in matrix:
    row.reverse()
```

---

### Code — Approach 1

```python
class Solution:
    def rotate(self, matrix: list[list[int]]) -> None:
        n = len(matrix)

        # Transpose the matrix
        for i in range(n):
            for j in range(i):
                matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]

        # Reverse every row in-place
        for row in matrix:
            row.reverse()
```

### Complexity Analysis

#### Transpose

Number of swaps:

```text
0 + 1 + 2 + ... + (n - 1)

= n × (n - 1) / 2

= O(n²)
```

#### Reverse Each Row

Each row contains n elements.

There are n rows.

```text
n × O(n) = O(n²)
```

#### Total Time Complexity

```text
O(n²) + O(n²)

= O(2n²)

= O(n²)
```

#### Space Complexity

Only loop variables and temporary swap values are required.

```text
O(1)
```

**Time Complexity:** O(n²)

**Space Complexity:** O(1)

---

### Optimal Approach 2 — Layer-by-Layer Four-Way Rotation

### Core Intuition

Instead of transposing and reversing the matrix, we can
directly move four corresponding elements into their
rotated positions.

Each rotation involves:

- One element from the top row.
- One element from the right column.
- One element from the bottom row.
- One element from the left column.

### Approach

1. Initialize the left and right boundaries of the outer layer.
2. Iterate through all four-element groups in the current layer.
3. Temporarily store the top element.
4. Move the left, bottom, right and saved top elements into
   their clockwise positions.
5. Shrink the boundaries and process the next inner layer.

### Rotation Order

```text
Top    → Right

Right  → Bottom

Bottom → Left

Left   → Top
```

To avoid overwriting values, perform the assignments in
the following order.

```text
Save Top

Left → Top

Bottom → Left

Right → Bottom

Saved Top → Right
```

---

### Dry Run

```python
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]
```

Initially:

```python
left = 0
right = 2
```

### Offset 0

Positions:

| Side | Position | Value |
|------|----------|-------|
| Top | `(0, 0)` | 1 |
| Right | `(0, 2)` | 3 |
| Bottom | `(2, 2)` | 9 |
| Left | `(2, 0)` | 7 |

Save the top value:

```python
temp = 1
```

Move left to top:

```python
matrix[0][0] = 7
```

Move bottom to left:

```python
matrix[2][0] = 9
```

Move right to bottom:

```python
matrix[2][2] = 3
```

Move saved top to right:

```python
matrix[0][2] = 1
```

Updated matrix:

```python
[
    [7, 2, 1],
    [4, 5, 6],
    [9, 8, 3]
]
```

---

### Offset 1

Positions:

| Side | Position | Value |
|------|----------|-------|
| Top | `(0, 1)` | 2 |
| Right | `(1, 2)` | 6 |
| Bottom | `(2, 1)` | 8 |
| Left | `(1, 0)` | 4 |

Movement:

```text
4 → Top

8 → Left

6 → Bottom

2 → Right
```

Updated matrix:

```python
[
    [7, 4, 1],
    [8, 5, 2],
    [9, 6, 3]
]
```

Shrink boundaries:

```python
left += 1

right -= 1
```

Now:

```python
left = 1
right = 1
```

The remaining center element does not require rotation.

Terminate the loop.

### Final Output

```python
[
    [7, 4, 1],
    [8, 5, 2],
    [9, 6, 3]
]
```

---

### Code — Approach 2

```python
class Solution:
    def rotate(self, matrix: list[list[int]]) -> None:
        n = len(matrix)

        left, right = 0, n - 1

        while left < right:

            for offset in range(right - left):

                # Save the top element
                top = matrix[left][left + offset]

                # Move left element to top
                matrix[left][left + offset] = matrix[right - offset][left]

                # Move bottom element to left
                matrix[right - offset][left] = matrix[right][right - offset]

                # Move right element to bottom
                matrix[right][right - offset] = matrix[left + offset][right]

                # Move saved top element to right
                matrix[left + offset][right] = top

            # Move to the next inner layer
            left += 1
            right -= 1
```

**Time Complexity:** O(n²)

**Space Complexity:** O(1)

---

### Comparison of All Approaches

| Feature | Additional Matrix | Transpose + Reverse | Layer-by-Layer |
|---------|-------------------|---------------------|----------------|
| Time Complexity | O(n²) | O(n²) | O(n²) |
| Auxiliary Space | O(n²) | O(1) | O(1) |
| Additional Matrix | Required | Not required | Not required |
| In-Place Requirement | Violated | Satisfied | Satisfied |
| Main Technique | Index mapping | Two transformations | Four-way rotation |
| Implementation | Easy | Simple | More complex |
| Index Calculations | Moderate | Minimal | Multiple offsets |
| Interview Preference | Initial explanation | Recommended | Alternative optimal solution |

### Key Takeaways

- Transpose converts rows into columns.
- Reverse each row after transposition for clockwise rotation.
- Reverse the row order after transposition for anticlockwise rotation.
- Traverse only one triangular region during transposition.
- Every symmetric position must be swapped exactly once.
- Diagonal elements remain unchanged during transposition.
- The center element of an odd-sized matrix remains fixed during rotation.
- Use tuple unpacking for in-place swapping.
- Use `.reverse()` to avoid unnecessary slicing.
- No return statement is required when modifying the matrix in-place.
- Both optimal approaches use constant auxiliary space.

### Memory Trick

```text
CLOCKWISE

TRANSPOSE → REVERSE EACH ROW
```

```text
ANTICLOCKWISE

TRANSPOSE → REVERSE ROW ORDER
```

```text
180 DEGREES

REVERSE ROW ORDER → REVERSE EACH ROW
```

---

# 7. Important Python Tricks

```python
# Find matrix dimensions
rows = len(matrix)
cols = len(matrix[0])

# Find square matrix size
n = len(matrix)

# Calculate total number of elements
total = rows * cols

# Initialize a matrix
matrix = [[0] * cols for _ in range(rows)]

# Initialize a visited matrix
visited = [[False] * cols for _ in range(rows)]

# Access first row
first_row = matrix[0]

# Access last row
last_row = matrix[-1]

# Access first column
first_col = [row[0] for row in matrix]

# Access last column
last_col = [row[-1] for row in matrix]

# Access a specific column
column = [row[j] for row in matrix]

# Traverse matrix row by row
for row in matrix:
    for num in row:
        print(num)

# Traverse with row and column indices
for i, row in enumerate(matrix):
    for j, num in enumerate(row):
        print(i, j, num)

# Initialize four boundaries
top, bottom = 0, rows - 1
left, right = 0, cols - 1

# Check if an unvisited region exists
valid = top <= bottom and left <= right

# Traverse from left to right
for col in range(left, right + 1):
    print(matrix[top][col])

# Traverse from top to bottom
for row in range(top, bottom + 1):
    print(matrix[row][right])

# Traverse from right to left
for col in range(right, left - 1, -1):
    print(matrix[bottom][col])

# Traverse from bottom to top
for row in range(bottom, top - 1, -1):
    print(matrix[row][left])

# Validate matrix coordinates
valid = 0 <= row < rows and 0 <= col < cols

# Swap two elements
matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]

# Traverse lower triangular matrix
for i in range(n):
    for j in range(i):
        print(matrix[i][j])

# Traverse upper triangular matrix
for i in range(n):
    for j in range(i + 1, n):
        print(matrix[i][j])

# In-place transpose of a square matrix
for i in range(n):
    for j in range(i):
        matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]

# Transpose using zip with additional space
transposed = [list(row) for row in zip(*matrix)]

# Reverse each row
for row in matrix:
    row.reverse()

# Reverse the order of rows
matrix.reverse()

# Reverse a specific row
matrix[i].reverse()

# Extract main diagonal of a square matrix
main_diagonal = [matrix[i][i] for i in range(n)]

# Extract secondary diagonal
secondary_diagonal = [matrix[i][n - 1 - i] for i in range(n)]

# Main diagonal condition
is_main_diagonal = i == j

# Secondary diagonal condition
is_secondary_diagonal = i + j == n - 1

# Main-diagonal grouping key
diagonal_key = i - j

# Anti-diagonal grouping key
anti_diagonal_key = i + j

# Calculate reverse index
reverse_index = n - 1 - i

# Calculate clockwise rotated position
new_row = j
new_col = n - 1 - i

# Calculate anticlockwise rotated position
new_row = n - 1 - j
new_col = i

# Calculate 180-degree rotated position
new_row = n - 1 - i
new_col = n - 1 - j

# Initialize clockwise directions
directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]

# Change direction clockwise
direction = (direction + 1) % 4

# Change direction anticlockwise
direction = (direction - 1) % 4

# Create independent copies of rows
copy_matrix = [row[:] for row in matrix]

# Sum of a particular row
row_sum = sum(matrix[i])

# Sum of a particular column
col_sum = sum(row[j] for row in matrix)

# Flatten matrix into a single list
flattened = [num for row in matrix for num in row]

# Convert 2D index into a 1D row-major index
index = i * cols + j

# Convert 1D index back into 2D coordinates
row = index // cols
col = index % cols

# Alternative conversion using divmod
row, col = divmod(index, cols)
```

---

# 8. Common Mistakes

| Mistake | Why It Fails | Correct Approach |
|---------|--------------|------------------|
| Confusing rows and columns | Accesses incorrect positions | Remember `matrix[row][col]` |
| Using `len(matrix)` for both dimensions | Fails for rectangular matrices | Maintain separate rows and columns |
| Initializing matrix using list multiplication | Rows share the same list object | Use list comprehension |
| Forgetting zero-based indexing | Causes out-of-bounds access | Last index is size minus one |
| Forgetting `+1` in forward range | Skips ending boundary | Use `range(left, right + 1)` |
| Forgetting `-1` in reverse range | Skips beginning boundary | Use `range(right, left - 1, -1)` |
| Forgetting negative step | Reverse loop performs no iterations | Specify step `-1` |
| Using `<` in Spiral Matrix outer loop | Skips center or remaining row | Use `<=` |
| Forgetting to shrink boundaries | Repeated elements or infinite loop | Update after each traversal |
| Shrinking before traversal | Skips a complete row or column | Traverse before shrinking |
| Missing bottom-row condition | Revisits single remaining row | Check `top <= bottom` |
| Missing left-column condition | Revisits single remaining column | Check `left <= right` |
| Using an additional visited matrix unnecessarily | Increases auxiliary space | Use four boundaries |
| Traversing entire matrix during transpose | Swaps every pair twice | Traverse one triangular region |
| Using `range(n)` for inner transpose loop | Undoes symmetric swaps | Use `range(i)` |
| Reversing matrix instead of individual rows | Rotates in the opposite direction | Reverse each row for clockwise rotation after transpose |
| Using slicing for in-place reversal | Allocates a new list | Use `.reverse()` |
| Assigning the return value of `.reverse()` | Replaces row with None | Call `.reverse()` directly |
| Reassigning the matrix variable | Caller may not see the modification | Modify original elements |
| Returning another matrix in LC 48 | Violates in-place requirement | Modify the original matrix |
| Accessing negative indices unintentionally | Python accesses elements from the end | Validate boundaries |
| Assuming every nested loop is O(n³) | Ignores actual number of operations | Count total elements processed |
| Counting output as auxiliary space | Misstates additional working memory | Report output and auxiliary space separately |
| Applying square transpose logic to rectangular matrix | Symmetric positions may not exist | Use appropriate dimensions |
| Counting the center twice in diagonal sum | Both diagonals share the center | Subtract center once for odd n |

---

# 9. Edge Cases Checklist

## General Matrix Manipulation

- [x] Single element matrix
- [x] Single row matrix
- [x] Single column matrix
- [x] Square matrix
- [x] Rectangular matrix
- [x] More rows than columns
- [x] More columns than rows
- [x] Matrix containing duplicate values
- [x] Matrix containing negative numbers
- [x] Matrix containing zeros
- [x] Odd-sized matrix
- [x] Even-sized matrix

## Spiral Matrix

- [x] Single remaining center element
- [x] Single remaining row
- [x] Single remaining column
- [x] Outer layer covers every element
- [x] Multiple inner layers
- [x] Top boundary crosses bottom
- [x] Left boundary crosses right
- [x] Prevent duplicate traversal
- [x] Include all four corners exactly once
- [x] Maintain correct clockwise direction
- [x] Original matrix remains unchanged

## Rotate Image

- [x] 1 × 1 matrix
- [x] 2 × 2 matrix
- [x] 3 × 3 matrix
- [x] 4 × 4 matrix
- [x] Odd-sized matrix with center element
- [x] Even-sized matrix without a single center
- [x] Symmetric matrix
- [x] Duplicate elements
- [x] Negative numbers
- [x] Zero values
- [x] Each symmetric pair swapped exactly once
- [x] Original matrix modified in-place
- [x] No additional two-dimensional matrix
- [x] Correct clockwise direction

### Important Test Cases — LC 54

| Input | Expected Output | Reason |
|-------|-----------------|--------|
| `[[1]]` | `[1]` | Single element |
| `[[1,2,3]]` | `[1,2,3]` | Single row |
| `[[1],[2],[3]]` | `[1,2,3]` | Single column |
| `[[1,2],[3,4]]` | `[1,2,4,3]` | 2 × 2 matrix |
| `[[1,2,3],[4,5,6]]` | `[1,2,3,6,5,4]` | Wide rectangular matrix |
| `[[1,2],[3,4],[5,6]]` | `[1,2,4,6,5,3]` | Tall rectangular matrix |
| `[[1,2,3],[4,5,6],[7,8,9]]` | `[1,2,3,6,9,8,7,4,5]` | Center element |
| `[[0,0],[0,0]]` | `[0,0,0,0]` | Duplicate values |
| `[[-1,-2],[-3,-4]]` | `[-1,-2,-4,-3]` | Negative elements |

### Important Test Cases — LC 48

| Input | Expected Matrix After Rotation | Reason |
|-------|--------------------------------|--------|
| `[[5]]` | `[[5]]` | Single element |
| `[[1,2],[3,4]]` | `[[3,1],[4,2]]` | 2 × 2 matrix |
| `[[1,2,3],[4,5,6],[7,8,9]]` | `[[7,4,1],[8,5,2],[9,6,3]]` | Standard example |
| `[[1,1],[1,1]]` | `[[1,1],[1,1]]` | Duplicate elements |
| `[[-1,-2],[-3,-4]]` | `[[-3,-1],[-4,-2]]` | Negative numbers |
| `[[0,1],[2,0]]` | `[[2,0],[0,1]]` | Zero elements |

### Useful Correctness Checks

#### Spiral Matrix

The output must contain exactly as many elements as
the input matrix.

```python
len(result) == rows * cols
```

For a complete correctness check, verify both the order
and occurrence count of elements.

#### Rotate Image

Rotating a matrix four times clockwise should restore
the original matrix.

```python
original = [row[:] for row in matrix]

solution = Solution()

for _ in range(4):
    solution.rotate(matrix)

assert matrix == original
```

This is a useful additional property test alongside
checking individual rotation results.

---

# 10. Complexity Cheat Sheet

| Problem / Technique | Time Complexity | Auxiliary Space |
|---------------------|-----------------|-----------------|
| Row-Wise Traversal | O(m × n) | O(1) |
| Column-Wise Traversal | O(m × n) | O(1) |
| Main Diagonal Traversal | O(min(m, n)) | O(1) |
| Both Diagonals of Square Matrix | O(n) | O(1) |
| Lower Triangle Traversal | O(n²) | O(1) |
| Upper Triangle Traversal | O(n²) | O(1) |
| LC 54 — Visited Matrix | O(m × n) | O(m × n) |
| LC 54 — Four Boundaries | O(m × n) | O(1) |
| LC 48 — Additional Matrix | O(n²) | O(n²) |
| LC 48 — Transpose + Reverse | O(n²) | O(1) |
| LC 48 — Layer-by-Layer Rotation | O(n²) | O(1) |
| Transpose with Additional Matrix | O(m × n) | O(m × n) for the new matrix |
| In-Place Square Transpose | O(n²) | O(1) |
| Horizontal Flip | O(m × n) | O(1) |
| Vertical Flip in Python | O(m) | O(1) |
| 180° Rotation | O(m × n) | O(1) |
| Diagonal Grouping | O(m × n) | O(m × n) |
| Flatten Matrix | O(m × n) | O(m × n) for the new list |

### Important Python Operation Complexities

| Operation | Time Complexity | Additional Space |
|-----------|-----------------|------------------|
| `len(matrix)` | O(1) | O(1) |
| `len(matrix[0])` | O(1) | O(1) |
| `matrix[i][j]` | O(1) | O(1) |
| `matrix[i][j] = value` | O(1) | O(1) |
| Tuple swapping | O(1) | O(1) |
| `result.append(value)` | O(1) amortized | O(1) amortized per element |
| `result.extend(row)` | O(n) | O(n) output growth |
| `row.reverse()` | O(n) | O(1) |
| `matrix.reverse()` | O(m) | O(1) |
| `row[::-1]` | O(n) | O(n) |
| `matrix[::-1]` | O(m) | O(m) |
| `matrix[:]` | O(m) | O(m) |
| `sum(row)` | O(n) | O(1) |
| `max(row)` | O(n) | O(1) |
| `[row[:] for row in matrix]` | O(m × n) | O(m × n) |
| `list(zip(*matrix))` | O(m × n) | O(m × n) |
| `range(start, stop, step)` creation | O(1) | O(1) |

---

## Why Is Spiral Matrix O(m × n)?

The algorithm processes the matrix in layers.

For an m × n matrix where both dimensions exceed one,
the outer layer contains:

```text
Top Row = n

Right Column = m - 1

Bottom Row = n - 1

Left Column = m - 2
```

Total:

```text
n + (m - 1) + (n - 1) + (m - 2)

= 2m + 2n - 4
```

After processing the outer layer, both dimensions shrink
by two.

The process continues until all remaining elements
have been visited.

Since each matrix element is processed exactly once:

```text
Time Complexity = O(m × n)
```

---

## Why Is Transpose O(n²) Even When Traversing Half?

Consider:

```python
for i in range(n):
    for j in range(i):
        pass
```

The inner loop executes:

```text
0 + 1 + 2 + 3 + ... + (n - 1)
```

Using the arithmetic series formula:

```text
n × (n - 1) / 2
```

Expanding:

```text
(n² - n) / 2
```

Ignoring constant factors and lower-order terms:

```text
O(n²)
```

Processing half the matrix reduces the number of
operations without changing the asymptotic complexity.

---

## Why Is Rotate Image O(n²) and Not O(n³)?

The implementation contains two independent phases.

### Phase 1 — Transpose

```python
for i in range(n):
    for j in range(i):
        matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]
```

Time Complexity:

```text
O(n²)
```

### Phase 2 — Reverse Rows

```python
for row in matrix:
    row.reverse()
```

Each reversal takes O(n).

There are n rows.

```text
O(n × n) = O(n²)
```

### Total Complexity

The two phases execute consecutively.

```text
O(n²) + O(n²)

= O(2n²)

= O(n²)
```

---

## Auxiliary Space vs Output Space

### Spiral Matrix

```python
result = []
```

The result contains every matrix element.

```text
Output Space = O(m × n)
```

The algorithm maintains only four boundaries and loop
variables for traversal.

```text
Auxiliary Space = O(1)
```

### Rotate Image

The original matrix is modified directly.

```text
Additional Output Matrix = None

Auxiliary Space = O(1)
```

### Interview Rule

Always clarify whether space complexity includes the
required output.

---

# 11. Formula Revision Cheat Sheet

| Concept | Formula |
|---------|---------|
| Number of Rows | `len(matrix)` |
| Number of Columns | `len(matrix[0])` |
| Total Elements | `rows * cols` |
| Access Element | `matrix[i][j]` |
| Last Row Index | `rows - 1` |
| Last Column Index | `cols - 1` |
| Top Boundary | `top = 0` |
| Bottom Boundary | `bottom = rows - 1` |
| Left Boundary | `left = 0` |
| Right Boundary | `right = cols - 1` |
| Valid Row | `0 <= i < rows` |
| Valid Column | `0 <= j < cols` |
| Spiral Loop Condition | `top <= bottom and left <= right` |
| Left to Right | `range(left, right + 1)` |
| Top to Bottom | `range(top, bottom + 1)` |
| Right to Left | `range(right, left - 1, -1)` |
| Bottom to Top | `range(bottom, top - 1, -1)` |
| Main Diagonal | `i == j` |
| Secondary Diagonal | `i + j == n - 1` |
| Lower Triangle | `i > j` |
| Upper Triangle | `i < j` |
| Main-Diagonal Group | `i - j` |
| Anti-Diagonal Group | `i + j` |
| Reverse Index | `n - 1 - i` |
| Transpose | `(i, j) → (j, i)` |
| 90° Clockwise | `(i, j) → (j, n - 1 - i)` |
| 90° Anticlockwise | `(i, j) → (n - 1 - j, i)` |
| 180° Rotation | `(i, j) → (n - 1 - i, n - 1 - j)` |
| Horizontal Flip | `(i, j) → (i, cols - 1 - j)` |
| Vertical Flip | `(i, j) → (rows - 1 - i, j)` |
| Number of Diagonals | `rows + cols - 1` |
| Strict Triangle Elements | `n * (n - 1) // 2` |
| Triangle Including Diagonal | `n * (n + 1) // 2` |
| Number of Spiral Layers | `(min(rows, cols) + 1) // 2` |
| Number of Rotation Layers | `n // 2` |
| 2D to 1D Index | `i * cols + j` |
| 1D to Row | `index // cols` |
| 1D to Column | `index % cols` |
| Clockwise Direction Change | `(direction + 1) % 4` |
| Anticlockwise Direction Change | `(direction - 1) % 4` |

---

## Matrix Direction Cheat Sheet

| Direction | Row Update | Column Update |
|-----------|------------|---------------|
| Right → | `row` | `col + 1` |
| Left ← | `row` | `col - 1` |
| Down ↓ | `row + 1` | `col` |
| Up ↑ | `row - 1` | `col` |
| Top Left ↖ | `row - 1` | `col - 1` |
| Top Right ↗ | `row - 1` | `col + 1` |
| Bottom Left ↙ | `row + 1` | `col - 1` |
| Bottom Right ↘ | `row + 1` | `col + 1` |

### Four-Directional Movement

```python
directions = [
    (0, 1),
    (1, 0),
    (0, -1),
    (-1, 0)
]
```

### Eight-Directional Movement

```python
directions = [
    (-1, -1),
    (-1, 0),
    (-1, 1),
    (0, -1),
    (0, 1),
    (1, -1),
    (1, 0),
    (1, 1)
]
```

### Neighbor Traversal Template

```python
for dr, dc in directions:
    new_row = row + dr
    new_col = col + dc

    if 0 <= new_row < rows and 0 <= new_col < cols:
        print(matrix[new_row][new_col])
```

This template is particularly useful for upcoming
BFS, DFS and grid-based graph problems.

---

## Converting Between 1D and 2D Indices

### Why Is This Useful?

Some matrix problems can be simplified by treating the
matrix as a logically flattened array.

This is particularly useful for binary search in a globally
sorted matrix.

### Example

```python
matrix = [
    [1,  2,  3,  4],
    [5,  6,  7,  8],
    [9, 10, 11, 12]
]
```

Logical flattened array:

```python
[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12]
```

### 2D to 1D Conversion

```python
index = row * cols + col
```

Example:

```python
row = 2
col = 1
cols = 4

index = 2 * 4 + 1

# 9
```

The element at `matrix[2][1]` is 10.

The element at flattened index 9 is also 10.

### 1D to 2D Conversion

```python
row = index // cols

col = index % cols
```

Example:

```python
index = 9
cols = 4

row = 9 // 4

# 2

col = 9 % 4

# 1
```

Alternative:

```python
row, col = divmod(index, cols)
```

### Index Mapping Table

| 1D Index | Row | Column | Value |
|----------|-----|--------|-------|
| 0 | 0 | 0 | 1 |
| 1 | 0 | 1 | 2 |
| 2 | 0 | 2 | 3 |
| 3 | 0 | 3 | 4 |
| 4 | 1 | 0 | 5 |
| 5 | 1 | 1 | 6 |
| 6 | 1 | 2 | 7 |
| 7 | 1 | 3 | 8 |
| 8 | 2 | 0 | 9 |
| 9 | 2 | 1 | 10 |
| 10 | 2 | 2 | 11 |
| 11 | 2 | 3 | 12 |

### Related Problem

- LC 74 — Search a 2D Matrix

---

# 12. Interview Follow-Up Questions

## Matrix Fundamentals

### How do you determine the dimensions of a matrix?

```python
rows = len(matrix)

cols = len(matrix[0])
```

This assumes the matrix contains at least one row.

### How would you handle an empty matrix?

If the problem allows empty input, validate it before
accessing the first row.

```python
if not matrix or not matrix[0]:
    return []
```

The appropriate return value depends on the problem.

### What is the difference between row and column traversal?

During row traversal, the row index remains fixed and
the column index changes.

During column traversal, the column index remains fixed
and the row index changes.

### Why is matrix traversal O(m × n)?

There are m rows and n columns.

Visiting every element exactly once requires m × n operations.

### Can every matrix problem be solved in-place?

No. It depends on the transformation, input representation,
required output and whether overwriting an element destroys
information that will be needed later.

### What is the difference between a square and rectangular matrix?

A square matrix has equal row and column counts.

A rectangular matrix may have different row and column counts.

This distinction is important for in-place transposition
and rotation.

### How would you prevent visiting the same cell twice?

Depending on the problem:

- Maintain a visited matrix.
- Modify the original matrix when permitted.
- Track four boundaries.
- Maintain a set of visited coordinates.
- Use a traversal order that guarantees unique visits.

### How can you traverse all neighboring cells?

Use direction vectors and validate each resulting coordinate
before accessing it.

```python
directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]

for dr, dc in directions:
    nr = row + dr
    nc = col + dc

    if 0 <= nr < rows and 0 <= nc < cols:
        print(matrix[nr][nc])
```

---

## LC 54 — Spiral Matrix

### Why do we use four boundaries?

The four boundaries represent the remaining unvisited
rectangular portion of the matrix.

After traversing a row or column, we shrink the corresponding
boundary to prevent duplicate visits.

### Why don't we need a visited matrix?

The spiral traversal follows a predictable pattern.

Once a boundary has been processed, no future traversal
needs to enter that row or column again.

The four boundaries provide sufficient information to
track the unvisited region.

### Why use `top <= bottom` instead of `top < bottom`?

When top equals bottom, exactly one row remains.

That row still needs to be traversed.

Using a strict inequality would skip it.

### Why use `left <= right` instead of `left < right`?

When left equals right, exactly one column remains.

The remaining column may contain unvisited elements.

### Why check boundaries again inside the while loop?

The outer loop checks the boundaries before processing
the current layer.

However, traversing the top row or right column changes
those boundaries during the iteration.

Additional checks prevent revisiting elements when only
one row or one column remains.

### Why don't we need an additional check before moving down?

After traversing the top row, the vertical traversal uses:

```python
range(top, bottom + 1)
```

If no rows remain, Python produces an empty range.

The matrix access inside the loop never executes.

### Why do we need a check before moving left?

If we just processed the last remaining row, the bottom
boundary may still point to that same row.

Without checking `top <= bottom`, we could traverse it
again in reverse order.

### Why do we need a check before moving up?

If we just processed the last remaining column, the left
boundary may still point to that same column.

Without checking `left <= right`, we could revisit
elements while moving upward.

### Why do we update the boundary immediately after traversal?

The next traversal must start from the remaining unvisited
region.

For example, after processing the top row, the top-right
corner has already been visited.

Incrementing top prevents that corner from appearing again
during the right-column traversal.

### Why is the time complexity O(m × n) despite multiple loops?

Each directional loop processes a different group of
unvisited elements.

Every element is added to the result exactly once.

The total number of element visits is m × n.

### Is the space complexity O(1) or O(m × n)?

Both descriptions can be correct depending on what is counted.

```text
Auxiliary Space = O(1)

Required Output Space = O(m × n)

Total Additional Space Including Output = O(m × n)
```

### Does the algorithm work for rectangular matrices?

Yes.

The row boundaries and column boundaries are maintained
independently.

Therefore, the number of rows does not need to equal
the number of columns.

### Does the algorithm work when the matrix contains duplicates?

Yes.

Traversal is controlled by coordinates and boundaries.

The values themselves do not determine whether a cell
has already been visited.

### Can we terminate using the total number of elements?

Yes.

We could track how many elements have been processed and
stop when the count reaches `rows * cols`.

However, boundary updates and duplicate-prevention checks
would still need to be handled carefully.

### How would you generate a spiral matrix instead of reading it?

Use the same four-boundary technique.

Replace each append operation with an assignment to the
corresponding matrix position and increment a counter.

```python
matrix[top][col] = value

value += 1
```

This is the main idea behind LC 59 — Spiral Matrix II.

### How would you traverse the matrix anticlockwise?

Change the traversal order.

```text
Top to Bottom

Left to Right

Bottom to Top

Right to Left
```

The corresponding boundaries must be updated after each
directional traversal.

### How many layers are present in a matrix?

For a nonempty m × n matrix, including a final partial layer:

```python
layers = (min(rows, cols) + 1) // 2
```

Example:

```text
3 × 3 → 2 layers

4 × 4 → 2 layers

5 × 5 → 3 layers

3 × 6 → 2 layers

1 × 5 → 1 layer
```

### How would you prove correctness?

At the beginning of every iteration, the four boundaries
describe exactly the remaining unvisited region.

Each directional traversal visits one unprocessed side
of that region and removes it by updating the boundary.

The additional checks prevent duplicate traversal when
the remaining region contains only one row or column.

When the boundaries cross, no unvisited elements remain.

Therefore, every element is visited exactly once in
clockwise spiral order.

---

## LC 48 — Rotate Image

### Why does transpose followed by reversing each row work?

Transposition transforms:

```text
(i, j) → (j, i)
```

Reversing each row transforms:

```text
(j, i) → (j, n - 1 - i)
```

Combining both gives:

```text
(i, j) → (j, n - 1 - i)
```

This is the exact coordinate transformation for a
90-degree clockwise rotation.

### Why do we traverse only half the matrix during transpose?

Each position has a symmetric partner across the main diagonal.

Swapping both positions once completes their transformation.

Visiting both triangular regions would swap each pair twice
and restore the original values.

### Can we use the upper triangle instead of the lower triangle?

Yes.

Lower triangle:

```python
for i in range(n):
    for j in range(i):
        matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]
```

Upper triangle:

```python
for i in range(n):
    for j in range(i + 1, n):
        matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]
```

Both produce the same result.

### Why don't we swap diagonal elements?

Every diagonal element satisfies:

```python
i == j
```

Therefore:

```python
matrix[i][j] == matrix[j][i]
```

Swapping it with itself provides no benefit.

### Do diagonal elements remain unchanged after the complete rotation?

Only during the transpose phase.

Reversing each row subsequently moves most diagonal elements.

For an odd-sized square matrix, the center element remains
in the same position after rotation.

### Why use `.reverse()` instead of slicing?

```python
row.reverse()
```

Modifies the existing row with O(1) auxiliary space.

```python
row[::-1]
```

Creates another list requiring O(n) additional space.

### What is the difference between `matrix.reverse()` and `row.reverse()`?

`matrix.reverse()` reverses the order of rows.

`row.reverse()` reverses the elements inside an individual row.

After transposition, these operations produce opposite
rotation directions.

### Can we reverse first and then transpose?

Yes.

For clockwise rotation:

```python
matrix.reverse()

# Then transpose
```

For anticlockwise rotation:

```python
for row in matrix:
    row.reverse()

# Then transpose
```

The order of operations determines which reversal is required.

### How would you rotate the matrix anticlockwise?

Transpose the matrix and reverse the order of rows.

```python
n = len(matrix)

for i in range(n):
    for j in range(i):
        matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]

matrix.reverse()
```

### How would you rotate the matrix by 180 degrees?

Reverse the order of rows and reverse every individual row.

```python
matrix.reverse()

for row in matrix:
    row.reverse()
```

### How would you rotate the matrix K times?

Every four clockwise rotations restore the original matrix.

```python
k %= 4
```

| K % 4 | Required Rotation |
|-------|-------------------|
| 0 | No rotation |
| 1 | 90° Clockwise |
| 2 | 180° |
| 3 | 90° Anticlockwise |

This eliminates unnecessary rotations.

### How would you rotate a rectangular matrix?

For an m × n matrix, create an n × m result matrix.

The clockwise formula becomes:

```python
rotated[j][rows - 1 - i] = matrix[i][j]
```

Implementation:

```python
def rotateRectangle(matrix):
    rows = len(matrix)
    cols = len(matrix[0])

    rotated = [[0] * rows for _ in range(cols)]

    for i in range(rows):
        for j in range(cols):
            rotated[j][rows - 1 - i] = matrix[i][j]

    return rotated
```

Time Complexity: O(m × n)

Space Complexity: O(m × n)

### Can we rotate without using transpose?

Yes.

We can rotate the matrix layer by layer using four-way
cyclic swaps.

This also requires O(n²) time and O(1) auxiliary space.

### Why is `range(i)` sufficient?

For each row i, all column positions smaller than i
belong to the lower triangular region.

```text
j < i
```

Every symmetric pair has exactly one position in that region.

### Why is the time complexity O(n²)?

The transpose performs approximately half of n² swaps.

The reversal phase processes n rows containing n elements each.

Both phases are quadratic and execute consecutively.

```text
O(n²) + O(n²) = O(n²)
```

### Can we improve the time complexity below O(n²)?

For an explicitly stored arbitrary square matrix, rotation
moves all elements except a possible center element.

Processing the required positions takes at least Ω(n²)
time in the worst case.

Therefore, the O(n²) solution is asymptotically optimal.

### Why don't we return the matrix?

The problem requires modifying the original matrix in-place.

Python lists are mutable, so changes to their elements
are visible to the caller.

The method returns None implicitly.

### What happens if we use `matrix = rotated`?

This changes only the local reference inside the function.

The caller's original matrix remains unchanged.

To satisfy LC 48, modify the original matrix directly.

### How can we prove the algorithm is correct?

Every original element at position `(i, j)` moves to
position `(j, i)` after transposition.

Reversing the corresponding row moves it to
`(j, n - 1 - i)`.

Since this transformation is exactly the required clockwise
rotation for every element, the entire resulting matrix
is correct.

---

# 13. Practice Tracker

## Completed Problems

- [x] [LC 54 — Spiral Matrix](https://leetcode.com/problems/spiral-matrix/) — Medium
- [x] [LC 48 — Rotate Image](https://leetcode.com/problems/rotate-image/) — Medium

## Approaches Covered

### LC 54 — Spiral Matrix

- [x] Direction Simulation
- [x] Visited Matrix Approach
- [x] Four Boundary Technique
- [x] Boundary Shrinking
- [x] Clockwise Traversal
- [x] Forward and Reverse Ranges
- [x] Single Row Handling
- [x] Single Column Handling
- [x] Center Element Handling
- [x] Rectangular Matrix Traversal
- [x] Constant Auxiliary Space Optimization

### LC 48 — Rotate Image

- [x] Additional Matrix Approach
- [x] Rotation Index Mapping
- [x] Matrix Transposition
- [x] Lower Triangle Traversal
- [x] Upper Triangle Traversal
- [x] Transpose + Reverse Each Row
- [x] Layer-by-Layer Four-Way Rotation
- [x] Clockwise Rotation
- [x] Anticlockwise Rotation
- [x] 180-Degree Rotation
- [x] In-Place Modification
- [x] Constant Auxiliary Space Optimization

## Additional Problems for Revision

| Problem | Difficulty | Concept |
|---------|------------|---------|
| [LC 59 — Spiral Matrix II](https://leetcode.com/problems/spiral-matrix-ii/) | Medium | Boundary Shrinking + Counter |
| [LC 885 — Spiral Matrix III](https://leetcode.com/problems/spiral-matrix-iii/) | Medium | Direction Simulation |
| [LC 2326 — Spiral Matrix IV](https://leetcode.com/problems/spiral-matrix-iv/) | Medium | Spiral Traversal + Linked List |
| [LC 73 — Set Matrix Zeroes](https://leetcode.com/problems/set-matrix-zeroes/) | Medium | In-Place Marking |
| [LC 498 — Diagonal Traverse](https://leetcode.com/problems/diagonal-traverse/) | Medium | Diagonal Traversal |
| [LC 1424 — Diagonal Traverse II](https://leetcode.com/problems/diagonal-traverse-ii/) | Medium | Diagonal Grouping |
| [LC 1329 — Sort the Matrix Diagonally](https://leetcode.com/problems/sort-the-matrix-diagonally/) | Medium | HashMap + Diagonal Sorting |
| [LC 74 — Search a 2D Matrix](https://leetcode.com/problems/search-a-2d-matrix/) | Medium | Binary Search + Index Mapping |
| [LC 240 — Search a 2D Matrix II](https://leetcode.com/problems/search-a-2d-matrix-ii/) | Medium | Staircase Search |
| [LC 289 — Game of Life](https://leetcode.com/problems/game-of-life/) | Medium | In-Place State Encoding |
| [LC 1861 — Rotating the Box](https://leetcode.com/problems/rotating-the-box/) | Medium | Rotation + Two Pointers |
| [LC 1914 — Cyclically Rotating a Grid](https://leetcode.com/problems/cyclically-rotating-a-grid/) | Medium | Layer-by-Layer Rotation |
| [LC 1314 — Matrix Block Sum](https://leetcode.com/problems/matrix-block-sum/) | Medium | 2D Prefix Sum |
| [LC 304 — Range Sum Query 2D - Immutable](https://leetcode.com/problems/range-sum-query-2d-immutable/) | Medium | 2D Prefix Sum |
| [LC 1074 — Number of Submatrices That Sum to Target](https://leetcode.com/problems/number-of-submatrices-that-sum-to-target/) | Hard | Matrix Compression + Prefix Sum |

---

# 14. Final Revision Before Interview

## Pattern Recognition Checklist

Before writing code, ask yourself:

- [ ] Is the matrix square or rectangular?
- [ ] How many rows and columns are present?
- [ ] Does the problem require in-place modification?
- [ ] Am I allowed to create an additional matrix?
- [ ] Do I need to visit every element exactly once?
- [ ] Can I eliminate complete rows or columns?
- [ ] Can I use four boundaries?
- [ ] Which index remains fixed during traversal?
- [ ] Which index should increase or decrease?
- [ ] Are my range endpoints inclusive or exclusive?
- [ ] Do I need to handle a single remaining row?
- [ ] Do I need to handle a single remaining column?
- [ ] Could a center element remain unprocessed?
- [ ] Can I use a transpose operation?
- [ ] Am I swapping each symmetric pair exactly once?
- [ ] Should I reverse the elements or the row order?
- [ ] Can I derive the new coordinate mathematically?
- [ ] Does the problem involve diagonals?
- [ ] Does the problem involve neighboring cells?
- [ ] Can I eliminate an additional visited matrix?
- [ ] Have I considered negative indexing in Python?
- [ ] Am I creating unnecessary temporary lists?
- [ ] Have I distinguished auxiliary space from output space?

---

## Quick Problem Comparison

| Feature | LC 54 — Spiral Matrix | LC 48 — Rotate Image |
|---------|-----------------------|----------------------|
| Main Objective | Return spiral traversal | Rotate matrix |
| Matrix Type | Rectangular or Square | Square |
| Main Technique | Four Boundaries | Transpose + Reverse |
| Traversal | Layer by layer | Triangular traversal |
| Input Modification | No | Yes |
| Additional Matrix | Not required | Not required |
| Direction Control | Four directions | Coordinate transformation |
| Boundary Variables | Top, Bottom, Left, Right | Matrix size |
| Main Loop | While + directional loops | Nested loops |
| Center Element | Must be visited | Remains fixed for odd n |
| Duplicate Prevention | Shrink boundaries | Traverse one triangle |
| Return Value | List | None |
| Time Complexity | O(m × n) | O(n²) |
| Auxiliary Space | O(1) | O(1) |
| Output Space | O(m × n) | No separate output |

---

## Connection with Previous Patterns

| Problem | Pattern | Core Information Maintained |
|---------|---------|-----------------------------|
| LC 49 | HashMap | Grouping keys |
| LC 128 | HashSet | Sequence starting points |
| LC 238 | Prefix and Suffix | Products before and after each element |
| LC 36 | HashSet | Row, column and box constraints |
| LC 560 | Prefix Sum | Frequency of previous sums |
| LC 974 | Prefix Sum + Modulo | Frequency of remainders |
| LC 525 | Prefix Balance | Earliest index |
| LC 1094 | Difference Array | Changes at interval boundaries |
| LC 53 | Kadane's Algorithm | Best ending sum |
| LC 152 | Modified Kadane's | Maximum and minimum ending products |
| LC 54 | Matrix Traversal | Four unvisited boundaries |
| LC 48 | Matrix Transformation | Symmetric indices and reversal |

### Important Observation

Several DSA patterns involve eliminating unnecessary work
by maintaining only the information required for future
operations.

In Prefix Sum problems, we maintain useful historical sums.

In Kadane's Algorithm, we maintain the best ending state.

In Spiral Matrix, we maintain the boundaries of the remaining
unvisited region.

In Rotate Image, we use symmetric positions to eliminate
the need for an additional matrix.

---

## How to Explain the Approach in an Interview

### LC 54 — Spiral Matrix

My initial approach would be to simulate the spiral traversal
using a direction array and a visited matrix.

I would start from the top-left corner and move right,
down, left and up, changing direction whenever the next
cell is outside the matrix or has already been visited.

This would take O(m × n) time and O(m × n) auxiliary space.

However, I noticed that after traversing a complete row
or column, I never need to visit it again.

Therefore, I can maintain four boundaries representing
the remaining unvisited region.

I initialize the top and left boundaries to zero and
the bottom and right boundaries to the last valid indices.

First, I traverse the top row from left to right and
increment the top boundary.

Then I traverse the right column from top to bottom
and decrement the right boundary.

Before traversing the bottom row, I verify that an
unvisited row still exists.

Similarly, before traversing the left column, I verify
that an unvisited column still exists.

These checks prevent duplicate elements when the matrix
contains a single remaining row or column.

I continue this process until the boundaries cross.

Since every element is visited exactly once, the time
complexity is O(m × n), and the auxiliary space complexity
is O(1), excluding the required output array.

---

### LC 48 — Rotate Image

My initial approach would be to create another matrix
and calculate the rotated position of every element.

For a 90-degree clockwise rotation, an element at position
`(i, j)` moves to `(j, n - 1 - i)`.

Although this approach takes O(n²) time, it requires an
additional O(n²) matrix.

Since the problem requires an in-place solution, I can
break the rotation into two simpler transformations.

First, I transpose the matrix by swapping every element
below the main diagonal with its corresponding symmetric
element above the diagonal.

I traverse only one triangular region because traversing
the entire matrix would swap every pair twice.

After transposition, I reverse each individual row.

Mathematically, transposition changes the position from
`(i, j)` to `(j, i)`.

Reversing that row changes the position to
`(j, n - 1 - i)`.

This is exactly the required clockwise rotation.

Both operations are performed in-place, giving me
O(n²) time complexity and O(1) auxiliary space.

---

### LC 48 — Alternative Layer-by-Layer Explanation

Another way to solve this problem is to directly rotate
four corresponding elements at a time.

I maintain two boundaries representing the current
square layer.

For each offset within that layer, I identify the
corresponding top, right, bottom and left positions.

I temporarily store the top element, move the left element
to the top, the bottom element to the left, the right element
to the bottom and finally the saved top element to the right.

Once the current layer has been rotated, I shrink both
boundaries and process the next inner layer.

I stop when the boundaries meet or cross because a single
center element does not need to move.

Each movable element is processed once, giving me
O(n²) time complexity and O(1) auxiliary space.

---

# 15. Final Memory Tricks

## Trick 1 — Remember Row and Column Movement

```text
Horizontal Movement → Change Column

Vertical Movement → Change Row

Diagonal Movement → Change Both
```

```python
# Horizontal
matrix[fixed_row][changing_col]

# Vertical
matrix[changing_row][fixed_col]
```

---

## Trick 2 — Four Boundaries

```python
top, bottom = 0, rows - 1

left, right = 0, cols - 1
```

Remember:

```text
TOP    → First unvisited row

BOTTOM → Last unvisited row

LEFT   → First unvisited column

RIGHT  → Last unvisited column
```

---

## Trick 3 — Spiral Traversal Order

```text
RIGHT → DOWN → LEFT → UP
```

Boundary updates:

```python
top += 1

right -= 1

bottom -= 1

left += 1
```

Remember:

```text
Complete a side → Shrink that side.
```

---

## Trick 4 — Spiral Matrix Boundary Checks

```python
# Continue while rows and columns remain
while top <= bottom and left <= right:
    pass  # Replace with traversal logic
```

Additional checks:

```python
# Before moving from right to left
if top <= bottom:
    pass
```

```python
# Before moving from bottom to top
if left <= right:
    pass
```

Remember:

```text
Bottom Row → Check Remaining Rows

Left Column → Check Remaining Columns
```

---

## Trick 5 — Forward and Reverse Range

Forward traversal:

```python
range(start, end + 1)
```

Reverse traversal:

```python
range(end, start - 1, -1)
```

Remember:

```text
Forward Inclusive → Add 1 to stop.

Reverse Inclusive → Subtract 1 from stop.

Reverse Direction → Step must be -1.
```

---

## Trick 6 — Transpose Formula

```python
matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]
```

Remember:

```text
Rows become columns.

Columns become rows.

Swap across the main diagonal.
```

---

## Trick 7 — Traverse Only One Triangle

Lower triangle:

```python
for i in range(n):
    for j in range(i):
        pass
```

Upper triangle:

```python
for i in range(n):
    for j in range(i + 1, n):
        pass
```

Remember:

```text
Swap once → Transpose.

Swap twice → Original matrix.
```

---

## Trick 8 — Clockwise vs Anticlockwise Rotation

### 90° Clockwise

```python
# Transpose
for i in range(n):
    for j in range(i):
        matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]

# Reverse each row
for row in matrix:
    row.reverse()
```

### 90° Anticlockwise

```python
# Transpose
for i in range(n):
    for j in range(i):
        matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]

# Reverse row order
matrix.reverse()
```

### 180° Rotation

```python
matrix.reverse()

for row in matrix:
    row.reverse()
```

Remember:

```text
CLOCKWISE

Transpose + Reverse Each Row

ANTICLOCKWISE

Transpose + Reverse Row Order

180 DEGREES

Reverse Both Directions
```

---

## Trick 9 — Diagonal Identification

```python
# Main diagonal
i == j

# Secondary diagonal
i + j == n - 1

# Lower triangle
i > j

# Upper triangle
i < j

# Same main-diagonal direction
i - j

# Same anti-diagonal direction
i + j
```

Remember:

```text
Main Diagonal → Equal Indices

Secondary Diagonal → Sum Equals n - 1

Parallel Main Diagonals → Constant Difference

Parallel Anti-Diagonals → Constant Sum
```

---

## Trick 10 — In-Place Reversal

Correct:

```python
row.reverse()
```

Incorrect:

```python
row = row.reverse()
```

Additional space:

```python
row = row[::-1]
```

Remember:

```text
reverse() → Modify Existing List

[::-1] → Create Reversed Copy

reversed() → Return Reverse Iterator
```

---

## Trick 11 — Convert Between 1D and 2D Indices

```python
# 2D to 1D
index = row * cols + col

# 1D to 2D
row = index // cols
col = index % cols
```

Remember:

```text
Division → Row

Remainder → Column
```

---

## Trick 12 — Recognize the Pattern Immediately

| Problem Clue | Think About |
|--------------|-------------|
| Spiral order | Four Boundaries |
| Layer-by-layer traversal | Boundary Shrinking |
| Generate spiral matrix | Four Boundaries + Counter |
| Rotate clockwise | Transpose + Reverse Each Row |
| Rotate anticlockwise | Transpose + Reverse Row Order |
| Rotate 180 degrees | Reverse Both Directions |
| Rows become columns | Transpose |
| Same diagonal | Row - Column |
| Same anti-diagonal | Row + Column |
| Sorted flattened matrix | Binary Search |
| Row-wise and column-wise sorted | Staircase Search |
| Entire row or column becomes zero | In-Place Marking |
| Connected cells | DFS / BFS |
| Shortest unweighted grid path | BFS |
| Repeated rectangular sum queries | 2D Prefix Sum |
| Number of paths | Dynamic Programming |
| Movement simulation | Direction Vectors |

---

## Final Pattern Summary

| Problem | Core Learning |
|---------|---------------|
| LC 54 — Spiral Matrix | Maintain four boundaries and eliminate completed rows and columns |
| LC 48 — Rotate Image | Decompose rotation into transpose and in-place reversal |

### Five Essential Formulas to Remember

```python
# 1. Spiral Matrix Initialization
top, bottom = 0, rows - 1
left, right = 0, cols - 1

# 2. Spiral Matrix Termination
valid = top <= bottom and left <= right

# 3. Matrix Transpose
matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]

# 4. Clockwise Rotation Mapping
new_row, new_col = j, n - 1 - i

# 5. Reverse Index
reverse_index = n - 1 - i
```

### One-Line Revision

> Matrix manipulation is primarily about controlling row and column indices.
>
> Horizontal traversal changes the column while keeping the row fixed.
>
> Vertical traversal changes the row while keeping the column fixed.
>
> Spiral Matrix uses four shrinking boundaries to avoid revisiting elements.
>
> Transposition swaps symmetric positions across the main diagonal.
>
> Traversing only one triangular region prevents duplicate swaps.
>
> Clockwise rotation is achieved by transposing the matrix and reversing each row.
>
> Anticlockwise rotation is achieved by transposing the matrix and reversing the row order.
>
> In-place transformations eliminate unnecessary additional matrices.
>
> Always count the total number of elements processed when calculating time complexity.

---
