# Pattern 07 – Stack & Monotonic Stack

## 📚 Table of Contents

1. [Introduction](#1-introduction)
2. [Types of Stacks](#2-types-of-stacks)
3. [How to Identify Stack Problems](#3-how-to-identify-stack-problems)
4. [Monotonic Stack Variations](#4-monotonic-stack-variations)
5. [Python Concepts and Operations](#5-python-concepts-and-operations)
6. [Problems Practiced](#6-problems-practiced)
7. [Important Python Tricks](#7-important-python-tricks)
8. [Common Mistakes](#8-common-mistakes)
9. [Important Edge Cases](#9-important-edge-cases)
10. [Time and Space Complexity Cheat Sheet](#10-time-and-space-complexity-cheat-sheet)
11. [Important Formulas and Templates](#11-important-formulas-and-templates)
12. [Interview Follow-up Questions](#12-interview-follow-up-questions)
13. [Practice Tracker](#13-practice-tracker)
14. [Final Revision Cheat Sheet](#14-final-revision-cheat-sheet)
15. [Memory Tricks](#15-memory-tricks)

---

# 1. Introduction

## What is a Stack?

A Stack is a linear data structure that follows the **LIFO (Last In, First Out)** principle.

The last element inserted into the stack is the first element removed.

### Example

```text
Push(10) → [10]
Push(20) → [10, 20]
Push(30) → [10, 20, 30]

Pop()    → 30
Stack    → [10, 20]

Top()    → 20
Stack    → [10, 20]
```

## Why Do We Use a Stack?

- To access the most recently encountered element.
- To maintain historical information.
- To process nested expressions.
- To evaluate mathematical expressions.
- To find nearest greater or smaller elements.
- To eliminate unnecessary comparisons.
- To restore previous states.
- To optimize certain O(n²) solutions into O(n).

## Real-World Applications

- Browser history.
- Undo and redo operations.
- Function call stack.
- Expression evaluation.
- Parentheses matching.
- Backtracking.
- Depth First Search.
- Compiler syntax parsing.

## Basic Stack Operations

| Operation | Description | Time Complexity |
|---|---|---|
| Push | Insert an element | O(1) amortized |
| Pop | Remove the top element | O(1) amortized |
| Peek / Top | Retrieve the top element | O(1) |
| Is Empty | Check whether the stack is empty | O(1) |
| Size | Retrieve the number of elements | O(1) |
| Search | Find an arbitrary element | O(n) |
| Minimum | Find the minimum using `min()` | O(n) |
| Maximum | Find the maximum using `max()` | O(n) |

---

# 2. Types of Stacks

## 2.1 Normal Stack

A normal stack maintains elements according to their insertion order using LIFO.

### When to Use

- Expression evaluation.
- Nested parentheses.
- String decoding.
- Undo operations.
- Reversing elements.
- Maintaining previous states.

### Example

```text
Input = [5, 2, 8, 1]

Stack = [5, 2, 8, 1]

Pop order = 1, 8, 2, 5
```

### Problems

- 150. Evaluate Reverse Polish Notation
- 394. Decode String
- 20. Valid Parentheses

---

## 2.2 Auxiliary Stack

An additional stack maintains information about the current state of another stack.

### When to Use

- Retrieve minimum in O(1).
- Retrieve maximum in O(1).
- Maintain historical information.
- Restore previous values after removing elements.

### Example

```text
Actual Stack  = [5, 3, 7, 2, 8]
Minimum Stack = [5, 3, 3, 2, 2]
Maximum Stack = [5, 5, 7, 7, 8]
```

### Important Formulas

```text
Current Minimum = min(value, previousMinimum)

Current Maximum = max(value, previousMaximum)
```

### Problems

- 155. Min Stack
- 716. Max Stack

---

## 2.3 Monotonic Increasing Stack

A stack that maintains elements in increasing or non-decreasing order from bottom to top.

### Example

```text
Stack = [1, 3, 5, 7, 9]
```

When a smaller element arrives, larger elements are removed until the required order is restored.

### When to Use

- Next Smaller Element.
- Previous Smaller Element.
- Largest Rectangle in Histogram.
- Sum of Subarray Minimums.
- Finding minimum boundaries.

### Example

```text
Input = [3, 1, 4, 2]

Read 3 → [3]
Read 1 → [1]
Read 4 → [1, 4]
Read 2 → [1, 2]
```

---

## 2.4 Monotonic Decreasing Stack

A stack that maintains elements in decreasing or non-increasing order from bottom to top.

### Example

```text
Stack = [9, 7, 5, 3, 1]
```

When a greater element arrives, smaller elements are removed until the required order is restored.

### When to Use

- Next Greater Element.
- Previous Greater Element.
- Daily Temperatures.
- Online Stock Span.
- Sum of Subarray Maximums.
- Maximum Width Ramp candidate selection.

### Example

```text
Input = [3, 1, 4, 2]

Read 3 → [3]
Read 1 → [3, 1]
Read 4 → [4]
Read 2 → [4, 2]
```

---

## 2.5 Simulation Stack

A simulation stack maintains surviving elements after applying problem-specific interactions.

### When to Use

- Asteroid collisions.
- Adjacent character removal.
- Element cancellation.
- Chain reactions.

### Example

```text
Input = [5, 10, -5]

5   → [5]
10  → [5, 10]
-5  → [5, 10]

Output = [5, 10]
```

### Problems

- 735. Asteroid Collision
- 1047. Remove All Adjacent Duplicates In String
- 1209. Remove All Adjacent Duplicates in String II

---

## Stack Pattern Comparison

| Pattern | Purpose | Information Stored |
|---|---|---|
| Normal Stack | Process recent elements | Values |
| Auxiliary Stack | Maintain historical information | Minimums or maximums |
| Tuple Stack | Store related information together | Value and additional state |
| Increasing Stack | Find smaller elements | Values or indices |
| Decreasing Stack | Find greater elements | Values or indices |
| Circular Stack Traversal | Handle wraparound | Indices |
| Simulation Stack | Resolve interactions | Surviving elements |
| Contribution Technique | Calculate element contribution | Boundary indices |

---

# 3. How to Identify Stack Problems

## Important Keywords

| Problem Statement Keywords | Pattern to Consider |
|---|---|
| Last inserted element | Normal Stack |
| Most recently encountered element | Normal Stack |
| Nested expressions | Normal Stack |
| Evaluate expression | Normal Stack |
| Matching parentheses | Normal Stack |
| Decode encoded string | Normal Stack |
| Undo previous operation | Normal Stack |
| Constant-time minimum | Auxiliary Stack |
| Constant-time maximum | Auxiliary Stack |
| Next greater element | Monotonic Decreasing Stack |
| Previous greater element | Monotonic Decreasing Stack |
| Next smaller element | Monotonic Increasing Stack |
| Previous smaller element | Monotonic Increasing Stack |
| First warmer day | Next Greater Element |
| Consecutive previous days | Previous Greater Element |
| Nearest greater or smaller | Monotonic Stack |
| Circular array | Modulo and repeated traversal |
| Maximum distance satisfying comparison | Candidate Stack + Reverse Traversal |
| Largest rectangle | Boundary Technique |
| Sum of subarray minimums | Contribution Technique |
| Sum of subarray ranges | Contribution Technique |
| Collision or cancellation | Simulation Stack |
| Remove K elements to minimize sequence | Greedy + Monotonic Stack |
| Sliding window maximum or minimum | Monotonic Deque |

## Important Observations

Whenever a brute-force solution repeatedly searches for the nearest greater or smaller element using nested loops, consider a Monotonic Stack.

Whenever a problem requires restoring previous information after removing an element, consider storing additional information inside the stack.

Whenever a problem asks for the farthest valid element, consider whether earlier candidates can dominate later candidates and whether reverse traversal can help.

---

## When to Store Values, Indices or Tuples?

| Requirement | Store |
|---|---|
| Actual element value | Values |
| Mathematical expression | Values |
| Distance between elements | Indices |
| Number of days | Indices or accumulated spans |
| Width between boundaries | Indices |
| Update previous answer positions | Indices |
| Minimum or maximum history | Tuples |
| Price and consecutive count | Tuples |
| Previous string and repeat count | Tuples |
| Circular traversal | Indices or values depending on approach |

### Important Rule

If the problem requires both the element and its position, storing the index is usually sufficient.

```python
index = stack[-1]
value = nums[index]
```

---

# 4. Monotonic Stack Variations

## 4.1 Monotonic Stack Master Table

The following table assumes left-to-right traversal and strictly greater or smaller answers.

| Requirement | Stack Order | Pop Condition | Calculate Answer |
|---|---|---|---|
| Next Greater Element | Non-increasing | `top < current` | While popping |
| Next Smaller Element | Non-decreasing | `top > current` | While popping |
| Previous Greater Element | Strictly decreasing | `top <= current` | After popping |
| Previous Smaller Element | Strictly increasing | `top >= current` | After popping |

Here, `top` represents `nums[stack[-1]]` when indices are stored.

---

## 4.2 Next Greater Element (NGE)

Find the first strictly greater element towards the right.

```text
Input  = [2, 1, 4, 3]
Output = [4, 4, -1, -1]
```

### Template

```python
def nextGreater(nums):
    n = len(nums)
    stack = []
    ans = [-1] * n

    for i in range(n):
        while stack and nums[stack[-1]] < nums[i]:
            idx = stack.pop()
            ans[idx] = nums[i]

        stack.append(i)

    return ans
```

**Time Complexity:** O(n)

**Space Complexity:** O(n)

---

## 4.3 Next Smaller Element (NSE)

Find the first strictly smaller element towards the right.

```text
Input  = [2, 1, 4, 3]
Output = [1, -1, 3, -1]
```

### Template

```python
def nextSmaller(nums):
    n = len(nums)
    stack = []
    ans = [-1] * n

    for i in range(n):
        while stack and nums[stack[-1]] > nums[i]:
            idx = stack.pop()
            ans[idx] = nums[i]

        stack.append(i)

    return ans
```

**Time Complexity:** O(n)

**Space Complexity:** O(n)

---

## 4.4 Previous Greater Element (PGE)

Find the nearest strictly greater element towards the left.

```text
Input  = [2, 1, 4, 3]
Output = [-1, 2, -1, 4]
```

### Template

```python
def previousGreater(nums):
    n = len(nums)
    stack = []
    ans = [-1] * n

    for i in range(n):
        while stack and nums[stack[-1]] <= nums[i]:
            stack.pop()

        if stack:
            ans[i] = nums[stack[-1]]

        stack.append(i)

    return ans
```

**Time Complexity:** O(n)

**Space Complexity:** O(n)

---

## 4.5 Previous Smaller Element (PSE)

Find the nearest strictly smaller element towards the left.

```text
Input  = [2, 1, 4, 3]
Output = [-1, -1, 1, 1]
```

### Template

```python
def previousSmaller(nums):
    n = len(nums)
    stack = []
    ans = [-1] * n

    for i in range(n):
        while stack and nums[stack[-1]] >= nums[i]:
            stack.pop()

        if stack:
            ans[i] = nums[stack[-1]]

        stack.append(i)

    return ans
```

**Time Complexity:** O(n)

**Space Complexity:** O(n)

---

## 4.6 Handling Equal Elements

Choosing between strict and non-strict comparisons is extremely important.

### Left-to-Right Traversal

| Required Answer | Pop Condition |
|---|---|
| Next Greater | `<` |
| Next Greater or Equal | `<=` |
| Next Smaller | `>` |
| Next Smaller or Equal | `>=` |
| Previous Greater | `<=` |
| Previous Greater or Equal | `<` |
| Previous Smaller | `>=` |
| Previous Smaller or Equal | `>` |

### Example

```text
Input = [5, 5, 7]

Next Greater:
[7, 7, -1]

Next Greater or Equal:
[5, 7, -1]
```

---

## 4.7 Why is Monotonic Stack O(n)?

A Monotonic Stack usually contains a `while` loop inside a `for` loop.

Although this resembles O(n²), each element is inserted once and removed at most once.

```text
Total Push Operations ≤ n
Total Pop Operations  ≤ n
Total Traversal       = n

Time Complexity = O(n + n + n)
                = O(n)
```

This is known as **Amortized Analysis**.

A single iteration may perform O(n) operations, while the entire traversal still takes O(n).

---

# 5. Python Concepts and Operations

## 5.1 Initialize a Stack

```python
stack = []
```

## 5.2 Push an Element

```python
stack.append(10)
stack.append(20)
stack.append(30)
```

```text
Stack = [10, 20, 30]
```

## 5.3 Pop an Element

```python
value = stack.pop()
```

```text
value = 30
stack = [10, 20]
```

## 5.4 Peek at the Top Element

```python
top = stack[-1]
```

## 5.5 Check Whether the Stack is Empty

```python
if not stack:
    print("Stack is empty")
```

## 5.6 Check Whether the Stack Contains Elements

```python
if stack:
    print(stack[-1])
```

## 5.7 Store Indices

```python
nums = [10, 20, 30]

stack = [0, 1, 2]

topIndex = stack[-1]
topValue = nums[topIndex]
```

## 5.8 Store Tuples

```python
stack = []

stack.append((100, 1))
stack.append((80, 1))
stack.append((70, 2))
```

## 5.9 Access Tuple Elements

```python
price = stack[-1][0]
span = stack[-1][1]
```

## 5.10 Tuple Unpacking

```python
price, span = stack.pop()
```

Ignore an unnecessary value using `_`.

```python
_, span = stack.pop()
```

## 5.11 Initialize an Answer Array

```python
ans = [0] * n
```

```python
ans = [-1] * n
```

## 5.12 Reverse Traversal

```python
for i in range(n - 1, -1, -1):
    print(nums[i])
```

## 5.13 Circular Traversal

```python
for i in range(2 * n):
    idx = i % n
```

---

# 6. Problems Practiced

## Part 1 – Normal Stack

---

## 6.1 [150. Evaluate Reverse Polish Notation](https://leetcode.com/problems/evaluate-reverse-polish-notation/)

**Difficulty:** Medium

**Pattern:** Normal Stack | Expression Evaluation

### Problem Statement

Given an array of tokens representing an arithmetic expression in Reverse Polish Notation, evaluate the expression.

Division must truncate toward zero.

### Example

```text
Input: tokens = ["2", "1", "+", "3", "*"]

Output: 9

Explanation:
(2 + 1) * 3 = 9
```

### How to Identify

- Mathematical expression evaluation.
- Operators appear after operands.
- Most recently encountered operands are required first.
- Intermediate results are reused.

### Approach 1 – Brute Force

1. Traverse the tokens until an operator is found.
2. Retrieve the two operands immediately before the operator.
3. Perform the corresponding mathematical operation.
4. Replace the operands and operator with the result.
5. Repeat until only one value remains.

```text
["2", "1", "+", "3", "*"]

["3", "3", "*"]

["9"]
```

**Time Complexity:** O(n²)

**Auxiliary Space:** O(1) when modifying the input in place with constant-sized replacements.

### Bottleneck

Repeated traversal and shifting elements after deletion can take O(n) time per operation.

### Approach 2 – Optimal Stack

#### Intuition

Every operator requires the two most recently encountered unconsumed operands.

A stack provides the required LIFO behavior.

#### Algorithm

1. Initialize an empty stack.
2. Traverse each token.
3. Push numbers into the stack.
4. When an operator is encountered, pop two operands.
5. Perform the operation and push the result.
6. Return the remaining element.

### Important Operand Order

```text
First Pop  = Right Operand
Second Pop = Left Operand

Result = Left Operand operator Right Operand
```

### Optimal Implementation

```python
class Solution:
    def evalRPN(self, tokens: list[str]) -> int:
        stack = []

        for token in tokens:
            if token not in {"+", "-", "*", "/"}:
                stack.append(int(token))
            else:
                num2 = stack.pop()
                num1 = stack.pop()

                if token == "+":
                    stack.append(num1 + num2)
                elif token == "-":
                    stack.append(num1 - num2)
                elif token == "*":
                    stack.append(num1 * num2)
                else:
                    stack.append(int(num1 / num2))

        return stack[-1]
```

### Dry Run

```text
Input = ["4", "13", "5", "/", "+"]
```

| Token | Operation | Stack |
|---|---|---|
| 4 | Push 4 | [4] |
| 13 | Push 13 | [4,13] |
| 5 | Push 5 | [4,13,5] |
| / | 13 / 5 = 2 | [4,2] |
| + | 4 + 2 = 6 | [6] |

```text
Output = 6
```

### Why Use `int(num1 / num2)`?

Python floor division rounds toward negative infinity.

The problem requires truncation toward zero.

| Expression | Floor Division | Truncation Toward Zero |
|---|---:|---:|
| 7 / 3 | 2 | 2 |
| -7 / 3 | -3 | -2 |
| 7 / -3 | -3 | -2 |
| -7 / -3 | 2 | 2 |

```python
-7 // 3       # -3
int(-7 / 3)   # -2
```

The floating-point conversion is safe for this problem's bounded integer calculations.

### Edge Cases

| Input | Output |
|---|---:|
| `["5"]` | 5 |
| `["-3","2","*"]` | -6 |
| `["-7","3","/"]` | -2 |
| `["3","5","-"]` | -2 |
| `["5","5","-"]` | 0 |
| `["2","3","4","*","+"]` | 14 |

### Complexity

| Approach | Time | Auxiliary Space |
|---|---|---|
| Brute Force | O(n²) | O(1) in place |
| Stack | O(n) | O(n) |

### Key Takeaway

```text
Number    → Push
Operator  → Pop twice
Calculate → Push result
End       → Return top
```

---

## 6.2 [155. Min Stack](https://leetcode.com/problems/min-stack/)

**Difficulty:** Medium

**Pattern:** Stack | Design | Auxiliary Stack

### Problem Statement

Design a stack that supports the following operations in constant time.

- `push(val)`
- `pop()`
- `top()`
- `getMin()`

### Example

```text
push(-2)
push(0)
push(-3)
getMin() → -3
pop()
top()    → 0
getMin() → -2
```

### How to Identify

- Constant-time minimum retrieval.
- Dynamic insertion and deletion.
- Maintaining historical information.
- Restoring previous state.

### Approach 1 – Brute Force

Maintain a normal stack and calculate the minimum whenever `getMin()` is called.

```python
class MinStack:

    def __init__(self):
        self.stack = []

    def push(self, val: int) -> None:
        self.stack.append(val)

    def pop(self) -> None:
        self.stack.pop()

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return min(self.stack)
```

### Complexity

| Operation | Time |
|---|---|
| push | O(1) amortized |
| pop | O(1) amortized |
| top | O(1) |
| getMin | O(n) |

**Space Complexity:** O(n)

### Why a Single Minimum Variable is Insufficient

```text
push(5)
push(3)
push(2)

Current Minimum = 2

pop()
```

After removing `2`, we need to restore the previous minimum `3`.

A single minimum variable loses this historical information unless it is preserved elsewhere.

---

### Approach 2 – Two Stacks

#### Intuition

Maintain two stacks.

- `stack` stores actual values.
- `minStack` stores the minimum at every level.

### Important Formula

```text
Current Minimum = min(value, previousMinimum)
```

### Algorithm

1. Initialize two empty stacks.
2. Push the actual value into the main stack.
3. Push the current minimum into the minimum stack.
4. Remove elements from both stacks during `pop()`.
5. Retrieve the corresponding stack's top for each query.

### Implementation

```python
class MinStack:

    def __init__(self):
        self.stack = []
        self.minStack = []

    def push(self, val: int) -> None:
        self.stack.append(val)

        if not self.minStack:
            self.minStack.append(val)
        else:
            self.minStack.append(min(val, self.minStack[-1]))

    def pop(self) -> None:
        self.stack.pop()
        self.minStack.pop()

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.minStack[-1]
```

### Dry Run

| Operation | Actual Stack | Minimum Stack | Return |
|---|---|---|---|
| push(5) | [5] | [5] | None |
| push(3) | [5,3] | [5,3] | None |
| push(7) | [5,3,7] | [5,3,3] | None |
| push(2) | [5,3,7,2] | [5,3,3,2] | None |
| getMin() | [5,3,7,2] | [5,3,3,2] | 2 |
| pop() | [5,3,7] | [5,3,3] | None |
| getMin() | [5,3,7] | [5,3,3] | 3 |
| top() | [5,3,7] | [5,3,3] | 7 |

### Important Invariant

```text
minStack[i] = Minimum of stack[0:i+1]
```

Both stacks always maintain the same length.

**Time Complexity:** O(1) amortized per operation

**Auxiliary Space:** O(n)

---

### Approach 3 – Single Stack with Tuples

#### Intuition

Store each element together with the minimum encountered up to that position.

```text
(actualValue, currentMinimum)
```

### Important Formulas

```text
previousMin = stack[-1][1]

currentMin = min(value, previousMin)

Top = stack[-1][0]

Minimum = stack[-1][1]
```

### Implementation

```python
class MinStack:

    def __init__(self):
        self.stack = []

    def push(self, val: int) -> None:
        if not self.stack:
            self.stack.append((val, val))
        else:
            prevMin = self.stack[-1][1]
            self.stack.append((val, min(val, prevMin)))

    def pop(self) -> None:
        self.stack.pop()

    def top(self) -> int:
        return self.stack[-1][0]

    def getMin(self) -> int:
        return self.stack[-1][1]
```

### Dry Run

| Operation | Stack | Return |
|---|---|---|
| push(5) | [(5,5)] | None |
| push(3) | [(5,5),(3,3)] | None |
| push(7) | [(5,5),(3,3),(7,3)] | None |
| push(2) | [(5,5),(3,3),(7,3),(2,2)] | None |
| getMin() | [(5,5),(3,3),(7,3),(2,2)] | 2 |
| pop() | [(5,5),(3,3),(7,3)] | None |
| top() | [(5,5),(3,3),(7,3)] | 7 |
| getMin() | [(5,5),(3,3),(7,3)] | 3 |

**Time Complexity:** O(1) amortized per operation

**Auxiliary Space:** O(n)

Although only one stack is used, each element stores an additional minimum value.

---

### Approach 4 – Mathematical Encoding (Interview Follow-up)

#### Intuition

Maintain a single stack of integers and a single minimum variable.

Whenever a new minimum arrives, encode the previous minimum into the stored value.

### Important Formulas

```text
Encoded Value = 2 × newValue - previousMinimum

Previous Minimum = 2 × currentMinimum - encodedValue
```

### How to Identify an Encoded Value

```text
stack[-1] < currentMinimum
```

### Why Does Encoding Work?

Suppose the new value is smaller than the previous minimum.

```text
newValue < previousMinimum

2 × newValue - previousMinimum < newValue
```

Therefore, the encoded value is always smaller than the new minimum.

This allows us to identify encoded entries without an additional flag.

### Implementation

```python
class MinStack:

    def __init__(self):
        self.stack = []
        self.minVal = float("inf")

    def push(self, val: int) -> None:
        if not self.stack:
            self.stack.append(val)
            self.minVal = val

        elif val < self.minVal:
            self.stack.append(2 * val - self.minVal)
            self.minVal = val

        else:
            self.stack.append(val)

    def pop(self) -> None:
        value = self.stack.pop()

        if value < self.minVal:
            self.minVal = 2 * self.minVal - value

        if not self.stack:
            self.minVal = float("inf")

    def top(self) -> int:
        if self.stack[-1] < self.minVal:
            return self.minVal

        return self.stack[-1]

    def getMin(self) -> int:
        return self.minVal
```

### Dry Run

| Operation | Calculation | Stored Stack | Minimum |
|---|---|---|---:|
| push(10) | Store 10 | [10] | 10 |
| push(5) | 2 × 5 − 10 = 0 | [10,0] | 5 |
| push(2) | 2 × 2 − 5 = -1 | [10,0,-1] | 2 |
| pop() | 2 × 2 − (-1) = 5 | [10,0] | 5 |
| pop() | 2 × 5 − 0 = 10 | [10] | 10 |

**Time Complexity:** O(1) amortized per operation

**Auxiliary Space:** O(1), excluding the stack used to store the elements.

**Total Space:** O(n)

### Important Note

Mathematical encoding may overflow fixed-width integer types. Use a sufficiently wide integer type when implementing this approach in Java or C++.

### Edge Cases

| Operations | Expected Minimum |
|---|---:|
| push(5) | 5 |
| push(5), push(2), push(2), pop() | 2 |
| push(-2), push(-5), push(-1) | -5 |
| push(1), push(2), push(3) | 1 |
| push(5), push(3), push(1), pop() | 3 |

### Complexity Comparison

| Approach | Push | Pop | Top | GetMin | Auxiliary Space |
|---|---|---|---|---|---|
| Brute Force | O(1) | O(1) | O(1) | O(n) | O(1) |
| Two Stacks | O(1) | O(1) | O(1) | O(1) | O(n) |
| Stack with Tuples | O(1) | O(1) | O(1) | O(1) | O(n) |
| Mathematical Encoding | O(1) | O(1) | O(1) | O(1) | O(1) |

Python list insertion and removal at the end are amortized O(1).

### Key Takeaway

```text
Two Stacks → Maintain separate minimum history.

Tuples → Every element carries its minimum history.

Encoding → Preserve minimum history mathematically.
```

---

# Part 2 – Monotonic Stack

---

## 6.3 [739. Daily Temperatures](https://leetcode.com/problems/daily-temperatures/)

**Difficulty:** Medium

**Pattern:** Monotonic Decreasing Stack | Next Greater Element

### Problem Statement

Given an array of daily temperatures, calculate how many days must pass before a warmer temperature occurs.

If no warmer day exists, return zero for that position.

### Example

```text
Input  = [73,74,75,71,69,72,76,73]

Output = [1,1,4,2,1,1,0,0]
```

### How to Identify

| Keyword | Observation |
|---|---|
| Warmer temperature | Greater element |
| Future day | Right side |
| First warmer day | Next Greater Element |
| Number of days | Difference between indices |

### Approach 1 – Brute Force

1. Initialize an answer array with zeros.
2. Traverse each temperature.
3. Search all future days.
4. Stop when the first warmer temperature is encountered.
5. Store the difference between the indices.

```python
class Solution:
    def dailyTemperatures(self, temperatures: list[int]) -> list[int]:
        n = len(temperatures)
        ans = [0] * n

        for i in range(n):
            for j in range(i + 1, n):
                if temperatures[j] > temperatures[i]:
                    ans[i] = j - i
                    break

        return ans
```

**Time Complexity:** O(n²)

**Auxiliary Space:** O(1), excluding the output array.

### Bottleneck

Repeatedly searching future temperatures causes unnecessary comparisons.

---

### Approach 2 – Monotonic Decreasing Stack

#### Intuition

A single warmer temperature can resolve multiple previously encountered colder days.

Maintain a stack containing indices of unresolved days whose temperatures are in non-increasing order.

### Important Formula

```text
Waiting Days = Current Index - Previous Index
```

### Algorithm

1. Initialize an answer array with zeros.
2. Initialize an empty stack.
3. Traverse temperatures from left to right.
4. Pop all indices with temperatures strictly smaller than the current temperature.
5. Calculate the waiting days for each popped index.
6. Push the current index.

### Optimal Implementation

```python
class Solution:
    def dailyTemperatures(self, temperatures: list[int]) -> list[int]:
        n = len(temperatures)
        stack = []
        ans = [0] * n

        for i in range(n):
            while stack and temperatures[i] > temperatures[stack[-1]]:
                prevIndex = stack.pop()
                ans[prevIndex] = i - prevIndex

            stack.append(i)

        return ans
```

### Dry Run

```text
Input = [73,74,75,71,69,72,76,73]
```

| Index | Temperature | Popped Indices | Stack | Answer |
|---|---:|---|---|---|
| 0 | 73 | None | [0] | [0,0,0,0,0,0,0,0] |
| 1 | 74 | 0 | [1] | [1,0,0,0,0,0,0,0] |
| 2 | 75 | 1 | [2] | [1,1,0,0,0,0,0,0] |
| 3 | 71 | None | [2,3] | [1,1,0,0,0,0,0,0] |
| 4 | 69 | None | [2,3,4] | [1,1,0,0,0,0,0,0] |
| 5 | 72 | 4,3 | [2,5] | [1,1,0,2,1,0,0,0] |
| 6 | 76 | 5,2 | [6] | [1,1,4,2,1,1,0,0] |
| 7 | 73 | None | [6,7] | [1,1,4,2,1,1,0,0] |

### Detailed Explanation at Index 5

```text
Current Temperature = 72

Stack Indices      = [2,3,4]
Stack Temperatures = [75,71,69]
```

```text
72 > 69

Pop index 4
ans[4] = 5 - 4 = 1
```

```text
72 > 71

Pop index 3
ans[3] = 5 - 3 = 2
```

```text
72 < 75

Stop popping.
Push index 5.

Stack = [2,5]
```

### Why Store Indices?

- Calculate the difference between days.
- Retrieve the original temperature.
- Update the corresponding answer position.

### Why Use `while`?

One warmer day can resolve multiple previous days.

### Why Use `>`?

Equal temperatures do not qualify as warmer temperatures.

### Why Initialize the Answer with Zero?

Unresolved indices automatically retain the required default answer.

### Edge Cases

| Input | Output |
|---|---|
| `[73]` | `[0]` |
| `[30,40,50,60]` | `[1,1,1,0]` |
| `[60,50,40,30]` | `[0,0,0,0]` |
| `[70,70,70]` | `[0,0,0]` |
| `[70,70,75]` | `[2,1,0]` |
| `[75,70,65,80]` | `[3,2,1,0]` |

### Complexity

| Approach | Time | Auxiliary Space |
|---|---|---|
| Brute Force | O(n²) | O(1) |
| Monotonic Stack | O(n) | O(n) |

### Key Takeaway

```text
Next Warmer Day → Next Greater Element

Distance Required → Store Indices

Pop Smaller Elements → Calculate Waiting Days
```

---

## 6.4 [503. Next Greater Element II](https://leetcode.com/problems/next-greater-element-ii/)

**Difficulty:** Medium

**Pattern:** Circular Monotonic Decreasing Stack

### Problem Statement

Given a circular array, find the first strictly greater element towards the right for every element.

After reaching the end of the array, continue searching from the beginning.

If no greater element exists, return `-1`.

### Example

```text
Input  = [1,2,1]

Output = [2,-1,2]
```

### How to Identify

- Next greater element.
- Circular array.
- Wrap around to the beginning.
- Search towards the right.

### Approach 1 – Brute Force

1. Initialize the answer array with `-1`.
2. Traverse every element.
3. Check the next `n - 1` circular positions.
4. Use modulo to obtain a valid index.
5. Stop after finding the first greater element.

### Implementation

```python
class Solution:
    def nextGreaterElements(self, nums: list[int]) -> list[int]:
        n = len(nums)
        ans = [-1] * n

        for i in range(n):
            for j in range(1, n):
                idx = (i + j) % n

                if nums[idx] > nums[i]:
                    ans[i] = nums[idx]
                    break

        return ans
```

**Time Complexity:** O(n²)

**Auxiliary Space:** O(1), excluding the output array.

---

### Approach 2 – Circular Monotonic Stack

#### Intuition

Traverse the array twice using modulo to simulate circular traversal.

The first traversal processes every original index.

The second traversal resolves remaining indices that require wrapping around.

### Important Formulas

```text
Circular Index = i % n

Traversal Length = 2 × n

Push Condition = i < n

Answer = nums[currentIndex]
```

### Circular Traversal Example

```text
nums = [1,2,1]
n = 3

i       = 0  1  2  3  4  5
i % n   = 0  1  2  0  1  2
Element = 1  2  1  1  2  1
```

### Algorithm

1. Initialize the answer array with `-1`.
2. Initialize an empty stack.
3. Traverse from `0` to `2n - 1`.
4. Calculate the circular index.
5. Resolve smaller elements using the current value.
6. Push indices only during the first traversal.

### Optimal Implementation

```python
class Solution:
    def nextGreaterElements(self, nums: list[int]) -> list[int]:
        n = len(nums)
        ans = [-1] * n
        stack = []

        for i in range(2 * n):
            idx = i % n

            while stack and nums[idx] > nums[stack[-1]]:
                prevIndex = stack.pop()
                ans[prevIndex] = nums[idx]

            if i < n:
                stack.append(idx)

        return ans
```

### Dry Run

```text
Input = [1,2,1]

Initial Answer = [-1,-1,-1]
```

| i | idx | Value | Action | Stack | Answer |
|---|---:|---:|---|---|---|
| 0 | 0 | 1 | Push 0 | [0] | [-1,-1,-1] |
| 1 | 1 | 2 | Pop 0, push 1 | [1] | [2,-1,-1] |
| 2 | 2 | 1 | Push 2 | [1,2] | [2,-1,-1] |
| 3 | 0 | 1 | No change | [1,2] | [2,-1,-1] |
| 4 | 1 | 2 | Pop 2 | [1] | [2,-1,2] |
| 5 | 2 | 1 | No change | [1] | [2,-1,2] |

```text
Output = [2,-1,2]
```

### Why Traverse Twice?

A greater element may exist before the current index due to circular traversal.

### Why Push Only During the First Traversal?

Every original index has already been considered during the first traversal.

The second traversal only needs to resolve remaining indices.

### Why Maintain a Separate Circular Index?

```python
idx = i % n
```

- `i` represents the actual traversal position.
- `idx` represents the valid circular array position.

Overwriting `i` loses the information required to distinguish between both traversals.

### Edge Cases

| Input | Output |
|---|---|
| `[5]` | `[-1]` |
| `[1,2,3,4]` | `[2,3,4,-1]` |
| `[4,3,2,1]` | `[-1,4,4,4]` |
| `[3,3,3]` | `[-1,-1,-1]` |
| `[1,2,1,2]` | `[2,-1,2,-1]` |
| `[5,1,2,3,4]` | `[-1,2,3,4,5]` |

### Complexity

| Approach | Time | Auxiliary Space |
|---|---|---|
| Brute Force | O(n²) | O(1) |
| Circular Monotonic Stack | O(n) | O(n) |

### Difference Between LC 739 and LC 503

| Feature | Daily Temperatures | Next Greater Element II |
|---|---|---|
| Array | Linear | Circular |
| Traversal | n | 2n |
| Default Answer | 0 | -1 |
| Return | Distance | Actual value |
| Stack Type | Decreasing | Decreasing |
| Push | Every index | First traversal only |

### Key Takeaway

```text
Circular Array → Traverse Twice

Valid Index → i % n

First Traversal → Push and Resolve

Second Traversal → Only Resolve
```

---

## 6.5 [901. Online Stock Span](https://leetcode.com/problems/online-stock-span/)

**Difficulty:** Medium

**Pattern:** Monotonic Decreasing Stack | Previous Greater Element

### Problem Statement

Design a data structure that receives daily stock prices and returns the number of consecutive days ending today for which the stock price was less than or equal to today's price.

### Example

```text
Input  = [100,80,60,70,60,75,85]

Output = [1,1,1,2,1,4,6]
```

### What is Stock Span?

The stock span is the number of consecutive days starting from today and moving backwards during which every price is less than or equal to today's price.

### Important Rules

- Always include today.
- Include previous smaller prices.
- Include previous equal prices.
- Stop at the first strictly greater price.

### Example Explanation

| Day | Price | Consecutive Valid Prices | Span |
|---|---:|---|---:|
| 0 | 100 | [100] | 1 |
| 1 | 80 | [80] | 1 |
| 2 | 60 | [60] | 1 |
| 3 | 70 | [60,70] | 2 |
| 4 | 60 | [60] | 1 |
| 5 | 75 | [60,70,60,75] | 4 |
| 6 | 85 | [80,60,70,60,75,85] | 6 |

### How to Identify

| Keyword | Observation |
|---|---|
| Consecutive previous days | Search towards the left |
| Less than or equal | Stop at strictly greater price |
| First greater price towards left | Previous Greater Element |
| Online processing | Maintain state between calls |
| Reuse previous results | Store price and span |

---

### Approach 1 – Brute Force

1. Store all historical prices.
2. Append the current price.
3. Traverse backwards.
4. Count consecutive prices less than or equal to today's price.
5. Stop at the first strictly greater price.

### Implementation

```python
class StockSpanner:

    def __init__(self):
        self.prices = []

    def next(self, price: int) -> int:
        self.prices.append(price)
        span = 0

        for i in range(len(self.prices) - 1, -1, -1):
            if self.prices[i] > price:
                break

            span += 1

        return span
```

**Single Call:** O(n) worst case

**Total n Calls:** O(n²) worst case

**Space Complexity:** O(n)

---

### Approach 2 – Monotonic Stack with Tuples

#### Intuition

Whenever the current price is greater than or equal to a previous price, the entire span represented by that previous price can be included.

Each tuple stores the price and the number of consecutive days represented by it.

```text
(price, span)
```

### Important Formulas

```text
Initial Span = 1

Current Span = 1 + Sum of Popped Spans
```

### Alternative Index-Based Formula

```text
Span = Current Index - Previous Greater Index
```

If no previous greater price exists:

```text
Span = Current Index + 1
```

### Algorithm

1. Initialize an empty stack in the constructor.
2. Initialize the current span to one.
3. Pop prices less than or equal to the current price.
4. Add each popped span to the current span.
5. Push the current price and accumulated span.
6. Return the span.

### Optimal Implementation

```python
class StockSpanner:

    def __init__(self):
        self.stack = []

    def next(self, price: int) -> int:
        span = 1

        while self.stack and self.stack[-1][0] <= price:
            _, prevSpan = self.stack.pop()
            span += prevSpan

        self.stack.append((price, span))

        return span
```

### Dry Run

```text
Prices = [100,80,60,70,60,75,85]
```

| Price | Popped Tuples | Span | Stack |
|---|---|---:|---|
| 100 | None | 1 | [(100,1)] |
| 80 | None | 1 | [(100,1),(80,1)] |
| 60 | None | 1 | [(100,1),(80,1),(60,1)] |
| 70 | (60,1) | 2 | [(100,1),(80,1),(70,2)] |
| 60 | None | 1 | [(100,1),(80,1),(70,2),(60,1)] |
| 75 | (60,1),(70,2) | 4 | [(100,1),(80,1),(75,4)] |
| 85 | (75,4),(80,1) | 6 | [(100,1),(85,6)] |

### Detailed Explanation for Price 75

```text
Current Stack = [(100,1),(80,1),(70,2),(60,1)]

Current Price = 75
Initial Span  = 1
```

```text
60 <= 75

Pop (60,1)
Span = 1 + 1 = 2
```

```text
70 <= 75

Pop (70,2)
Span = 2 + 2 = 4
```

```text
80 > 75

Stop popping.

Push (75,4)
```

```text
Updated Stack = [(100,1),(80,1),(75,4)]

Return 4
```

### Why Can We Add the Entire Previous Span?

The tuple `(70,2)` represents the prices `[60,70]`.

Both prices are guaranteed to be less than or equal to `70`.

Since `75 >= 70`, both days are automatically valid for the current span.

### Why Initialize Span with 1?

The current day is always included.

### Why Use `<=`?

Equal prices are included in the stock span.

### Why Maintain the Stack in the Constructor?

The input arrives one price at a time.

The stack must preserve historical information across multiple calls.

### Edge Cases

| Input | Output |
|---|---|
| `[100]` | `[1]` |
| `[10,20,30,40]` | `[1,2,3,4]` |
| `[100,90,80,70]` | `[1,1,1,1]` |
| `[50,50,50,50]` | `[1,2,3,4]` |
| `[100,80,80,70,90,110]` | `[1,1,2,1,4,6]` |
| `[100,90,80,70,120]` | `[1,1,1,1,5]` |

### Complexity

| Approach | Single Call Worst Case | Amortized per Call | Total n Calls | Space |
|---|---|---|---|---|
| Brute Force | O(n) | O(n) worst-case sequence | O(n²) | O(n) |
| Monotonic Stack | O(n) | O(1) | O(n) | O(n) |

### Key Takeaway

```text
Previous Greater → Decreasing Stack

Equal Allowed → Pop Equal Prices

Include Today → Initialize Span = 1

Store Historical Count → (Price, Span)

Pop Element → Add Its Entire Span
```

---

## 6.6 [962. Maximum Width Ramp](https://leetcode.com/problems/maximum-width-ramp/)

**Difficulty:** Medium

**Pattern:** Monotonic Decreasing Stack | Reverse Traversal

### Problem Statement

Given an array `nums`, a ramp is a pair of indices `(i, j)` satisfying:

```text
i < j

nums[i] <= nums[j]
```

The width of a ramp is:

```text
Width = j - i
```

Return the maximum possible width among all valid ramps.

If no valid ramp exists, return zero.

### Example 1

```text
Input  = [6,0,8,2,1,5]

Output = 4
```

| Starting Index | Starting Value | Farthest Valid Ending Index | Ending Value | Width |
|---|---:|---:|---:|---:|
| 0 | 6 | 2 | 8 | 2 |
| 1 | 0 | 5 | 5 | 4 |
| 2 | 8 | — | — | 0 |
| 3 | 2 | 5 | 5 | 2 |
| 4 | 1 | 5 | 5 | 1 |
| 5 | 5 | — | — | 0 |

```text
i = 1
j = 5

nums[1] <= nums[5]

0 <= 5

Width = 5 - 1 = 4
```

### Example 2

```text
Input  = [9,8,1,0,1,9,4,0,4,1]

Output = 7
```

```text
i = 2
j = 9

nums[2] = 1
nums[9] = 1

1 <= 1

Width = 9 - 2 = 7
```

### Important Observation

Only the two endpoints need to satisfy the comparison.

Intermediate elements do not affect the validity of a ramp.

### How to Identify

| Keyword | Observation |
|---|---|
| Maximum width | Maximize index difference |
| Smaller or equal starting value | Candidate minimums |
| Earliest starting position | Prefix minimum candidates |
| Farthest valid ending position | Reverse traversal |
| Distance between positions | Store indices |

---

### Approach 1 – Brute Force

1. Initialize maximum width to zero.
2. Traverse every potential starting index.
3. Check every ending index to its right.
4. Verify the ramp condition.
5. Update the maximum width.

### Implementation

```python
class Solution:
    def maxWidthRamp(self, nums: list[int]) -> int:
        n = len(nums)
        maxWidth = 0

        for i in range(n):
            for j in range(i + 1, n):
                if nums[i] <= nums[j]:
                    maxWidth = max(maxWidth, j - i)

        return maxWidth
```

**Time Complexity:** O(n²)

**Auxiliary Space:** O(1)

### Bottleneck

Every possible pair is checked, including starting positions that cannot produce a better answer.

---

### Approach 2 – Monotonic Decreasing Stack + Reverse Traversal

#### Intuition

To maximize the width, we need:

- The earliest possible valid starting position.
- The farthest possible valid ending position.

If an earlier element is smaller than or equal to the current element, the current element cannot provide a better starting position.

### Mathematical Observation

Suppose:

```text
i < k

nums[i] <= nums[k]
```

For any ending index `j` satisfying:

```text
nums[k] <= nums[j]
```

We automatically know:

```text
nums[i] <= nums[j]

j - i > j - k
```

Therefore, index `k` cannot improve the answer for any valid ending index available to it.

This allows us to eliminate unnecessary starting positions.

---

### Phase 1 – Build Potential Left Boundaries

Traverse from left to right.

Push an index only when its value is strictly smaller than every previously encountered value.

### Push Condition

```python
if not stack or nums[i] < nums[stack[-1]]:
    stack.append(i)
```

### Example

```text
Index = [0,1,2,3,4,5]
Nums  = [6,0,8,2,1,5]
```

| Index | Value | Condition | Action | Stack |
|---|---:|---|---|---|
| 0 | 6 | Stack empty | Push 0 | [0] |
| 1 | 0 | 0 < 6 | Push 1 | [0,1] |
| 2 | 8 | 8 < 0 is false | Skip | [0,1] |
| 3 | 2 | 2 < 0 is false | Skip | [0,1] |
| 4 | 1 | 1 < 0 is false | Skip | [0,1] |
| 5 | 5 | 5 < 0 is false | Skip | [0,1] |

```text
Stack Indices = [0,1]

Stack Values = [6,0]
```

### Why Do We Still Need 6?

Although `0` is smaller, `6` occurs earlier.

Consider:

```text
nums = [6,0,8,2,1,7]
```

```text
Starting from 6:

Width = 5 - 0 = 5
```

```text
Starting from 0:

Width = 5 - 1 = 4
```

Both indices are useful candidates.

---

### Phase 2 – Find Farthest Right Boundaries

Traverse from right to left.

Whenever the current value is greater than or equal to a candidate starting value, calculate the width and permanently remove that starting index.

### Pop Condition

```python
while stack and nums[stack[-1]] <= nums[j]:
    i = stack.pop()
    maxWidth = max(maxWidth, j - i)
```

### Why Reverse Traversal?

The first valid ending index encountered from the right is the farthest valid ending position for that candidate.

All subsequent ending positions are closer.

### Optimal Implementation

```python
class Solution:
    def maxWidthRamp(self, nums: list[int]) -> int:
        n = len(nums)
        stack = []
        maxWidth = 0

        for i in range(n):
            if not stack or nums[i] < nums[stack[-1]]:
                stack.append(i)

        for j in range(n - 1, -1, -1):
            while stack and nums[stack[-1]] <= nums[j]:
                i = stack.pop()
                maxWidth = max(maxWidth, j - i)

            if not stack:
                break

        return maxWidth
```

### Dry Run

```text
Input = [6,0,8,2,1,5]

After Phase 1:

Stack = [0,1]

maxWidth = 0
```

| j | Value | Comparison | Action | Width | Max Width | Stack |
|---|---:|---|---|---:|---:|---|
| 5 | 5 | 0 ≤ 5 | Pop 1 | 4 | 4 | [0] |
| 5 | 5 | 6 > 5 | Stop popping | — | 4 | [0] |
| 4 | 1 | 6 > 1 | Skip | — | 4 | [0] |
| 3 | 2 | 6 > 2 | Skip | — | 4 | [0] |
| 2 | 8 | 6 ≤ 8 | Pop 0 | 2 | 4 | [] |

```text
Output = 4
```

### Why Use Strictly Smaller While Pushing?

Equal elements at later indices cannot provide a greater width than their earlier occurrences.

### Why Use Less Than or Equal While Popping?

The problem explicitly permits equal endpoint values.

### Why Can We Permanently Pop a Candidate?

Reverse traversal guarantees that the first valid ending index is the farthest available ending index.

A future comparison cannot produce a greater width for that candidate.

### Why Can We Stop When the Stack Becomes Empty?

Every candidate has already been resolved.

No remaining starting position can improve the answer.

### What Happens When an Index Matches Itself?

A candidate may be popped when `i == j`.

This contributes a width of zero, which cannot increase the answer.

### Edge Cases

| Input | Output |
|---|---:|
| `[1,2,3,4,5]` | 4 |
| `[5,4,3,2,1]` | 0 |
| `[5,5,5,5]` | 3 |
| `[1,2]` | 1 |
| `[2,1]` | 0 |
| `[6,0,8,2,1,7]` | 5 |
| `[5,4,3,2,1,6]` | 5 |
| `[9,8,1,0,1,9,4,0,4,1]` | 7 |

### Complexity

| Approach | Time | Auxiliary Space |
|---|---|---|
| Brute Force | O(n²) | O(1) |
| Monotonic Stack | O(n) | O(n) |

### Key Takeaway

```text
Maximum Width → Earliest Left + Farthest Right

Left to Right → Build Candidate Stack

Right to Left → Resolve Candidates

Push Smaller → Preserve Useful Starting Positions

Pop Valid Candidates → Calculate Maximum Width
```

---

# 7. Important Python Tricks

## 7.1 Check Whether a Stack is Empty

```python
if not stack:
    stack.append(value)
```

Prefer this over repeatedly checking the length.

```python
if len(stack) == 0:
    stack.append(value)
```

---

## 7.2 Pop the Last Element

```python
value = stack.pop()
```

Equivalent to:

```python
value = stack.pop(-1)
```

---

## 7.3 Access the Last Element Without Removing It

```python
value = stack[-1]
```

---

## 7.4 Retrieve an Element Using a Stored Index

```python
value = nums[stack[-1]]
```

---

## 7.5 Store Multiple Values Together

```python
stack.append((price, span))
```

```python
stack.append((value, currentMin))
```

---

## 7.6 Ignore Unnecessary Tuple Values

```python
_, prevSpan = stack.pop()
```

---

## 7.7 Handle Negative Numbers in Expressions

```python
if token not in {"+", "-", "*", "/"}:
    stack.append(int(token))
```

This handles both positive and negative integer tokens.

---

## 7.8 Division Toward Zero

```python
result = int(num1 / num2)
```

For arbitrarily large integers, use integer arithmetic to avoid floating-point precision loss.

```python
result = abs(num1) // abs(num2)

if (num1 < 0) != (num2 < 0):
    result = -result
```

---

## 7.9 Circular Array Traversal

```python
for i in range(2 * n):
    idx = i % n
```

Avoid physically duplicating the array.

---

## 7.10 Reverse Traversal

```python
for j in range(n - 1, -1, -1):
    pass
```

---

## 7.11 Short-Circuit Evaluation

```python
while stack and nums[stack[-1]] < nums[i]:
    stack.pop()
```

Python evaluates the left condition first.

If the stack is empty, the second condition is skipped, preventing an index error.

---

## 7.12 Initialize Default Answers

```python
ans = [0] * n
```

Use when unresolved elements should return zero.

```python
ans = [-1] * n
```

Use when unresolved elements should return negative one.

---

# 8. Common Mistakes

## Mistake 1 – Using `if` Instead of `while`

### Incorrect

```python
if stack and nums[stack[-1]] < nums[i]:
    stack.pop()
```

### Correct

```python
while stack and nums[stack[-1]] < nums[i]:
    stack.pop()
```

One element may resolve multiple previous elements.

---

## Mistake 2 – Accessing an Empty Stack

### Incorrect

```python
while nums[stack[-1]] < nums[i] and stack:
    stack.pop()
```

### Correct

```python
while stack and nums[stack[-1]] < nums[i]:
    stack.pop()
```

---

## Mistake 3 – Storing Values When Indices Are Required

### Incorrect for Distance Problems

```python
stack.append(nums[i])
```

### Correct

```python
stack.append(i)
```

Indices allow both value retrieval and distance calculation.

---

## Mistake 4 – Updating the Wrong Answer Position

### Incorrect for Forward Next Greater Traversal

```python
ans[i] = i - prevIndex
```

### Correct

```python
ans[prevIndex] = i - prevIndex
```

The current element resolves a previously encountered element.

---

## Mistake 5 – Incorrect Comparison Operator

| Problem | Correct Pop Condition |
|---|---|
| Daily Temperatures | `top < current` |
| Next Greater Element II | `top < current` |
| Online Stock Span | `top <= current` |
| Maximum Width Ramp | `top <= current` during reverse traversal |

Always verify whether equal elements are allowed.

---

## Mistake 6 – Incorrect Operand Order

### Incorrect

```python
num1 = stack.pop()
num2 = stack.pop()
```

When subsequently evaluating `num1 - num2`, the expression is reversed.

### Correct

```python
num2 = stack.pop()
num1 = stack.pop()

result = num1 - num2
```

---

## Mistake 7 – Using Floor Division for Negative Numbers

### Incorrect for LC 150

```python
result = num1 // num2
```

### Correct for LC 150

```python
result = int(num1 / num2)
```

---

## Mistake 8 – Overwriting the Circular Traversal Variable

### Avoid

```python
for i in range(2 * n):
    i = i % n
```

### Preferred

```python
for i in range(2 * n):
    idx = i % n
```

This preserves both the traversal position and circular index.

---

## Mistake 9 – Counting Only One Day per Popped Stock Price

### Incorrect

```python
while stack and stack[-1][0] <= price:
    stack.pop()
    span += 1
```

### Correct

```python
while stack and stack[-1][0] <= price:
    _, prevSpan = stack.pop()
    span += prevSpan
```

Each tuple may represent multiple previous days.

---

## Mistake 10 – Assuming Nested Loops Always Mean O(n²)

```python
for i in range(n):
    while stack and nums[stack[-1]] < nums[i]:
        stack.pop()

    stack.append(i)
```

Each element enters the stack once and leaves at most once.

The total time complexity is O(n).

---

## Mistake 11 – Removing Previous Candidates During Ramp Construction

### Incorrect for Maximum Width Ramp

```python
while stack and nums[stack[-1]] > nums[i]:
    stack.pop()
```

### Correct

```python
if not stack or nums[i] < nums[stack[-1]]:
    stack.append(i)
```

Earlier indices may still produce greater widths.

---

# 9. Important Edge Cases

| Edge Case | What to Verify |
|---|---|
| Single element | Default answer and empty-stack handling |
| Two elements | Correct comparison and distance |
| Strictly increasing array | Multiple pops across traversal |
| Strictly decreasing array | Maximum stack size |
| All equal elements | Strict versus non-strict comparisons |
| Duplicate minimums | Previous minimum restoration |
| Negative numbers | Correct arithmetic and comparisons |
| Negative division | Truncation toward zero |
| Multiple consecutive operators | Operand order |
| Circular array | Wraparound handling |
| No greater element | Correct default answer |
| Maximum element at the beginning | Circular traversal |
| Maximum element at the end | Multiple pops |
| Empty stack after popping | Safe access |
| Online input | Persistent state between calls |
| Duplicate stock prices | Include equal prices |
| Equal ramp endpoints | Allow equality |
| Multiple starting candidates | Resolve every valid candidate |

---

# 10. Time and Space Complexity Cheat Sheet

## Stack Operations

| Operation | Time Complexity |
|---|---|
| Append | O(1) amortized |
| Pop from end | O(1) amortized |
| Peek | O(1) |
| Check empty | O(1) |
| Length | O(1) |
| Search | O(n) |
| Minimum using `min()` | O(n) |
| Maximum using `max()` | O(n) |
| Insert at beginning | O(n) |
| Remove from beginning | O(n) |

## Problems Comparison

| Problem | Brute Force Time | Optimal Time | Optimal Auxiliary Space |
|---|---|---|---|
| 150. Evaluate Reverse Polish Notation | O(n²) | O(n) | O(n) |
| 155. Min Stack | O(n) getMin | O(1) amortized | O(n) using tuples |
| 155. Min Stack Encoding | O(n) getMin | O(1) amortized | O(1) |
| 739. Daily Temperatures | O(n²) | O(n) | O(n) |
| 503. Next Greater Element II | O(n²) | O(n) | O(n) |
| 901. Online Stock Span | O(n²) total | O(n) total | O(n) |
| 962. Maximum Width Ramp | O(n²) | O(n) | O(n) |

Auxiliary space excludes the required output array and, for Min Stack, the underlying storage of the stack's elements.

## Amortized Complexity

```text
Each element is pushed once.

Each element is popped at most once.

Total Push Operations ≤ n

Total Pop Operations ≤ n

Total Operations ≤ 2n

Overall Complexity = O(n)
```

For online problems:

```text
Total n Operations = O(n)

Amortized Cost per Operation = O(n) / n

                             = O(1)
```

---

# 11. Important Formulas and Templates

## 11.1 Next Greater Element

```python
while stack and nums[stack[-1]] < nums[i]:
    idx = stack.pop()
    ans[idx] = nums[i]

stack.append(i)
```

---

## 11.2 Next Smaller Element

```python
while stack and nums[stack[-1]] > nums[i]:
    idx = stack.pop()
    ans[idx] = nums[i]

stack.append(i)
```

---

## 11.3 Previous Greater Element

```python
while stack and nums[stack[-1]] <= nums[i]:
    stack.pop()

ans[i] = stack[-1] if stack else -1

stack.append(i)
```

---

## 11.4 Previous Smaller Element

```python
while stack and nums[stack[-1]] >= nums[i]:
    stack.pop()

ans[i] = stack[-1] if stack else -1

stack.append(i)
```

The previous-element templates above return indices.

---

## 11.5 Distance Formula

```text
Next Distance = Next Index - Current Index

Previous Distance = Current Index - Previous Index
```

### During Forward Traversal

```python
prevIndex = stack.pop()

ans[prevIndex] = i - prevIndex
```

---

## 11.6 Circular Array Formula

```text
Circular Index = i % n

Traversal Length = 2 × n
```

```python
for i in range(2 * n):
    idx = i % n

    while stack and nums[stack[-1]] < nums[idx]:
        prevIndex = stack.pop()
        ans[prevIndex] = nums[idx]

    if i < n:
        stack.append(idx)
```

---

## 11.7 Stock Span Formula

```text
Span = Current Index - Previous Greater Index
```

Using accumulated spans:

```python
span = 1

while stack and stack[-1][0] <= price:
    _, prevSpan = stack.pop()
    span += prevSpan

stack.append((price, span))
```

---

## 11.8 Minimum Stack Formula

```text
Current Minimum = min(value, previousMinimum)
```

```python
stack.append((value, min(value, previousMin)))
```

---

## 11.9 Mathematical Encoding Formula

```text
Encoded Value = 2 × newMinimum - previousMinimum

Previous Minimum = 2 × currentMinimum - encodedValue
```

```text
Encoded Entry Condition:

storedValue < currentMinimum
```

---

## 11.10 Maximum Width Ramp Formula

```text
Valid Ramp = nums[i] <= nums[j] and i < j

Width = j - i

Maximum Width = max(maxWidth, j - i)
```

### Candidate Construction

```python
for i in range(n):
    if not stack or nums[i] < nums[stack[-1]]:
        stack.append(i)
```

### Reverse Traversal

```python
for j in range(n - 1, -1, -1):
    while stack and nums[stack[-1]] <= nums[j]:
        i = stack.pop()
        maxWidth = max(maxWidth, j - i)
```

---

## 11.11 Boundary Technique – Advanced Revision

### When to Identify

- Largest rectangle.
- Maximum width with minimum height.
- Expand towards both sides.
- Find nearest smaller boundaries.

### Important Formulas

```text
Left Boundary = Previous Smaller Index

Right Boundary = Next Smaller Index

Width = Right Boundary - Left Boundary - 1

Area = height[i] × Width
```

### Default Boundaries

```text
No Previous Smaller Element = -1

No Next Smaller Element = n
```

### Related Problem

- 84. Largest Rectangle in Histogram

---

## 11.12 Contribution Technique – Advanced Revision

### When to Identify

- Sum of minimums across all subarrays.
- Sum of maximums across all subarrays.
- Sum of subarray ranges.
- Count subarrays in which an element is the minimum or maximum.

### Important Observation

Instead of generating every subarray, calculate how many subarrays each element contributes to.

### Important Formulas

```text
Left Choices = i - Previous Boundary

Right Choices = Next Boundary - i

Number of Subarrays = Left Choices × Right Choices

Contribution = nums[i] × Left Choices × Right Choices
```

### Sum of Subarray Minimums

```text
Minimum Contribution =
    nums[i] × (i - previousSmaller)
            × (nextSmallerOrEqual - i)
```

### Sum of Subarray Maximums

```text
Maximum Contribution =
    nums[i] × (i - previousGreater)
            × (nextGreaterOrEqual - i)
```

### Sum of Subarray Ranges

```text
Range = Maximum - Minimum

Sum of Subarray Ranges =
    Sum of Subarray Maximums
    -
    Sum of Subarray Minimums
```

### Duplicate Handling

Use a strict comparison on one side and a non-strict comparison on the other.

| Requirement | Previous Boundary | Next Boundary |
|---|---|---|
| Sum of Minimums | Smaller `<` | Smaller or Equal `<=` |
| Sum of Maximums | Greater `>` | Greater or Equal `>=` |

The opposite assignment of strictness also works when used consistently.

### Example

```text
nums = [3,1,2]

Consider nums[1] = 1

Previous Smaller Index = -1
Next Smaller or Equal Index = 3

Left Choices = 1 - (-1) = 2

Right Choices = 3 - 1 = 2

Total Subarrays = 2 × 2 = 4

Contribution = 1 × 4 = 4
```

The four subarrays are:

```text
[1]
[3,1]
[1,2]
[3,1,2]
```

### Related Problems

- 907. Sum of Subarray Minimums
- 2104. Sum of Subarray Ranges

---

# 12. Interview Follow-up Questions

## Q1. Why use a stack?

A stack provides efficient access to the most recently encountered unresolved element and supports insertion and removal from the same end.

---

## Q2. Why is a Monotonic Stack O(n) despite nested loops?

Each element is pushed once and popped at most once.

Across the entire traversal, the number of stack operations is linear.

---

## Q3. When should we use an increasing stack?

When searching for smaller elements or smaller boundaries.

Examples include:

- Next Smaller Element.
- Previous Smaller Element.
- Largest Rectangle in Histogram.
- Sum of Subarray Minimums.

---

## Q4. When should we use a decreasing stack?

When searching for greater elements or greater boundaries.

Examples include:

- Next Greater Element.
- Previous Greater Element.
- Daily Temperatures.
- Online Stock Span.

---

## Q5. Why store indices instead of values?

Indices allow us to:

- Retrieve actual values.
- Calculate distances.
- Calculate widths.
- Update previous answer positions.
- Maintain boundaries.

---

## Q6. Why use `while` instead of `if`?

A single incoming element may resolve multiple previously encountered elements.

An `if` condition processes only one matching element.

---

## Q7. How do we decide between `<` and `<=`?

Check two things:

1. Whether equal elements satisfy the problem's condition.
2. Whether the algorithm resolves previous elements or searches for a surviving boundary.

For example:

- Daily Temperatures requires strictly warmer days.
- Online Stock Span includes equal prices.
- Maximum Width Ramp permits equal endpoint values.

---

## Q8. Why traverse a circular array twice?

Some elements may have their next greater element near the beginning of the array.

Two traversals simulate wrapping around without physically duplicating the array.

---

## Q9. Why push indices only during the first circular traversal?

Every original index is already introduced during the first traversal.

The second traversal provides the remaining circular comparisons.

---

## Q10. Why is Online Stock Span O(1) amortized?

Each price enters the stack once and leaves at most once.

Across `n` calls, the total work is O(n).

A single call can still take O(n) in the worst case.

---

## Q11. Why can we add an entire previous stock span?

Every price represented by the previous span is less than or equal to its stored price.

If the current price is greater than or equal to that stored price, the entire previous span is valid.

---

## Q12. Why do we need two traversals for Maximum Width Ramp?

The first traversal identifies useful starting positions.

The second traversal visits possible ending positions from farthest to nearest.

Together, these traversals eliminate unnecessary pair comparisons.

---

## Q13. Why can a starting index be permanently removed in Maximum Width Ramp?

The first valid ending index encountered during reverse traversal is the farthest possible matching index.

Any later comparison can only produce a smaller or equal width.

---

## Q14. Can Min Stack be implemented with O(1) auxiliary space?

Yes.

Mathematical encoding preserves previous minimum information inside the stored stack values.

```text
Encode = 2 × newMinimum - previousMinimum

Restore = 2 × currentMinimum - encodedValue
```

---

## Q15. Why does using one stack with tuples still require O(n) auxiliary space?

Every element stores an additional minimum value.

With `n` elements, there are `n` additional stored values.

---

## Q16. What is the difference between a Stack and a Monotonic Stack?

A normal stack follows LIFO ordering.

A Monotonic Stack additionally maintains an increasing or decreasing order by removing elements that violate the required condition.

---

## Q17. What is the difference between a Monotonic Stack and a Monotonic Deque?

| Feature | Monotonic Stack | Monotonic Deque |
|---|---|---|
| Removal | One end | Both ends |
| Typical Use | Nearest greater or smaller | Sliding window maximum or minimum |
| Expired Elements | Usually unnecessary | Removed from the front |
| Dominated Elements | Removed from the top | Removed from the back |
| Example | Daily Temperatures | Sliding Window Maximum |

---

# 13. Practice Tracker

## Part 1 – Normal Stack

| Problem | Difficulty | Pattern | Status |
|---|---|---|---|
| [150. Evaluate Reverse Polish Notation](https://leetcode.com/problems/evaluate-reverse-polish-notation/) | Medium | Expression Evaluation | ✅ Completed |
| [155. Min Stack](https://leetcode.com/problems/min-stack/) | Medium | Auxiliary Stack and Tuples | ✅ Completed |

## Part 2 – Monotonic Stack

| Problem | Difficulty | Pattern | Status |
|---|---|---|---|
| [739. Daily Temperatures](https://leetcode.com/problems/daily-temperatures/) | Medium | Next Greater Element | ✅ Completed |
| [503. Next Greater Element II](https://leetcode.com/problems/next-greater-element-ii/) | Medium | Circular Monotonic Stack | ✅ Completed |
| [901. Online Stock Span](https://leetcode.com/problems/online-stock-span/) | Medium | Previous Greater Element | ✅ Completed |
| [962. Maximum Width Ramp](https://leetcode.com/problems/maximum-width-ramp/) | Medium | Candidate Stack + Reverse Traversal | ✅ Completed |

## Previously Covered Stack Problems

| Problem | Difficulty | Pattern | Status |
|---|---|---|---|
| [394. Decode String](https://leetcode.com/problems/decode-string/) | Medium | Nested String Parsing | ✅ Completed in Pattern 05 |

## Phase 2 – Advanced Revision

| Problem | Difficulty | Pattern | Priority | Status |
|---|---|---|---|---|
| [84. Largest Rectangle in Histogram](https://leetcode.com/problems/largest-rectangle-in-histogram/) | Hard | Boundary Technique | High | ⬜ Pending |
| [907. Sum of Subarray Minimums](https://leetcode.com/problems/sum-of-subarray-minimums/) | Medium | Contribution Technique | High | ⬜ Pending |
| [2104. Sum of Subarray Ranges](https://leetcode.com/problems/sum-of-subarray-ranges/) | Medium | Contribution Technique | Medium | ⬜ Pending |
| [402. Remove K Digits](https://leetcode.com/problems/remove-k-digits/) | Medium | Greedy + Monotonic Stack | Medium | ⬜ Pending |
| [735. Asteroid Collision](https://leetcode.com/problems/asteroid-collision/) | Medium | Simulation Stack | Medium | ⬜ Pending |

## Progress Summary

| Category | Completed |
|---|---:|
| Normal Stack | 2/2 |
| Monotonic Stack | 4/4 |
| Phase 1 Total | 6/6 |
| Advanced Revision | 0/5 |

---

# 14. Final Revision Cheat Sheet

## Pattern Identification

| When You See | Think Of |
|---|---|
| Recently encountered element | Stack |
| Nested expression | Stack |
| Expression evaluation | Stack |
| Maintain minimum history | Auxiliary Stack |
| Next greater element | Decreasing Stack |
| Previous greater element | Decreasing Stack |
| Next smaller element | Increasing Stack |
| Previous smaller element | Increasing Stack |
| Circular traversal | Modulo |
| Consecutive previous count | Accumulated Span |
| Maximum width | Candidate Stack + Reverse Traversal |
| Largest rectangle | Boundary Technique |
| Sum of subarray minimums | Contribution Technique |
| Collision | Simulation Stack |
| Remove K elements greedily | Greedy Monotonic Stack |
| Sliding window maximum | Monotonic Deque |

---

## Monotonic Stack Master Table

Assuming left-to-right traversal:

| Requirement | Pop While | Answer Position |
|---|---|---|
| Next Greater | `top < current` | Popped index |
| Next Smaller | `top > current` | Popped index |
| Previous Greater | `top <= current` | Current index |
| Previous Smaller | `top >= current` | Current index |

---

## Problem-Specific Cheat Sheet

| Problem | Store | Pop Condition | Answer |
|---|---|---|---|
| Evaluate RPN | Operands | Operator encountered | Arithmetic result |
| Min Stack | Value and minimum | Explicit pop | Minimum at top |
| Daily Temperatures | Indices | `top < current` | `i - poppedIndex` |
| Next Greater Element II | Indices | `top < current` | `nums[idx]` |
| Online Stock Span | Price and span | `top <= current` | Accumulated span |
| Maximum Width Ramp | Candidate indices | `top <= current` | `max(width, j - i)` |

---

## Important Formulas in One Place

```text
NORMAL STACK
------------

First Pop  = Right Operand
Second Pop = Left Operand

Division = int(left / right)


MIN STACK
---------

CurrentMin = min(value, previousMin)

Encode = 2 × newMin - previousMin

Restore = 2 × currentMin - encodedValue


NEXT GREATER ELEMENT
--------------------

Distance = Current Index - Popped Index


PREVIOUS GREATER ELEMENT
------------------------

Distance = Current Index - Previous Greater Index


CIRCULAR ARRAY
--------------

Traversal = 2 × n

Circular Index = i % n

Push Condition = i < n


STOCK SPAN
----------

Initial Span = 1

Current Span = 1 + Sum of Popped Spans


MAXIMUM WIDTH RAMP
------------------

Valid Ramp = nums[i] <= nums[j] and i < j

Width = j - i

Maximum Width = max(maxWidth, width)


BOUNDARY TECHNIQUE
------------------

Left Boundary = Previous Smaller Index

Right Boundary = Next Smaller Index

Width = Right Boundary - Left Boundary - 1

Area = Height × Width


CONTRIBUTION TECHNIQUE
----------------------

Left Choices = i - Previous Boundary

Right Choices = Next Boundary - i

Count = Left Choices × Right Choices

Contribution = nums[i] × Count

Sum of Ranges = Sum of Maximums - Sum of Minimums
```

---

## How to Explain the Approach in an Interview

### Normal Stack

> My initial observation is that every operation depends on the most recently encountered unresolved element. A stack naturally supports this behavior through LIFO ordering. I can process the input once, push intermediate values and remove them whenever the required operation is encountered.

### Monotonic Stack

> My brute-force approach would repeatedly search for the next greater or smaller element, which could take O(n²) time. I can optimize this by maintaining a monotonic stack of unresolved indices. Whenever a new element satisfies the required condition, I resolve the corresponding previous indices. Each index is pushed once and popped at most once, resulting in O(n) time.

### Circular Monotonic Stack

> Since the array is circular, a greater element may appear before the current position. I can simulate circular traversal by iterating twice and using modulo to obtain valid indices. I only push indices during the first traversal and use the remaining iterations to resolve outstanding elements.

### Online Stock Span

> Instead of checking every historical price again, I can store each price together with its previously calculated span. Whenever the current price is greater than or equal to the price at the top of the stack, I can include its entire span. This gives O(1) amortized time per operation.

### Maximum Width Ramp

> To maximize the width, I want the earliest possible starting index and the farthest valid ending index. I first maintain a decreasing stack of candidate starting indices. Then I traverse from right to left so that the first valid ending position for each candidate gives its maximum possible width.

---

# 15. Memory Tricks

## Golden Rule 1 – Stack Identification

```text
Most Recently Encountered → Stack
```

## Golden Rule 2 – Monotonic Stack Identification

```text
Nearest Greater or Smaller → Monotonic Stack
```

## Golden Rule 3 – Stack Direction

```text
Greater Element → Decreasing Stack

Smaller Element → Increasing Stack
```

## Golden Rule 4 – Answer Timing

For left-to-right traversal:

```text
Next Element → Answer While Popping

Previous Element → Answer After Popping
```

## Golden Rule 5 – What to Store

```text
Value Required       → Store Values

Distance Required    → Store Indices

Width Required       → Store Indices

Historical Minimum   → Store Tuples

Accumulated Count    → Store Tuples
```

## Golden Rule 6 – Circular Arrays

```text
Circular Array → Traverse Twice

Valid Index → Modulo

First Pass → Push and Resolve

Second Pass → Only Resolve
```

## Golden Rule 7 – Nearest vs Farthest

```text
Nearest Greater
    → Resolve pending elements during forward traversal

Farthest Greater or Equal
    → Build useful candidates
    → Resolve through reverse traversal
```

## Golden Rule 8 – Duplicate Handling

```text
Strictly Greater → Greater values only

Greater or Equal → Include equal values

Contribution Problems
    → Strict comparison on one side
    → Non-strict comparison on the other
```

## Golden Rule 9 – Complexity

```text
Push Once + Pop At Most Once = O(n)
```

## Golden Rule 10 – Advanced Pattern Recognition

```text
All Subarrays + Minimum/Maximum + Sum
    → Contribution Technique

Maximum Rectangle + Width
    → Boundary Technique

Fixed Window + Minimum/Maximum
    → Monotonic Deque

Remove Elements + Smallest Sequence
    → Greedy + Monotonic Stack
```

---

## Final Revision Checklist

- [x] Understand LIFO behavior.
- [x] Understand basic stack operations.
- [x] Evaluate Reverse Polish Notation.
- [x] Handle negative division correctly.
- [x] Implement Min Stack using two stacks.
- [x] Implement Min Stack using tuples.
- [x] Understand increasing and decreasing stacks.
- [x] Identify Next Greater Element problems.
- [x] Identify Previous Greater Element problems.
- [x] Understand when to store indices.
- [x] Handle circular arrays using modulo.
- [x] Understand accumulated stock spans.
- [x] Understand reverse traversal for maximum width.
- [x] Understand amortized time complexity.
- [x] Understand strict and non-strict comparisons.
- [ ] Practice mathematical encoding independently.
- [ ] Practice histogram boundary problems.
- [ ] Practice contribution technique.
- [ ] Practice greedy monotonic stack problems.
- [ ] Practice collision simulation.

---

**Pattern 07 – Stack & Monotonic Stack | Phase 1 Completed ✅**

**Next Pattern → Pattern 08 – Binary Search**
