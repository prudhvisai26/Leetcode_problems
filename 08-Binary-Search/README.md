# Pattern 08 – Binary Search

## 📚 Table of Contents

1. [Introduction](#1-introduction)
2. [Types of Binary Search](#2-types-of-binary-search)
3. [How to Identify Binary Search Problems](#3-how-to-identify-binary-search-problems)
4. [Binary Search Variations and Templates](#4-binary-search-variations-and-templates)
5. [Python Concepts and Important Operations](#5-python-concepts-and-important-operations)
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

## What is Binary Search?

Binary Search is a searching algorithm that repeatedly eliminates approximately half of the remaining search space based on a comparison or feasibility condition.

It reduces the number of candidates from `n` to approximately `log₂(n)` iterations.

### Example

```text
nums = [1, 3, 5, 7, 9, 11, 13, 15]

target = 11
```

| Left | Right | Mid | nums[mid] | Action |
|---:|---:|---:|---:|---|
| 0 | 7 | 3 | 7 | Search right |
| 4 | 7 | 5 | 11 | Target found |

```text
Output = 5
```

## Why Do We Use Binary Search?

- Efficiently search sorted arrays.
- Find the first or last occurrence of an element.
- Find insertion positions.
- Search rotated sorted arrays.
- Find minimum or maximum feasible answers.
- Search sorted matrices.
- Optimize problems involving large answer ranges.
- Reduce O(n²) or O(n × R) solutions to more efficient solutions.

## Fundamental Requirement

Binary search requires a property that allows us to safely eliminate a portion of the search space.

This property can come from:

- A sorted array.
- A partially sorted array.
- A monotonic feasibility condition.
- A directional property that guarantees an answer in one half.

## What is Monotonicity?

A monotonic condition changes in only one direction as the candidate value increases.

### Increasing Feasibility

```text
Candidate = [1, 2, 3, 4, 5, 6, 7, 8]

Possible  = [F, F, F, T, T, T, T, T]
                      ↑
                  First True
```

Once a candidate becomes feasible, every larger candidate is also feasible.

### Decreasing Feasibility

```text
Candidate = [1, 2, 3, 4, 5, 6, 7, 8]

Possible  = [T, T, T, T, F, F, F, F]
                      ↑
                   Last True
```

Once a candidate becomes infeasible, every larger candidate is also infeasible.

This property forms the foundation of **Binary Search on Answer**.

---

## Why is Binary Search O(log n)?

Every iteration eliminates approximately half of the search space.

```text
Initial Search Space = 32

Iteration 1 → 16
Iteration 2 → 8
Iteration 3 → 4
Iteration 4 → 2
Iteration 5 → 1
```

### Mathematical Explanation

```text
After 1 iteration → n / 2

After 2 iterations → n / 4

After 3 iterations → n / 8

After k iterations → n / 2ᵏ
```

When one candidate remains:

```text
n / 2ᵏ = 1

n = 2ᵏ

k = log₂(n)
```

Therefore:

```text
Time Complexity = O(log n)
```

## Linear Search vs Binary Search

| Feature | Linear Search | Binary Search |
|---|---|---|
| Search strategy | Check elements individually | Eliminate half the search space |
| Time complexity | O(n) | O(log n) |
| Iterative space complexity | O(1) | O(1) |
| Sorted input required | No | For standard array search |
| Monotonic feasibility required | No | For binary search on answer |

### Approximate Number of Worst-Case Comparisons

| Input Size | Linear Search | Binary Search |
|---:|---:|---:|
| 10 | 10 | 4 |
| 100 | 100 | 7 |
| 1,000 | 1,000 | 10 |
| 10,000 | 10,000 | 14 |
| 100,000 | 100,000 | 17 |
| 1,000,000 | 1,000,000 | 20 |
| 1,000,000,000 | 1,000,000,000 | 30 |

---

# 2. Types of Binary Search

## 2.1 Standard Binary Search

Used to find the exact position of a target in a sorted array.

### When to Use

- Sorted array.
- Exact target search.
- Membership checking.
- O(log n) search requirement.

### Example

```text
nums = [1, 3, 5, 7, 9]

target = 7

Output = 3
```

### Template

```python
def binarySearch(nums, target):
    left, right = 0, len(nums) - 1

    while left <= right:
        mid = left + (right - left) // 2

        if nums[mid] == target:
            return mid

        elif nums[mid] < target:
            left = mid + 1

        else:
            right = mid - 1

    return -1
```

**Time Complexity:** O(log n)

**Space Complexity:** O(1)

---

## 2.2 Boundary Binary Search

Used to find the first or last position satisfying a particular condition.

### When to Use

- First occurrence.
- Last occurrence.
- Lower bound.
- Upper bound.
- Frequency of a target.
- Insertion position.
- First valid position.
- Last valid position.

### Example

```text
nums = [1, 2, 2, 2, 3, 5]

target = 2

First Occurrence = 1
Last Occurrence  = 3
Frequency        = 3
Lower Bound      = 1
Upper Bound      = 4
```

### Important Observation

When the target is found, save its position and continue searching towards the required boundary.

---

## 2.3 Modified Binary Search

Used when an array has a special ordering property that requires additional logic before eliminating half of the search space.

### When to Use

- Rotated sorted arrays.
- Finding rotation points.
- Finding peak elements.
- Searching sorted matrices.
- Finding a single element among pairs.

### Problems

- 33. Search in Rotated Sorted Array
- 153. Find Minimum in Rotated Sorted Array
- 74. Search a 2D Matrix
- 162. Find Peak Element
- 540. Single Element in a Sorted Array

---

## 2.4 Binary Search on Answer

Used when the objective is to find the minimum or maximum feasible answer within a range of possible values.

The original input array does not need to be sorted.

### When to Use

- Minimum possible speed.
- Minimum shipping capacity.
- Minimum number of days.
- Minimum possible divisor.
- Minimize the maximum value.
- Maximize the minimum value.
- Largest possible minimum distance.

### Examples

| Problem | Search Space |
|---|---|
| Koko Eating Bananas | Eating speed |
| Ship Packages Within D Days | Ship capacity |
| Minimum Days to Make Bouquets | Number of days |
| Smallest Divisor Given a Threshold | Divisor |
| Magnetic Force Between Two Balls | Minimum distance |
| Split Array Largest Sum | Maximum allowed subarray sum |

### Important Observation

Binary search operates on candidate answers.

A feasibility function determines which candidates satisfy the problem requirements.

---

## Binary Search Pattern Comparison

| Pattern | Search Space | Objective |
|---|---|---|
| Standard Binary Search | Array indices | Exact target |
| First Occurrence | Array indices | Leftmost target |
| Last Occurrence | Array indices | Rightmost target |
| Lower Bound | Array indices | First element ≥ target |
| Upper Bound | Array indices | First element > target |
| Rotated Binary Search | Partially sorted indices | Target or rotation point |
| Matrix Binary Search | Virtual array indices | Exact target |
| Minimum Feasible Answer | Possible answers | First True |
| Maximum Feasible Answer | Possible answers | Last True |

---

# 3. How to Identify Binary Search Problems

## Important Keywords

| Problem Statement Keywords | Pattern to Consider |
|---|---|
| Sorted array | Standard Binary Search |
| Non-decreasing array | Binary Search |
| First occurrence | Boundary Search |
| Last occurrence | Boundary Search |
| Number of occurrences | Lower Bound + Upper Bound |
| First element greater than or equal to target | Lower Bound |
| First element strictly greater than target | Upper Bound |
| Insert position | Lower Bound |
| Rotated sorted array | Modified Binary Search |
| Minimum in rotated array | Rotation Point Search |
| Number of rotations | Minimum Element Index |
| Peak element | Binary Search on Slope |
| Sorted 2D matrix | Virtual 1D Binary Search |
| Minimum eating speed | Binary Search on Answer |
| Minimum shipping capacity | Binary Search on Answer |
| Minimum number of days | Binary Search on Answer |
| Minimum possible divisor | Binary Search on Answer |
| Minimize the maximum | First True |
| Maximize the minimum | Last True |
| Maximum minimum distance | Last True |
| O(log n) requirement | Consider Binary Search |
| Very large range of possible answers | Check for monotonic feasibility |

---

## How to Identify Binary Search on Answer

Ask yourself the following questions.

### Question 1 – Am I Finding a Minimum or Maximum Possible Answer?

Examples:

- Minimum speed.
- Minimum days.
- Minimum capacity.
- Maximum distance.
- Minimum maximum workload.

### Question 2 – Can I Determine the Search Boundaries?

Examples:

```text
Minimum Speed = 1
Maximum Speed = max(piles)
```

```text
Minimum Capacity = max(weights)
Maximum Capacity = sum(weights)
```

### Question 3 – Can I Check Whether a Candidate Answer Works?

Examples:

```text
Can Koko finish at speed 5?

Can the packages be shipped with capacity 15?

Can we create 3 bouquets by day 7?
```

### Question 4 – Is the Feasibility Condition Monotonic?

If a particular candidate works, do all larger candidates work?

Alternatively, if a candidate works, do all smaller candidates work?

If the answer is yes, Binary Search on Answer is a strong candidate.

---

## Important Problem Recognition Example

```text
piles = [3, 6, 7, 11]

h = 8
```

| Eating Speed | Total Hours | Possible |
|---:|---:|---|
| 1 | 27 | False |
| 2 | 15 | False |
| 3 | 10 | False |
| 4 | 8 | True |
| 5 | 8 | True |
| 6 | 6 | True |
| 7 | 5 | True |
| 8 | 5 | True |
| 9 | 5 | True |
| 10 | 5 | True |
| 11 | 4 | True |

```text
Speed    = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11]

Possible = [F, F, F, T, T, T, T, T, T, T,  T]
                     ↑
                 First True
```

Although the piles may appear in any order, the feasibility of eating speeds is monotonic.

---

# 4. Binary Search Variations and Templates

## 4.1 Standard Binary Search

### Template

```python
def binarySearch(nums, target):
    left, right = 0, len(nums) - 1

    while left <= right:
        mid = left + (right - left) // 2

        if nums[mid] == target:
            return mid

        if nums[mid] < target:
            left = mid + 1

        else:
            right = mid - 1

    return -1
```

### Important Conditions

| Condition | Action |
|---|---|
| `nums[mid] == target` | Return mid |
| `nums[mid] < target` | `left = mid + 1` |
| `nums[mid] > target` | `right = mid - 1` |

---

## 4.2 First Occurrence

Find the leftmost occurrence of the target.

```python
def firstOccurrence(nums, target):
    left, right = 0, len(nums) - 1
    result = -1

    while left <= right:
        mid = (left + right) // 2

        if nums[mid] == target:
            result = mid
            right = mid - 1

        elif nums[mid] < target:
            left = mid + 1

        else:
            right = mid - 1

    return result
```

### Memory Trick

```text
Find Target → Store Index → Go Left
```

---

## 4.3 Last Occurrence

Find the rightmost occurrence of the target.

```python
def lastOccurrence(nums, target):
    left, right = 0, len(nums) - 1
    result = -1

    while left <= right:
        mid = (left + right) // 2

        if nums[mid] == target:
            result = mid
            left = mid + 1

        elif nums[mid] < target:
            left = mid + 1

        else:
            right = mid - 1

    return result
```

### Memory Trick

```text
Find Target → Store Index → Go Right
```

---

## 4.4 Lower Bound

The lower bound is the first index where the element is greater than or equal to the target.

```text
Lower Bound = First index where nums[i] >= target
```

If no such element exists, return `n`.

### Example

```text
nums = [1, 2, 2, 2, 4, 6]
```

| Target | Lower Bound |
|---:|---:|
| 0 | 0 |
| 1 | 0 |
| 2 | 1 |
| 3 | 4 |
| 4 | 4 |
| 5 | 5 |
| 7 | 6 |

### Template

```python
def lowerBound(nums, target):
    left, right = 0, len(nums) - 1

    while left <= right:
        mid = (left + right) // 2

        if nums[mid] >= target:
            right = mid - 1
        else:
            left = mid + 1

    return left
```

### Applications

- First occurrence.
- Search insert position.
- Number of elements smaller than the target.
- Ceiling of a target, when available.

---

## 4.5 Upper Bound

The upper bound is the first index where the element is strictly greater than the target.

```text
Upper Bound = First index where nums[i] > target
```

If no such element exists, return `n`.

### Example

```text
nums = [1, 2, 2, 2, 4, 6]
```

| Target | Upper Bound |
|---:|---:|
| 0 | 0 |
| 1 | 1 |
| 2 | 4 |
| 3 | 4 |
| 4 | 5 |
| 5 | 5 |
| 7 | 6 |

### Template

```python
def upperBound(nums, target):
    left, right = 0, len(nums) - 1

    while left <= right:
        mid = (left + right) // 2

        if nums[mid] > target:
            right = mid - 1
        else:
            left = mid + 1

    return left
```

### Applications

- Last occurrence.
- Frequency of a target.
- Number of elements less than or equal to the target.
- Floor of a target, when available.

---

## 4.6 Lower Bound vs Upper Bound

```text
nums   = [1, 2, 2, 2, 4, 6]
index  = [0, 1, 2, 3, 4, 5]

target = 2

Lower Bound = 1
Upper Bound = 4
```

| Requirement | Formula |
|---|---|
| Lower Bound | First index where value ≥ target |
| Upper Bound | First index where value > target |
| First occurrence | Lower Bound, after checking existence |
| Last occurrence | Upper Bound − 1, after checking existence |
| Frequency | Upper Bound − Lower Bound |
| Count of elements < target | Lower Bound |
| Count of elements ≤ target | Upper Bound |
| Count of elements ≥ target | n − Lower Bound |
| Count of elements > target | n − Upper Bound |

---

## 4.7 Floor and Ceiling

### Floor

The largest element less than or equal to the target.

```text
Floor Index = Upper Bound - 1
```

### Ceiling

The smallest element greater than or equal to the target.

```text
Ceiling Index = Lower Bound
```

### Example

```text
nums = [1, 3, 5, 7, 9]

target = 6

Floor   = 5
Ceiling = 7
```

### Implementation

```python
from bisect import bisect_left, bisect_right

def floorAndCeiling(nums, target):
    floorIndex = bisect_right(nums, target) - 1
    ceilIndex = bisect_left(nums, target)

    floorValue = nums[floorIndex] if floorIndex >= 0 else None
    ceilValue = nums[ceilIndex] if ceilIndex < len(nums) else None

    return floorValue, ceilValue
```

---

## 4.8 Binary Search on Answer – Minimum Feasible Value

### Feasibility Pattern

```text
[False, False, False, True, True, True]
                       ↑
                   First True
```

### Template 1 – Inclusive Search

```python
def minimumFeasible(left, right, isPossible):
    while left <= right:
        mid = left + (right - left) // 2

        if isPossible(mid):
            right = mid - 1
        else:
            left = mid + 1

    return left
```

### Template 2 – Convergence Search

```python
def minimumFeasible(left, right, isPossible):
    while left < right:
        mid = left + (right - left) // 2

        if isPossible(mid):
            right = mid
        else:
            left = mid + 1

    return left
```

The convergence template assumes a feasible answer exists within the initial search interval.

### Memory Trick

```text
Possible   → Try Smaller
Impossible → Try Larger

Return First True
```

### Problems

- 875. Koko Eating Bananas
- 1011. Capacity To Ship Packages Within D Days
- 1482. Minimum Number of Days to Make m Bouquets
- 1283. Find the Smallest Divisor Given a Threshold
- 410. Split Array Largest Sum

---

## 4.9 Binary Search on Answer – Maximum Feasible Value

### Feasibility Pattern

```text
[True, True, True, False, False, False]
              ↑
          Last True
```

### Template 1 – Inclusive Search

```python
def maximumFeasible(left, right, isPossible):
    while left <= right:
        mid = left + (right - left) // 2

        if isPossible(mid):
            left = mid + 1
        else:
            right = mid - 1

    return right
```

### Template 2 – Convergence Search

```python
def maximumFeasible(left, right, isPossible):
    while left < right:
        mid = left + (right - left + 1) // 2

        if isPossible(mid):
            left = mid
        else:
            right = mid - 1

    return left
```

### Why Use the Upper Midpoint?

Consider:

```text
left = 4
right = 5
```

Using the lower midpoint:

```text
mid = (4 + 5) // 2 = 4
```

If the candidate is feasible:

```text
left = mid = 4
```

The search interval remains unchanged, causing an infinite loop.

Using the upper midpoint:

```text
mid = (4 + 5 + 1) // 2 = 5
```

The search interval makes progress.

### Memory Trick

```text
Possible   → Try Larger
Impossible → Try Smaller

Return Last True
```

### Problems

- 1552. Magnetic Force Between Two Balls
- Aggressive Cows
- 2226. Maximum Candies Allocated to K Children

---

## 4.10 Choosing Between `left <= right` and `left < right`

| Feature | Inclusive Search | Convergence Search |
|---|---|---|
| Loop condition | `left <= right` | `left < right` |
| Termination | Search space becomes empty | One candidate remains |
| Left update | `mid + 1` | `mid + 1` or `mid` |
| Right update | `mid - 1` | `mid` or `mid - 1` |
| Exact target | Commonly used | Requires final validation |
| Boundary search | Supported | Supported |
| Return | Depends on the objective | Remaining candidate |

### Minimum Feasible Answer

| Condition | Inclusive Template | Convergence Template |
|---|---|---|
| Loop | `left <= right` | `left < right` |
| Possible | `right = mid - 1` | `right = mid` |
| Impossible | `left = mid + 1` | `left = mid + 1` |
| Return | `left` | `left` |

### Maximum Feasible Answer

| Condition | Inclusive Template | Convergence Template |
|---|---|---|
| Loop | `left <= right` | `left < right` |
| Midpoint | Lower | Upper |
| Possible | `left = mid + 1` | `left = mid` |
| Impossible | `right = mid - 1` | `right = mid - 1` |
| Return | `right` | `left` |

### Important Rule

Always maintain a consistent search interval and guarantee that every iteration reduces its size.

---

# 5. Python Concepts and Important Operations

## 5.1 Calculate the Middle Index

```python
mid = (left + right) // 2
```

### Overflow-Safe Formula

```python
mid = left + (right - left) // 2
```

Both formulas work in Python because Python integers support arbitrary precision.

The second formula is useful in languages with fixed-width integer types.

---

## 5.2 Lower Midpoint

```python
mid = (left + right) // 2
```

```text
left = 4
right = 5

mid = 4
```

## 5.3 Upper Midpoint

```python
mid = (left + right + 1) // 2
```

```text
left = 4
right = 5

mid = 5
```

---

## 5.4 Integer Division

```python
print(11 // 4)
```

```text
Output = 2
```

## 5.5 Modulo

```python
print(11 % 4)
```

```text
Output = 3
```

---

## 5.6 Ceiling Division

### Method 1 – Using Math

```python
import math

hours = math.ceil(pile / speed)
```

### Method 2 – Division and Modulo

```python
hours = pile // speed

if pile % speed != 0:
    hours += 1
```

### Method 3 – Integer Ceiling Division

```python
hours = (pile + speed - 1) // speed
```

### Important Formula

For positive integers:

```text
ceil(a / b) = (a + b - 1) // b
```

### Example

| a | b | Normal Division | Floor Division | Ceiling Division |
|---:|---:|---:|---:|---:|
| 3 | 4 | 0.75 | 0 | 1 |
| 6 | 4 | 1.50 | 1 | 2 |
| 7 | 4 | 1.75 | 1 | 2 |
| 8 | 4 | 2.00 | 2 | 2 |
| 11 | 4 | 2.75 | 2 | 3 |

---

## 5.7 Python Bisect Module

```python
from bisect import bisect_left, bisect_right
```

### Lower Bound

```python
nums = [1, 2, 2, 2, 4, 6]

index = bisect_left(nums, 2)

print(index)
```

```text
Output = 1
```

### Upper Bound

```python
index = bisect_right(nums, 2)

print(index)
```

```text
Output = 4
```

### Frequency

```python
frequency = bisect_right(nums, target) - bisect_left(nums, target)
```

### Check Whether a Target Exists

```python
idx = bisect_left(nums, target)

exists = idx < len(nums) and nums[idx] == target
```

### Complexity

| Operation | Time Complexity |
|---|---|
| `bisect_left()` | O(log n) |
| `bisect_right()` | O(log n) |
| `insort_left()` | O(n) |
| `insort_right()` | O(n) |

Insertion into a Python list requires shifting elements.

---

## 5.8 Nested Helper Functions

A nested function can directly access variables from its enclosing function.

```python
def solve(nums, target):

    def binarySearch(findFirst):
        left, right = 0, len(nums) - 1

        # Access nums and target directly.

    first = binarySearch(True)
    last = binarySearch(False)
```

### Benefits

- Avoid duplicate code.
- Reuse binary search logic.
- Separate feasibility checks from search logic.
- Improve readability.

---

## 5.9 Converting 1D Index to 2D Coordinates

```python
row = index // cols
col = index % cols
```

Alternatively:

```python
row, col = divmod(index, cols)
```

### Reverse Conversion

```python
index = row * cols + col
```

---

# 6. Problems Practiced

# Part 1 – Modified Binary Search

---

## 6.1 [34. Find First and Last Position of Element in Sorted Array](https://leetcode.com/problems/find-first-and-last-position-of-element-in-sorted-array/)

**Difficulty:** Medium

**Pattern:** Boundary Binary Search | First and Last Occurrence

### Problem Statement

Given a sorted array and a target, find the starting and ending positions of the target.

If the target does not exist, return `[-1, -1]`.

The solution must run in O(log n) time.

### Example

```text
Input: nums = [5,7,7,8,8,10], target = 8

Output: [3,4]
```

### How to Identify

- Sorted array.
- Duplicate elements.
- First occurrence.
- Last occurrence.
- O(log n) requirement.

---

### Approach 1 – Brute Force

1. Initialize the first and last positions to `-1`.
2. Traverse the array.
3. Store the first matching index when the target is encountered.
4. Update the last matching index for every occurrence.
5. Return both positions.

### Implementation

```python
class Solution:
    def searchRange(self, nums: list[int], target: int) -> list[int]:
        first = last = -1

        for i in range(len(nums)):
            if nums[i] == target:
                if first == -1:
                    first = i

                last = i

        return [first, last]
```

**Time Complexity:** O(n)

**Space Complexity:** O(1)

### Bottleneck

The entire array is traversed without utilizing its sorted property.

---

### Approach 2 – Two Modified Binary Searches

#### Intuition

Normal binary search returns immediately when the target is found.

For boundary search, save the current occurrence and continue searching for an earlier or later occurrence.

### First Occurrence

```text
Target Found → Store Index → Search Left
```

### Last Occurrence

```text
Target Found → Store Index → Search Right
```

### Important Conditions

| Condition | First Occurrence | Last Occurrence |
|---|---|---|
| `nums[mid] < target` | `left = mid + 1` | `left = mid + 1` |
| `nums[mid] > target` | `right = mid - 1` | `right = mid - 1` |
| `nums[mid] == target` | Store mid, search left | Store mid, search right |

### Algorithm

1. Create a reusable binary search helper function.
2. Initialize the result to `-1`.
3. Perform standard binary search.
4. Save the matching index when the target is found.
5. Continue towards the requested boundary.
6. Call the helper twice.

### Optimal Implementation

```python
class Solution:
    def searchRange(self, nums: list[int], target: int) -> list[int]:

        def binarySearch(findFirst: bool) -> int:
            left, right = 0, len(nums) - 1
            result = -1

            while left <= right:
                mid = (left + right) // 2

                if nums[mid] < target:
                    left = mid + 1

                elif nums[mid] > target:
                    right = mid - 1

                else:
                    # Preserve the current valid occurrence.
                    result = mid

                    if findFirst:
                        right = mid - 1
                    else:
                        left = mid + 1

            return result

        return [binarySearch(True), binarySearch(False)]
```

### Dry Run

```text
nums   = [5, 7, 7, 8, 8, 10]
index  = [0, 1, 2, 3, 4,  5]

target = 8
```

#### First Occurrence

| Left | Right | Mid | nums[mid] | Action | Result |
|---:|---:|---:|---:|---|---:|
| 0 | 5 | 2 | 7 | left = 3 | -1 |
| 3 | 5 | 4 | 8 | right = 3 | 4 |
| 3 | 3 | 3 | 8 | right = 2 | 3 |

```text
First Occurrence = 3
```

#### Last Occurrence

| Left | Right | Mid | nums[mid] | Action | Result |
|---:|---:|---:|---:|---|---:|
| 0 | 5 | 2 | 7 | left = 3 | -1 |
| 3 | 5 | 4 | 8 | left = 5 | 4 |
| 5 | 5 | 5 | 10 | right = 4 | 4 |

```text
Last Occurrence = 4

Final Output = [3,4]
```

### Why Store the Index Before Continuing?

The current index is already a valid answer.

If no earlier or later occurrence exists, the saved index remains the correct boundary.

### Why Can't We Expand Linearly After Finding the Target?

```text
nums = [8,8,8,8,8,8,8,8,8]
```

Binary search can find an occurrence in O(log n).

Expanding towards both ends may require O(n) additional time.

The overall time complexity becomes O(n).

---

### Approach 3 – Python Bisect

```python
from bisect import bisect_left, bisect_right

class Solution:
    def searchRange(self, nums: list[int], target: int) -> list[int]:
        first = bisect_left(nums, target)

        if first == len(nums) or nums[first] != target:
            return [-1, -1]

        last = bisect_right(nums, target) - 1

        return [first, last]
```

### Important Formulas

```text
First Occurrence = Lower Bound

Last Occurrence = Upper Bound - 1

Frequency = Upper Bound - Lower Bound
```

The first two formulas require checking whether the target exists.

### Edge Cases

| Input | Target | Output |
|---|---:|---|
| `[]` | 5 | `[-1,-1]` |
| `[5]` | 5 | `[0,0]` |
| `[5]` | 3 | `[-1,-1]` |
| `[8,8,8,8,8]` | 8 | `[0,4]` |
| `[1,2,3,4,5]` | 3 | `[2,2]` |
| `[2,2,2,3,4]` | 2 | `[0,2]` |
| `[1,2,3,3,3]` | 3 | `[2,4]` |
| `[5,7,7,8,8,10]` | 6 | `[-1,-1]` |

### Complexity

| Approach | Time | Auxiliary Space |
|---|---|---|
| Brute Force | O(n) | O(1) |
| Two Binary Searches | O(log n) | O(1) |
| Bisect | O(log n) | O(1) |

### Key Takeaway

```text
Normal Search → Find and Return

First Occurrence → Find, Store and Go Left

Last Occurrence → Find, Store and Go Right

Frequency → Last - First + 1, if present
```

---

## 6.2 [33. Search in Rotated Sorted Array](https://leetcode.com/problems/search-in-rotated-sorted-array/)

**Difficulty:** Medium

**Pattern:** Modified Binary Search | Rotated Sorted Array

### Problem Statement

Given a rotated sorted array containing distinct elements, return the index of the target.

If the target does not exist, return `-1`.

### Example

```text
Original Array = [0,1,2,4,5,6,7]

Rotated Array  = [4,5,6,7,0,1,2]

Target = 0

Output = 4
```

### How to Identify

- Originally sorted array.
- Rotated at an unknown position.
- Distinct elements.
- Exact target search.
- O(log n) requirement.

---

### Approach 1 – Brute Force

1. Traverse the array.
2. Compare each element with the target.
3. Return its index when found.
4. Return `-1` otherwise.

### Implementation

```python
class Solution:
    def search(self, nums: list[int], target: int) -> int:
        for i in range(len(nums)):
            if nums[i] == target:
                return i

        return -1
```

**Time Complexity:** O(n)

**Space Complexity:** O(1)

---

### Approach 2 – Modified Binary Search

#### Intuition

A rotated sorted array containing distinct elements has at most one position where the ascending order breaks.

Therefore, at least one half of the current search interval is always sorted.

Identify that half and determine whether the target belongs to its range.

### Case 1 – Left Half is Sorted

```text
nums = [4,5,6,7,0,1,2]

left = 0
mid = 3
right = 6

nums[left] = 4
nums[mid] = 7

4 <= 7 → Left half is sorted.
```

Check whether the target belongs to the sorted left half.

```python
nums[left] <= target < nums[mid]
```

If true:

```python
right = mid - 1
```

Otherwise:

```python
left = mid + 1
```

### Case 2 – Right Half is Sorted

```text
nums = [6,7,0,1,2,4,5]

nums[left] = 6
nums[mid] = 1
nums[right] = 5

6 <= 1 → False

Right half is sorted.
```

Check whether the target belongs to the sorted right half.

```python
nums[mid] < target <= nums[right]
```

If true:

```python
left = mid + 1
```

Otherwise:

```python
right = mid - 1
```

### Important Conditions

| Sorted Half | Target Condition | Action |
|---|---|---|
| Left | `nums[left] <= target < nums[mid]` | Search left |
| Left | Otherwise | Search right |
| Right | `nums[mid] < target <= nums[right]` | Search right |
| Right | Otherwise | Search left |

### Optimal Implementation

```python
class Solution:
    def search(self, nums: list[int], target: int) -> int:
        left, right = 0, len(nums) - 1

        while left <= right:
            mid = (left + right) // 2

            if nums[mid] == target:
                return mid

            # Left half is sorted.
            if nums[left] <= nums[mid]:
                if nums[left] <= target < nums[mid]:
                    right = mid - 1
                else:
                    left = mid + 1

            # Right half is sorted.
            else:
                if nums[mid] < target <= nums[right]:
                    left = mid + 1
                else:
                    right = mid - 1

        return -1
```

### Dry Run 1

```text
nums = [4,5,6,7,0,1,2]

target = 0
```

| Left | Right | Mid | nums[mid] | Sorted Half | Action |
|---:|---:|---:|---:|---|---|
| 0 | 6 | 3 | 7 | Left | left = 4 |
| 4 | 6 | 5 | 1 | Left | right = 4 |
| 4 | 4 | 4 | 0 | Target found | Return 4 |

### Detailed Explanation

```text
Iteration 1:

nums[left] = 4
nums[mid] = 7

4 <= 7 → Left half is sorted.

4 <= 0 < 7 → False

Search towards the right.
```

```text
Iteration 2:

nums[left] = 0
nums[mid] = 1

0 <= 1 → Left half is sorted.

0 <= 0 < 1 → True

Search towards the left.
```

```text
Iteration 3:

nums[mid] = 0

Target found.

Output = 4
```

### Dry Run 2

```text
nums = [6,7,0,1,2,4,5]

target = 4
```

| Left | Right | Mid | nums[mid] | Sorted Half | Action |
|---:|---:|---:|---:|---|---|
| 0 | 6 | 3 | 1 | Right | left = 4 |
| 4 | 6 | 5 | 4 | Target found | Return 5 |

### Why Does Normal Binary Search Fail?

```text
nums = [4,5,6,7,0,1,2]

target = 0

nums[mid] = 7
```

Normal binary search would search towards the left because `0 < 7`.

The target actually exists in the right half.

The rotation changes which half can safely be eliminated.

### Why Use `nums[left] <= nums[mid]`?

Consider:

```text
nums = [3,1]

target = 1

left = 0
mid = 0
right = 1
```

```text
nums[left] = 3
nums[mid] = 3
```

The left half contains one element and is sorted.

Using `<=` correctly identifies this situation.

### Why Exclude Mid from the Target Range?

The middle element has already been checked for equality.

It can safely be eliminated.

### Edge Cases

| Input | Target | Output |
|---|---:|---:|
| `[1]` | 1 | 0 |
| `[1]` | 0 | -1 |
| `[3,1]` | 1 | 1 |
| `[1,3]` | 1 | 0 |
| `[1,2,3,4,5]` | 4 | 3 |
| `[4,5,6,7,0,1,2]` | 4 | 0 |
| `[4,5,6,7,0,1,2]` | 2 | 6 |
| `[4,5,6,7,0,1,2]` | 3 | -1 |
| `[2,4,6,-5,-3,-1]` | -3 | 4 |

### Complexity

| Approach | Time | Auxiliary Space |
|---|---|---|
| Brute Force | O(n) | O(1) |
| Modified Binary Search | O(log n) | O(1) |

### Key Takeaway

```text
Step 1 → Check Middle Element

Step 2 → Identify Sorted Half

Step 3 → Check Target Within Sorted Range

Step 4 → Eliminate Unnecessary Half
```

---

## 6.3 [153. Find Minimum in Rotated Sorted Array](https://leetcode.com/problems/find-minimum-in-rotated-sorted-array/)

**Difficulty:** Medium

**Pattern:** Modified Binary Search | Finding Rotation Point

### Problem Statement

Given a rotated sorted array containing unique elements, return its minimum element in O(log n) time.

### Example

```text
Input = [4,5,6,7,0,1,2]

Output = 0
```

### How to Identify

- Rotated sorted array.
- Minimum element.
- Rotation point.
- Unique elements.
- O(log n) time requirement.

---

### Approach 1 – Brute Force

Traverse the array and maintain the smallest element encountered.

Alternatively, use Python's built-in `min()` function.

```python
class Solution:
    def findMin(self, nums: list[int]) -> int:
        return min(nums)
```

**Time Complexity:** O(n)

**Space Complexity:** O(1)

---

### Approach 2 – Modified Binary Search

#### Intuition

The minimum element represents the rotation point.

Compare the middle element with the rightmost element to determine which portion contains the minimum.

### Case 1 – Middle Element is Greater Than Rightmost Element

```text
nums = [4,5,6,7,0,1,2]

nums[mid] = 7
nums[right] = 2

7 > 2
```

The rotation point exists strictly after the middle element.

```python
left = mid + 1
```

### Case 2 – Middle Element is Smaller Than Rightmost Element

```text
nums = [5,6,1,2,3,4]

nums[mid] = 1
nums[right] = 4

1 < 4
```

The portion from the middle to the right boundary is sorted.

The minimum could be the middle element itself or somewhere to its left.

```python
right = mid
```

### Important Conditions

| Condition | Action |
|---|---|
| `nums[mid] > nums[right]` | `left = mid + 1` |
| `nums[mid] < nums[right]` | `right = mid` |
| `left == right` | Return `nums[left]` |

### Optimal Implementation

```python
class Solution:
    def findMin(self, nums: list[int]) -> int:
        left, right = 0, len(nums) - 1

        while left < right:
            mid = (left + right) // 2

            if nums[mid] < nums[right]:
                # Mid itself could be the minimum.
                right = mid
            else:
                # Rotation point lies strictly after mid.
                left = mid + 1

        return nums[left]
```

### Dry Run 1 – Rotated Array

```text
nums = [4,5,6,7,0,1,2]
```

| Left | Right | Mid | nums[mid] | nums[right] | Action |
|---:|---:|---:|---:|---:|---|
| 0 | 6 | 3 | 7 | 2 | left = 4 |
| 4 | 6 | 5 | 1 | 2 | right = 5 |
| 4 | 5 | 4 | 0 | 1 | right = 4 |

```text
left == right == 4

Return nums[4] = 0
```

### Dry Run 2 – Already Sorted Array

```text
nums = [11,13,15,17]
```

| Left | Right | Mid | nums[mid] | nums[right] | Action |
|---:|---:|---:|---:|---:|---|
| 0 | 3 | 1 | 13 | 17 | right = 1 |
| 0 | 1 | 0 | 11 | 13 | right = 0 |

```text
Output = 11
```

### Why Use `right = mid` Instead of `right = mid - 1`?

```text
nums = [5,6,1,2,3,4]

mid = 2

nums[mid] = 1
```

The middle element itself is the minimum.

Using `right = mid - 1` would eliminate the correct answer.

### Why Use `left < right`?

When both pointers point to the same index, only one candidate remains.

That candidate must be the minimum.

### Why Can We Use `else` for the Greater Condition?

All elements are unique.

While `left < right`, the lower midpoint is strictly smaller than the right index.

Therefore, `nums[mid]` and `nums[right]` cannot be equal.

### Additional Interview Variation – Number of Rotations

For an originally ascending array with distinct elements:

```text
Minimum Element Index = Rotation Point

Right Rotations modulo n = Minimum Index

Left Rotations modulo n = (n - Minimum Index) % n
```

### Edge Cases

| Input | Output |
|---|---:|
| `[5]` | 5 |
| `[2,1]` | 1 |
| `[1,2]` | 1 |
| `[1,2,3,4,5]` | 1 |
| `[2,3,4,5,1]` | 1 |
| `[5,1,2,3,4]` | 1 |
| `[4,5,1,2,3]` | 1 |
| `[2,4,6,-5,-3,-1]` | -5 |

### Complexity

| Approach | Time | Auxiliary Space |
|---|---|---|
| Brute Force | O(n) | O(1) |
| Binary Search | O(log n) | O(1) |

### Difference Between LC 33 and LC 153

| Feature | LC 33 | LC 153 |
|---|---|---|
| Objective | Find target | Find minimum |
| Loop | `left <= right` | `left < right` |
| Comparison | Sorted half and target | Middle and right elements |
| Search left | `right = mid - 1` | `right = mid` |
| Search right | `left = mid + 1` | `left = mid + 1` |
| Return | Target index | Minimum value |

### Key Takeaway

```text
Mid > Right → Minimum After Mid

Mid < Right → Minimum At Mid or Before

Mid Can Be Answer → Keep Mid

Mid Cannot Be Answer → Discard Mid

Both Pointers Meet → Answer Found
```

---

## 6.4 [74. Search a 2D Matrix](https://leetcode.com/problems/search-a-2d-matrix/)

**Difficulty:** Medium

**Pattern:** Binary Search | Virtual 1D Array

### Problem Statement

Given an `m × n` matrix satisfying the following properties:

- Each row is sorted in non-decreasing order.
- The first element of each row is greater than the last element of the previous row.

Return whether the target exists in the matrix.

### Example

```text
matrix = [
    [1,  3,  5,  7],
    [10, 11, 16, 20],
    [23, 30, 34, 60]
]

target = 3

Output = True
```

### How to Identify

- Sorted matrix.
- Rows follow a global ascending order.
- The entire matrix can be logically represented as a sorted array.
- O(log(m × n)) requirement.

---

### Approach 1 – Brute Force

1. Traverse every row.
2. Traverse every column.
3. Compare each element with the target.
4. Return True when found.
5. Return False otherwise.

### Implementation

```python
class Solution:
    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:
        rows, cols = len(matrix), len(matrix[0])

        for i in range(rows):
            for j in range(cols):
                if matrix[i][j] == target:
                    return True

        return False
```

**Time Complexity:** O(m × n)

**Space Complexity:** O(1)

---

### Approach 2 – Binary Search on Every Row

Perform binary search independently on each row.

### Implementation

```python
class Solution:
    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:
        for row in matrix:
            left, right = 0, len(row) - 1

            while left <= right:
                mid = (left + right) // 2

                if row[mid] == target:
                    return True

                if row[mid] < target:
                    left = mid + 1
                else:
                    right = mid - 1

        return False
```

**Time Complexity:** O(m × log(n + 1))

**Space Complexity:** O(1)

---

### Approach 3 – Virtual 1D Binary Search

#### Intuition

Because the matrix follows a global ascending order, it can be logically treated as one sorted array.

```text
Matrix:

[ 1,  3,  5,  7]
[10, 11, 16, 20]
[23, 30, 34, 60]
```

```text
Virtual 1D Array:

[1,3,5,7,10,11,16,20,23,30,34,60]
```

We can perform binary search directly using virtual indices.

### Important Formulas

```text
Total Elements = rows × cols

Left Boundary = 0

Right Boundary = rows × cols - 1
```

### 1D to 2D Conversion

```text
Row Index = mid // cols

Column Index = mid % cols
```

### 2D to 1D Conversion

```text
Index = rowIndex × cols + colIndex
```

### Index Mapping

| Virtual Index | Index // 4 | Index % 4 | Matrix Position | Value |
|---:|---:|---:|---|---:|
| 0 | 0 | 0 | matrix[0][0] | 1 |
| 1 | 0 | 1 | matrix[0][1] | 3 |
| 2 | 0 | 2 | matrix[0][2] | 5 |
| 3 | 0 | 3 | matrix[0][3] | 7 |
| 4 | 1 | 0 | matrix[1][0] | 10 |
| 5 | 1 | 1 | matrix[1][1] | 11 |
| 6 | 1 | 2 | matrix[1][2] | 16 |
| 7 | 1 | 3 | matrix[1][3] | 20 |
| 8 | 2 | 0 | matrix[2][0] | 23 |
| 9 | 2 | 1 | matrix[2][1] | 30 |
| 10 | 2 | 2 | matrix[2][2] | 34 |
| 11 | 2 | 3 | matrix[2][3] | 60 |

### Why Do These Formulas Work?

Integer division determines how many complete rows exist before the current position.

Modulo determines the remaining offset within that row.

```text
mid = 6
cols = 4

Row = 6 // 4 = 1

Column = 6 % 4 = 2

matrix[1][2] = 16
```

### Optimal Implementation

```python
class Solution:
    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:
        rows, cols = len(matrix), len(matrix[0])

        # Treat the matrix as a virtual sorted array.
        left, right = 0, rows * cols - 1

        while left <= right:
            mid = (left + right) // 2

            # Convert the virtual index into matrix coordinates.
            num = matrix[mid // cols][mid % cols]

            if num == target:
                return True

            elif num < target:
                left = mid + 1

            else:
                right = mid - 1

        return False
```

### Dry Run 1 – Target Exists

```text
target = 3

rows = 3
cols = 4

left = 0
right = 11
```

| Left | Right | Mid | Row | Column | Value | Action |
|---:|---:|---:|---:|---:|---:|---|
| 0 | 11 | 5 | 1 | 1 | 11 | right = 4 |
| 0 | 4 | 2 | 0 | 2 | 5 | right = 1 |
| 0 | 1 | 0 | 0 | 0 | 1 | left = 1 |
| 1 | 1 | 1 | 0 | 1 | 3 | Return True |

### Dry Run 2 – Target Absent

```text
target = 13
```

| Left | Right | Mid | Row | Column | Value | Action |
|---:|---:|---:|---:|---:|---:|---|
| 0 | 11 | 5 | 1 | 1 | 11 | left = 6 |
| 6 | 11 | 8 | 2 | 0 | 23 | right = 7 |
| 6 | 7 | 6 | 1 | 2 | 16 | right = 5 |

```text
left = 6
right = 5

Output = False
```

### Why Avoid Physically Flattening the Matrix?

Creating a separate array requires:

```text
Time = O(m × n)

Additional Space = O(m × n)
```

Virtual indexing accesses each matrix element in O(1) time.

### Why Use the Number of Columns?

Each complete row contains exactly `cols` elements.

The number of columns determines both the row offset and column offset.

### Edge Cases

| Matrix | Target | Output |
|---|---:|---|
| `[[5]]` | 5 | True |
| `[[5]]` | 3 | False |
| `[[1,3,5,7]]` | 5 | True |
| `[[1],[3],[5],[7]]` | 3 | True |
| `[[1,2],[3,4]]` | 1 | True |
| `[[1,2],[3,4]]` | 4 | True |
| `[[1,2],[3,4]]` | 10 | False |
| `[[-10,-5],[-2,3]]` | -5 | True |

### Complexity

| Approach | Time | Auxiliary Space |
|---|---|---|
| Brute Force | O(m × n) | O(1) |
| Binary Search Every Row | O(m log(n + 1)) | O(1) |
| Physical Flattening | O(m × n) | O(m × n) |
| Virtual 1D Binary Search | O(log(m × n)) | O(1) |

### LC 74 vs LC 240

| Feature | LC 74 | LC 240 |
|---|---|---|
| Rows sorted | Yes | Yes |
| Columns sorted | Yes | Yes |
| Global row-major order | Guaranteed | Not guaranteed |
| Virtual 1D Binary Search | Applicable | Generally invalid |
| Standard efficient approach | Binary Search | Staircase Search |
| Time Complexity | O(log(m × n)) | O(m + n) |

### Key Takeaway

```text
Sorted Matrix → Virtual Sorted Array

Division → Row

Modulo → Column

1D to 2D → Divide and Modulo

2D to 1D → Multiply and Add
```

---

# Part 2 – Binary Search on Answer

---

## 6.5 [875. Koko Eating Bananas](https://leetcode.com/problems/koko-eating-bananas/)

**Difficulty:** Medium

**Pattern:** Binary Search on Answer | Minimum Feasible Speed

### Problem Statement

Koko has several piles of bananas and must finish eating them within `h` hours.

She chooses a fixed eating speed `k`.

During each hour, she can eat from only one pile.

If she finishes a pile early, she waits until the next hour.

Return the minimum possible eating speed.

### Example

```text
Input: piles = [3,6,7,11]

h = 8

Output = 4
```

### Example Explanation

Suppose the eating speed is 4 bananas per hour.

| Pile | Calculation | Required Hours |
|---:|---|---:|
| 3 | ceil(3 / 4) | 1 |
| 6 | ceil(6 / 4) | 2 |
| 7 | ceil(7 / 4) | 2 |
| 11 | ceil(11 / 4) | 3 |
| Total | | 8 |

### How to Identify

- Minimum possible speed.
- Complete a task within a limited number of hours.
- Increasing the speed reduces or preserves the required time.
- Feasibility follows a monotonic pattern.

---

### Approach 1 – Brute Force

1. Start with a speed of one banana per hour.
2. Try every possible speed up to the maximum pile size.
3. Calculate the required hours for each speed.
4. Return the first speed satisfying the time constraint.

### Implementation

```python
class Solution:
    def minEatingSpeed(self, piles: list[int], h: int) -> int:
        for speed in range(1, max(piles) + 1):
            hours = 0

            for pile in piles:
                hours += (pile + speed - 1) // speed

            if hours <= h:
                return speed

        return -1
```

**Time Complexity:** O(n × M)

**Space Complexity:** O(1)

Where `M` is the maximum pile size.

### Bottleneck

The maximum pile size can be as large as `10⁹`.

Checking every possible speed individually is inefficient.

---

### Approach 2 – Binary Search on Answer

#### Step 1 – Identify Search Boundaries

| Boundary | Value | Reason |
|---|---|---|
| Left | `1` | Minimum valid eating speed |
| Right | `max(piles)` | Every pile takes one hour |
| Mid | `(left + right) // 2` | Candidate eating speed |

The problem guarantees that the number of available hours is at least the number of piles.

#### Step 2 – Identify Monotonicity

```text
piles = [3,6,7,11]

h = 8

Speed    = [1,2,3,4,5,6,7,8,9,10,11]

Possible = [F,F,F,T,T,T,T,T,T,T,T]
                  ↑
              First True
```

Once a speed works, every larger speed also works.

#### Step 3 – Create the Feasibility Function

Calculate the number of hours required for each pile independently.

```text
Hours Required = ceil(pile / speed)
```

### Three Ways to Calculate Ceiling Division

#### Method 1

```python
import math

hours += math.ceil(pile / speed)
```

#### Method 2

```python
hours += pile // speed

if pile % speed != 0:
    hours += 1
```

#### Method 3

```python
hours += (pile + speed - 1) // speed
```

### Why Use Ceiling Division?

```text
Pile = 11

Speed = 4

Hour 1 → Eat 4 bananas
Hour 2 → Eat 4 bananas
Hour 3 → Eat remaining 3 bananas

Total Hours = 3
```

Even a partially consumed hour counts as one complete hour.

### Why Calculate Hours Separately for Every Pile?

```text
piles = [3,3]

speed = 6
```

Incorrect calculation:

```text
ceil((3 + 3) / 6) = 1
```

Correct calculation:

```text
ceil(3 / 6) + ceil(3 / 6)

= 1 + 1

= 2
```

Koko cannot start another pile during the same hour.

#### Step 4 – Apply Binary Search

| Condition | Action |
|---|---|
| `hours <= h` | Try a smaller speed |
| `hours > h` | Increase the speed |

### Optimal Implementation

```python
class Solution:
    def minEatingSpeed(self, piles: list[int], h: int) -> int:

        def canFinish(speed: int) -> bool:
            hours = 0

            for pile in piles:
                # Ceiling division for each individual pile.
                hours += (pile + speed - 1) // speed

                if hours > h:
                    return False

            return True

        left, right = 1, max(piles)

        while left <= right:
            mid = (left + right) // 2

            if canFinish(mid):
                # Current speed works, try a smaller speed.
                right = mid - 1
            else:
                left = mid + 1

        return left
```

### Dry Run

```text
piles = [3,6,7,11]

h = 8

left = 1
right = 11
```

| Left | Right | Mid | Hours Per Pile | Total | Possible | Action |
|---:|---:|---:|---|---:|---|---|
| 1 | 11 | 6 | [1,1,2,2] | 6 | True | right = 5 |
| 1 | 5 | 3 | [1,2,3,4] | 10 | False | left = 4 |
| 4 | 5 | 4 | [1,2,2,3] | 8 | True | right = 3 |

### Detailed Explanation

#### Iteration 1

```text
Speed = 6

Required Hours:

3  → 1
6  → 1
7  → 2
11 → 2

Total = 6

6 <= 8 → Possible

Try a smaller speed.
```

#### Iteration 2

```text
Speed = 3

Required Hours:

3  → 1
6  → 2
7  → 3
11 → 4

Total = 10

10 > 8 → Impossible

Increase the speed.
```

#### Iteration 3

```text
Speed = 4

Required Hours:

3  → 1
6  → 2
7  → 2
11 → 3

Total = 8

8 <= 8 → Possible

left = 4
right = 3

Output = 4
```

### Why Can't We Return Immediately When Hours Equal h?

```text
Speed = 5 → 8 hours

Speed = 4 → 8 hours
```

Both speeds satisfy the condition.

The objective is to find the minimum feasible speed, so we continue searching towards smaller values.

### Optional Lower Bound Optimization

The total number of bananas divided by the available hours provides a tighter lower bound.

```python
left = (sum(piles) + h - 1) // h
```

This is a necessary minimum speed, although it may still be infeasible because piles must be processed independently.

### Edge Cases

| Piles | h | Output |
|---|---:|---:|
| `[10]` | 5 | 2 |
| `[10]` | 1 | 10 |
| `[30,11,23,4,20]` | 5 | 30 |
| `[30,11,23,4,20]` | 6 | 23 |
| `[1,1,1,1]` | 4 | 1 |
| `[5,5,5]` | 6 | 3 |
| `[3,6,7,11]` | 27 | 1 |
| `[1000000000]` | 2 | 500000000 |

### Complexity

| Approach | Time | Auxiliary Space |
|---|---|---|
| Brute Force | O(n × M) | O(1) |
| Binary Search on Answer | O(n × log(M + 1)) | O(1) |

### Key Takeaway

```text
Minimum Speed → First True

Minimum Boundary → 1

Maximum Boundary → Maximum Pile

Individual Hours → Ceiling Division

Possible → Try Smaller Speed

Impossible → Try Larger Speed
```

---

## 6.6 [1011. Capacity To Ship Packages Within D Days](https://leetcode.com/problems/capacity-to-ship-packages-within-d-days/)

**Difficulty:** Medium

**Pattern:** Binary Search on Answer | Greedy Feasibility

### Problem Statement

Given an array of package weights and a maximum number of shipping days, determine the minimum ship capacity required to ship all packages.

### Important Rules

- Preserve the original order of packages.
- Packages cannot be divided.
- Multiple packages can be shipped on the same day.
- The total weight shipped per day cannot exceed the capacity.
- The ship's capacity remains constant.

### Example

```text
weights = [3,2,2,4,1,4]

days = 3

Output = 6
```

### Explanation

| Day | Packages | Total Weight |
|---|---|---:|
| 1 | [3,2] | 5 |
| 2 | [2,4] | 6 |
| 3 | [1,4] | 5 |

### How to Identify

- Minimum possible capacity.
- Complete work within a given number of days.
- Preserve the original order.
- Divide an array into consecutive groups.
- Minimize the maximum group sum.

---

### Approach 1 – Brute Force

1. Start with the maximum individual package weight.
2. Try every capacity up to the sum of all package weights.
3. Calculate the required days for each capacity.
4. Return the first feasible capacity.

### Implementation

```python
class Solution:
    def shipWithinDays(self, weights: list[int], days: int) -> int:

        for capacity in range(max(weights), sum(weights) + 1):
            currentLoad = 0
            requiredDays = 1

            for weight in weights:
                if currentLoad + weight > capacity:
                    requiredDays += 1
                    currentLoad = weight
                else:
                    currentLoad += weight

            if requiredDays <= days:
                return capacity

        return -1
```

**Time Complexity:** O(n × R)

**Space Complexity:** O(1)

```text
R = sum(weights) - max(weights) + 1
```

---

### Approach 2 – Binary Search on Answer

#### Step 1 – Identify Search Boundaries

| Boundary | Value | Reason |
|---|---|---|
| Left | `max(weights)` | Must carry the heaviest package |
| Right | `sum(weights)` | Can ship everything in one day |

### Why Use Maximum Weight as the Lower Boundary?

```text
weights = [3,2,2,4,1,4]

Maximum Weight = 4
```

A ship with capacity 3 cannot carry a package weighing 4.

Every capacity below 4 is automatically infeasible.

### Why Use the Sum as the Upper Boundary?

```text
Total Weight = 3 + 2 + 2 + 4 + 1 + 4

Total Weight = 16
```

A capacity of 16 allows all packages to be shipped in one day.

#### Step 2 – Identify Monotonicity

```text
Capacity = [4,5,6,7,8,9,10,...,16]

Possible = [F,F,T,T,T,T, T,..., T]
                ↑
            First True
```

Increasing capacity cannot increase the minimum number of shipping days required.

#### Step 3 – Create a Greedy Feasibility Function

Initialize:

```text
currentLoad = 0

requiredDays = 1
```

### Case 1 – Package Fits

```text
currentLoad + weight <= capacity
```

Add the package to the current day's load.

### Case 2 – Package Exceeds Capacity

```text
currentLoad + weight > capacity
```

Start a new shipping day and place the current package into the new shipment.

```text
requiredDays += 1

currentLoad = weight
```

### Early Termination

If the required days exceed the allowed days, immediately return False.

### Optimal Implementation

```python
class Solution:
    def shipWithinDays(self, weights: list[int], days: int) -> int:

        def canShip(capacity: int) -> bool:
            currentLoad = 0
            requiredDays = 1

            for weight in weights:
                if currentLoad + weight <= capacity:
                    currentLoad += weight
                else:
                    # Start a new day with the current package.
                    currentLoad = weight
                    requiredDays += 1

                    if requiredDays > days:
                        return False

            return True

        left, right = max(weights), sum(weights)

        while left <= right:
            mid = (left + right) // 2

            if canShip(mid):
                right = mid - 1
            else:
                left = mid + 1

        return left
```

### Feasibility Function Dry Run

```text
weights = [3,2,2,4,1,4]

days = 3
capacity = 6

currentLoad = 0
requiredDays = 1
```

| Package | Load + Package | Action | Current Load | Required Days |
|---:|---|---|---:|---:|
| 3 | 0 + 3 = 3 | Load | 3 | 1 |
| 2 | 3 + 2 = 5 | Load | 5 | 1 |
| 2 | 5 + 2 = 7 | New day | 2 | 2 |
| 4 | 2 + 4 = 6 | Load | 6 | 2 |
| 1 | 6 + 1 = 7 | New day | 1 | 3 |
| 4 | 1 + 4 = 5 | Load | 5 | 3 |

```text
Required Days = 3

Allowed Days = 3

Result = True
```

### Binary Search Dry Run

```text
left = 4

right = 16
```

| Left | Right | Mid | Required Days | Possible | Action |
|---:|---:|---:|---:|---|---|
| 4 | 16 | 10 | 2 | True | right = 9 |
| 4 | 9 | 6 | 3 | True | right = 5 |
| 4 | 5 | 4 | 5 | False | left = 5 |
| 5 | 5 | 5 | 4 | False | left = 6 |

The table shows complete shipping schedules. The optimized helper stops as soon as the allowed number of days is exceeded.

```text
left = 6
right = 5

Output = 6
```

### Detailed Capacity Comparison

#### Capacity 10

```text
Day 1 → [3,2,2] → 7
Day 2 → [4,1,4] → 9

Required Days = 2

Possible
```

#### Capacity 6

```text
Day 1 → [3,2] → 5
Day 2 → [2,4] → 6
Day 3 → [1,4] → 5

Required Days = 3

Possible
```

#### Capacity 4

```text
Day 1 → [3]
Day 2 → [2,2]
Day 3 → [4]
Day 4 → [1]
Day 5 → [4]

Required Days = 5

Impossible
```

#### Capacity 5

```text
Day 1 → [3,2]
Day 2 → [2]
Day 3 → [4,1]
Day 4 → [4]

Required Days = 4

Impossible
```

### Why Initialize Required Days with 1?

The first shipping day begins when we start loading packages.

Every tested capacity is large enough to carry any individual package.

### Why Reset Current Load to the Current Weight?

The current package could not fit into the previous shipment.

It becomes the first package of the next day.

Resetting the load to zero would skip that package.

### Why Use `>` When Starting a New Day?

A shipment exactly equal to the capacity is allowed.

### Why Is the Greedy Approach Correct?

Loading the maximum possible number of consecutive packages each day ensures that every day ships the longest available prefix.

Ending a shipment earlier cannot improve the number of packages shipped by that point.

Repeating this strategy minimizes the required number of days for a fixed capacity.

### Why Can't We Use Ceiling Division Like Koko?

```text
weights = [3,3,3]

capacity = 5
```

Incorrect calculation:

```text
ceil(9 / 5) = 2 days
```

Actual shipments:

```text
Day 1 → [3]

Day 2 → [3]

Day 3 → [3]
```

Each package must remain intact.

### Why Can't We Sort the Packages?

Sorting changes the original shipping order and can produce an invalid answer.

### Edge Cases

| Weights | Days | Output |
|---|---:|---:|
| `[10]` | 1 | 10 |
| `[1,2,3,4,5]` | 1 | 15 |
| `[1,2,3,4,5]` | 5 | 5 |
| `[5,5,5,5]` | 2 | 10 |
| `[1,1,1,1,1]` | 2 | 3 |
| `[1,2,20,3,4]` | 3 | 20 |
| `[3,3,3,3]` | 2 | 6 |
| `[1,2,3,1,1]` | 4 | 3 |

### Complexity

Let:

```text
R = sum(weights) - max(weights) + 1
```

| Approach | Time | Auxiliary Space |
|---|---|---|
| Brute Force | O(n × R) | O(1) |
| Binary Search on Answer | O(n × log(R + 1)) | O(1) |

### Related Problems

| Problem | Lower Boundary | Upper Boundary | Feasibility |
|---|---|---|---|
| Ship Packages | max(weights) | sum(weights) | Required days |
| Split Array Largest Sum | max(nums) | sum(nums) | Required partitions |
| Allocate Books | max(pages) | sum(pages) | Required students |
| Painter's Partition | max(boards) | sum(boards) | Required painters |

These problems share the same binary search and greedy partitioning technique for nonnegative workloads.

### Key Takeaway

```text
Minimum Capacity → First True

Largest Package → Lower Boundary

Total Weight → Upper Boundary

Exceeds Capacity → Start New Day

New Day Load → Current Package Weight

Possible → Try Smaller Capacity
```

---

## 6.7 [1482. Minimum Number of Days to Make m Bouquets](https://leetcode.com/problems/minimum-number-of-days-to-make-m-bouquets/)

**Difficulty:** Medium

**Pattern:** Binary Search on Answer | Consecutive Counting

### Problem Statement

Given an array `bloomDay`, two integers `m` and `k`, determine the minimum number of days required to create `m` bouquets.

Each bouquet requires `k` adjacent bloomed flowers.

Each flower can be used only once.

Return `-1` if creating the required bouquets is impossible.

### Important Variables

| Variable | Meaning |
|---|---|
| `bloomDay[i]` | Day on which flower i blooms |
| `m` | Number of required bouquets |
| `k` | Number of adjacent flowers per bouquet |
| `day` | Candidate day |
| `consecutive` | Current number of adjacent available flowers |
| `bouquets` | Number of completed bouquets |

### Example 1

```text
bloomDay = [1,10,3,10,2]

m = 3
k = 1

Output = 3
```

| Day | Flower Status | Bouquets | Possible |
|---|---|---:|---|
| 1 | ✅ ❌ ❌ ❌ ❌ | 1 | False |
| 2 | ✅ ❌ ❌ ❌ ✅ | 2 | False |
| 3 | ✅ ❌ ✅ ❌ ✅ | 3 | True |
| 10 | ✅ ✅ ✅ ✅ ✅ | 5 | True |

Each bouquet requires one flower, so every available flower can independently form a bouquet.

### Example 2 – Understanding Adjacency

```text
bloomDay = [7,7,7,7,12,7,7]

m = 2
k = 3
```

#### Day 7

```text
Available = [T,T,T,T,F,T,T]
```

| Consecutive Group | Length | Bouquets |
|---|---:|---:|
| First group | 4 | 1 |
| Second group | 2 | 0 |

```text
Total Bloomed Flowers = 6

Total Bouquets = 1
```

Six flowers have bloomed, but their positions prevent the creation of two bouquets.

#### Day 12

```text
Available = [T,T,T,T,T,T,T]

First Bouquet  = Indices [0,1,2]

Second Bouquet = Indices [3,4,5]

Unused Flower = Index 6
```

```text
Output = 12
```

### How to Identify

- Minimum number of days.
- Adjacent elements.
- Consecutive counting.
- Non-overlapping groups.
- Increasing the candidate day preserves feasibility.

---

### Approach 1 – Brute Force

1. Check whether enough flowers exist.
2. Start from the earliest bloom day.
3. Try every day up to the maximum bloom day.
4. Count the number of bouquets possible on each day.
5. Return the first feasible day.

### Implementation

```python
class Solution:
    def minDays(self, bloomDay: list[int], m: int, k: int) -> int:

        if m * k > len(bloomDay):
            return -1

        for day in range(min(bloomDay), max(bloomDay) + 1):
            consecutive = bouquets = 0

            for bloom in bloomDay:
                if bloom <= day:
                    consecutive += 1

                    if consecutive == k:
                        bouquets += 1
                        consecutive = 0
                else:
                    consecutive = 0

            if bouquets >= m:
                return day

        return -1
```

**Time Complexity:** O(n × R)

**Space Complexity:** O(1)

```text
R = max(bloomDay) - min(bloomDay) + 1
```

### Bottleneck

Bloom days may be as large as `10⁹`.

Checking every possible day individually is expensive.

---

### Approach 2 – Binary Search on Answer

#### Step 1 – Check the Impossible Condition

```text
Required Flowers = m × k

Available Flowers = len(bloomDay)
```

If:

```python
m * k > len(bloomDay)
```

Return `-1`.

### Example

```text
bloomDay = [1,10,3,10,2]

m = 3
k = 2

Required Flowers = 3 × 2 = 6

Available Flowers = 5

Output = -1
```

Even after every flower blooms, six flowers cannot be obtained from five available flowers.

#### Step 2 – Identify Search Boundaries

| Boundary | Value | Reason |
|---|---|---|
| Left | `min(bloomDay)` | Earliest available flower |
| Right | `max(bloomDay)` | Every flower has bloomed |

#### Step 3 – Identify Monotonicity

```text
bloomDay = [1,10,3,10,2]

m = 3
k = 1

Day      = [1,2,3,4,5,6,7,8,9,10]

Possible = [F,F,T,T,T,T,T,T,T,T]
                ↑
            First True
```

Once a flower blooms, it remains available.

Therefore, if the required bouquets can be created on a particular day, every later day is also feasible.

#### Step 4 – Create the Feasibility Function

Initialize:

```text
consecutive = 0

bouquets = 0
```

### Case 1 – Flower Has Bloomed

```python
if bloom <= day:
    consecutive += 1
```

### Case 2 – Enough Consecutive Flowers

```python
if consecutive == k:
    bouquets += 1
    consecutive = 0
```

### Case 3 – Flower Has Not Bloomed

```python
else:
    consecutive = 0
```

### Early Termination

```python
if bouquets == m:
    return True
```

### Optimal Implementation

```python
class Solution:
    def minDays(self, bloomDay: list[int], m: int, k: int) -> int:

        if m * k > len(bloomDay):
            return -1

        def canMake(day: int) -> bool:
            consecutive = bouquets = 0

            for bloom in bloomDay:
                if bloom <= day:
                    consecutive += 1

                    if consecutive == k:
                        bouquets += 1
                        consecutive = 0  # Prevent flower reuse.

                        if bouquets == m:
                            return True
                else:
                    # An unbloomed flower breaks adjacency.
                    consecutive = 0

            return False

        left, right = min(bloomDay), max(bloomDay)

        while left <= right:
            mid = (left + right) // 2

            if canMake(mid):
                right = mid - 1
            else:
                left = mid + 1

        return left
```

### Feasibility Function Dry Run

```text
bloomDay = [7,7,7,7,12,7,7]

m = 2
k = 3

Current Day = 7
```

| Index | Bloom Day | Available | Consecutive | Bouquets |
|---:|---:|---|---|---:|
| 0 | 7 | True | 1 | 0 |
| 1 | 7 | True | 2 | 0 |
| 2 | 7 | True | 3 → 0 | 1 |
| 3 | 7 | True | 1 | 1 |
| 4 | 12 | False | 0 | 1 |
| 5 | 7 | True | 1 | 1 |
| 6 | 7 | True | 2 | 1 |

```text
Required Bouquets = 2

Created Bouquets = 1

Result = False
```

### Binary Search Dry Run 1

```text
bloomDay = [1,10,3,10,2]

m = 3
k = 1

left = 1
right = 10
```

| Left | Right | Mid | Bouquets | Possible | Action |
|---:|---:|---:|---:|---|---|
| 1 | 10 | 5 | 3 | True | right = 4 |
| 1 | 4 | 2 | 2 | False | left = 3 |
| 3 | 4 | 3 | 3 | True | right = 2 |

```text
left = 3
right = 2

Output = 3
```

### Binary Search Dry Run 2

```text
bloomDay = [7,7,7,7,12,7,7]

m = 2
k = 3

left = 7
right = 12
```

| Left | Right | Mid | Bouquets | Possible | Action |
|---:|---:|---:|---:|---|---|
| 7 | 12 | 9 | 1 | False | left = 10 |
| 10 | 12 | 11 | 1 | False | left = 12 |
| 12 | 12 | 12 | 2 | True | right = 11 |

```text
left = 12
right = 11

Output = 12
```

### Why Use `bloom <= day`?

A flower that bloomed earlier is still available on subsequent days.

### Why Reset the Consecutive Count After Creating a Bouquet?

Every flower can be used only once.

Resetting prevents previously consumed flowers from contributing to another bouquet.

### Why Reset the Count When Encountering an Unbloomed Flower?

An unbloomed flower breaks adjacency between flowers on its left and right.

### Why Is the Greedy Approach Correct?

For a consecutive group containing `L` available flowers, the maximum number of non-overlapping bouquets is:

```text
Bouquets = L // k
```

Creating a bouquet immediately after finding `k` adjacent flowers achieves this maximum.

### Alternative Feasibility Function – Group Division

Instead of resetting the count after every bouquet, calculate the number of bouquets contributed by each complete consecutive group.

```python
def canMake(day):
    consecutive = bouquets = 0

    for bloom in bloomDay:
        if bloom <= day:
            consecutive += 1
        else:
            bouquets += consecutive // k
            consecutive = 0

    bouquets += consecutive // k

    return bouquets >= m
```

Remember to process the final consecutive group after traversal.

### Why Can't We Sort the Bloom Days?

Sorting changes the original adjacency between flowers.

The problem requires consecutive flowers in their original positions.

### Edge Cases

| Bloom Days | m | k | Output |
|---|---:|---:|---:|
| `[1,10,3,10,2]` | 3 | 2 | -1 |
| `[5]` | 1 | 1 | 5 |
| `[4,4,4,4]` | 2 | 2 | 4 |
| `[1,10,3,10,2]` | 3 | 1 | 3 |
| `[1,2,3,4]` | 2 | 2 | 4 |
| `[1,10,1,10,1]` | 1 | 2 | 10 |
| `[2,2,2,2,2,2]` | 2 | 3 | 2 |
| `[5,1,2,3,8]` | 1 | 3 | 3 |
| `[1,1000000000]` | 1 | 2 | 1000000000 |

### Complexity

Let:

```text
R = max(bloomDay) - min(bloomDay) + 1
```

| Approach | Time | Auxiliary Space |
|---|---|---|
| Brute Force | O(n × R) | O(1) |
| Binary Search on Answer | O(n × log(R + 1)) | O(1) |

### Key Takeaway

```text
Minimum Days → First True

Flower Bloomed → Increment Consecutive Count

Flower Unbloomed → Reset Consecutive Count

Count Reaches k → Create Bouquet and Reset

Bouquets Reach m → Return True

Possible → Search Earlier Days
```

---

# 7. Important Python Tricks

## 7.1 Calculate Midpoint

```python
mid = (left + right) // 2
```

```python
mid = left + (right - left) // 2
```

Both are safe in Python.

---

## 7.2 Integer Ceiling Division Without Imports

```python
result = (a + b - 1) // b
```

For positive integers:

```python
print((11 + 4 - 1) // 4)
```

```text
Output = 3
```

Another Python alternative:

```python
result = -(-a // b)
```

---

## 7.3 Lower Bound Using Bisect

```python
from bisect import bisect_left

idx = bisect_left(nums, target)
```

---

## 7.4 Upper Bound Using Bisect

```python
from bisect import bisect_right

idx = bisect_right(nums, target)
```

---

## 7.5 Frequency of a Target

```python
from bisect import bisect_left, bisect_right

frequency = bisect_right(nums, target) - bisect_left(nums, target)
```

This also returns zero when the target is absent.

---

## 7.6 Check Whether an Element Exists

```python
from bisect import bisect_left

idx = bisect_left(nums, target)

if idx < len(nums) and nums[idx] == target:
    print("Target found")
```

---

## 7.7 Matrix Index Conversion Using `divmod()`

```python
row, col = divmod(mid, cols)

value = matrix[row][col]
```

Equivalent to:

```python
row = mid // cols
col = mid % cols
```

---

## 7.8 Early Termination in Feasibility Functions

### Koko Eating Bananas

```python
if hours > h:
    return False
```

### Ship Packages

```python
if requiredDays > days:
    return False
```

### Make Bouquets

```python
if bouquets == m:
    return True
```

Early termination avoids unnecessary processing when the feasibility result is already determined.

---

## 7.9 Avoid Array Slicing

### Avoid

```python
nums = nums[mid + 1:]
```

### Preferred

```python
left = mid + 1
```

Python list slicing creates a new list and copies elements.

Repeated slicing can increase standard binary search from O(log n) time to O(n) total copying time.

---

## 7.10 Reusable Binary Search Helper

```python
def searchRange(nums, target):

    def search(findFirst):
        left, right = 0, len(nums) - 1
        result = -1

        while left <= right:
            mid = (left + right) // 2

            if nums[mid] == target:
                result = mid

                if findFirst:
                    right = mid - 1
                else:
                    left = mid + 1

            elif nums[mid] < target:
                left = mid + 1

            else:
                right = mid - 1

        return result

    return [search(True), search(False)]
```

---

# 8. Common Mistakes

## Mistake 1 – Using Normal Division for Midpoint

### Incorrect

```python
mid = (left + right) / 2
```

### Correct

```python
mid = (left + right) // 2
```

Array indices must be integers.

---

## Mistake 2 – Incorrect Right Boundary

### Incorrect for Inclusive Search

```python
right = len(nums)
```

### Correct

```python
right = len(nums) - 1
```

An inclusive search interval must contain valid indices.

---

## Mistake 3 – Mixing Binary Search Templates

### Incorrect

```python
while left <= right:
    mid = (left + right) // 2

    if isPossible(mid):
        right = mid
    else:
        left = mid + 1
```

When `left == right` and the candidate is feasible, the interval remains unchanged.

### Correct – Inclusive Template

```python
while left <= right:
    mid = (left + right) // 2

    if isPossible(mid):
        right = mid - 1
    else:
        left = mid + 1
```

### Correct – Convergence Template

```python
while left < right:
    mid = (left + right) // 2

    if isPossible(mid):
        right = mid
    else:
        left = mid + 1
```

---

## Mistake 4 – Creating an Infinite Loop

### Incorrect

```python
while left < right:
    mid = (left + right) // 2

    if isPossible(mid):
        left = mid
    else:
        right = mid - 1
```

If `left = 4` and `right = 5`, the lower midpoint is 4.

Updating `left = mid` makes no progress.

### Correct

```python
while left < right:
    mid = (left + right + 1) // 2

    if isPossible(mid):
        left = mid
    else:
        right = mid - 1
```

---

## Mistake 5 – Returning Immediately After Finding the Target

For first and last occurrence problems, the matching index may have additional occurrences on either side.

### Incorrect

```python
if nums[mid] == target:
    return mid
```

### Correct for First Occurrence

```python
if nums[mid] == target:
    result = mid
    right = mid - 1
```

### Correct for Last Occurrence

```python
if nums[mid] == target:
    result = mid
    left = mid + 1
```

---

## Mistake 6 – Expanding Linearly After Binary Search

```python
while index > 0 and nums[index - 1] == target:
    index -= 1
```

This can require O(n) time when all elements are equal.

Use another boundary binary search.

---

## Mistake 7 – Applying Normal Binary Search to a Rotated Array

Always identify the sorted portion before deciding which half to eliminate.

```python
if nums[left] <= nums[mid]:
    # Left half is sorted.
    pass
else:
    # Right half is sorted.
    pass
```

---

## Mistake 8 – Using `<` Instead of `<=` in Rotated Search

```python
if nums[left] <= nums[mid]:
```

Equality is required when `left` and `mid` refer to the same index.

---

## Mistake 9 – Discarding Mid When It Can Be the Minimum

### Incorrect for LC 153

```python
if nums[mid] < nums[right]:
    right = mid - 1
```

### Correct

```python
if nums[mid] < nums[right]:
    right = mid
```

The middle element itself may be the minimum.

---

## Mistake 10 – Using Rows for Matrix Conversion

### Incorrect

```python
value = matrix[mid // rows][mid % rows]
```

### Correct

```python
value = matrix[mid // cols][mid % cols]
```

Each complete row contains `cols` elements.

---

## Mistake 11 – Assuming Every Binary Search Requires Sorted Input

Binary Search on Answer requires monotonic feasibility across candidate answers.

The original input array may be unsorted.

---

## Mistake 12 – Incorrect Search Boundaries

| Problem | Incorrect Boundary | Correct Boundary |
|---|---|---|
| Koko Eating Bananas | `left = 0` | `left = 1` |
| Ship Packages | `left = 1` | `left = max(weights)` |
| Ship Packages | `right = max(weights)` | `right = sum(weights)` |
| Make Bouquets | Starting after the earliest feasible day | `left = min(bloomDay)` |

---

## Mistake 13 – Using Floor Division Instead of Ceiling Division

### Incorrect

```python
hours += pile // speed
```

### Correct

```python
hours += (pile + speed - 1) // speed
```

---

## Mistake 14 – Calculating Ceiling Division on Total Bananas

### Incorrect

```python
hours = (sum(piles) + speed - 1) // speed
```

### Correct

```python
hours = 0

for pile in piles:
    hours += (pile + speed - 1) // speed
```

Each pile requires independent processing.

---

## Mistake 15 – Returning Immediately When a Candidate Works

### Incorrect for Minimum Feasible Answer

```python
if isPossible(mid):
    return mid
```

### Correct

```python
if isPossible(mid):
    right = mid - 1
```

A smaller feasible answer may exist.

---

## Mistake 16 – Resetting Shipping Load to Zero

### Incorrect

```python
if currentLoad + weight > capacity:
    requiredDays += 1
    currentLoad = 0
```

### Correct

```python
if currentLoad + weight > capacity:
    requiredDays += 1
    currentLoad = weight
```

The current package must be shipped on the new day.

---

## Mistake 17 – Counting All Bloomed Flowers

```text
Available = [T,F,T,F,T]

k = 2
```

Three available flowers do not guarantee a single adjacent pair.

Maintain a consecutive counter.

---

## Mistake 18 – Forgetting to Reset the Flower Count

Reset the consecutive flower count when:

- A bouquet is created.
- An unavailable flower breaks adjacency.

---

## Mistake 19 – Sorting the Original Input Unnecessarily

Sorting may destroy important information.

| Problem | Why Sorting Should Be Avoided |
|---|---|
| Ship Packages | Changes shipping order |
| Make Bouquets | Changes flower adjacency |
| Rotated Sorted Array | Changes original indices |
| Koko Eating Bananas | Adds unnecessary processing |

---

## Mistake 20 – Ignoring the Cost of the Feasibility Function

Binary Search on Answer usually performs an O(n) feasibility check for each candidate.

```text
Binary Search Iterations = O(log R)

Feasibility Check = O(n)

Total Complexity = O(n log R)
```

---

# 9. Important Edge Cases

| Edge Case | What to Verify |
|---|---|
| Empty array | Safe initialization when allowed |
| Single element | Correct result when pointers initially coincide |
| Two elements | Correct midpoint and boundary updates |
| Target at first position | Include left boundary |
| Target at last position | Include right boundary |
| Target absent | Correct default result |
| All elements equal | Correct boundary search |
| Duplicate elements | Strict and non-strict comparisons |
| Negative values | Correct comparison logic |
| Already sorted array | Rotated search still works |
| Minimum at first index | Preserve potential minimum |
| Minimum at last index | Correct rightward elimination |
| Minimum at middle index | Avoid discarding mid |
| Single-row matrix | Correct index conversion |
| Single-column matrix | Correct index conversion |
| Large search space | Avoid linear enumeration |
| Minimum feasible candidate | Search boundaries include answer |
| Maximum feasible candidate | Search boundaries include answer |
| No feasible candidate | Early rejection or sentinel result |
| Exact time or capacity | Correct equality condition |
| Broken adjacency | Reset consecutive count |
| All candidates feasible | Return appropriate boundary |
| Only one candidate | Correct termination |

---

# 10. Time and Space Complexity Cheat Sheet

## Binary Search Variations

| Algorithm | Time Complexity | Auxiliary Space |
|---|---|---|
| Linear Search | O(n) | O(1) |
| Iterative Binary Search | O(log n) | O(1) |
| Recursive Binary Search | O(log n) | O(log n) |
| First Occurrence | O(log n) | O(1) |
| Last Occurrence | O(log n) | O(1) |
| Lower Bound | O(log n) | O(1) |
| Upper Bound | O(log n) | O(1) |
| Rotated Array Search | O(log n) | O(1) |
| Find Minimum in Rotated Array | O(log n) | O(1) |
| Virtual Matrix Search | O(log(m × n)) | O(1) |
| Binary Search on Answer | O(C × log(R + 1)) | Depends on feasibility check |

Where:

```text
R = Number of candidate answers

C = Cost of one feasibility check
```

## Problems Comparison

| Problem | Brute Force Time | Optimal Time | Optimal Auxiliary Space |
|---|---|---|---|
| 34. First and Last Position | O(n) | O(log n) | O(1) |
| 33. Search Rotated Array | O(n) | O(log n) | O(1) |
| 153. Find Minimum | O(n) | O(log n) | O(1) |
| 74. Search a 2D Matrix | O(m × n) | O(log(m × n)) | O(1) |
| 875. Koko Eating Bananas | O(n × M) | O(n × log(M + 1)) | O(1) |
| 1011. Ship Packages | O(n × R) | O(n × log(R + 1)) | O(1) |
| 1482. Make Bouquets | O(n × R) | O(n × log(R + 1)) | O(1) |

### Definitions

```text
n = Number of input elements

m = Number of matrix rows

M = Maximum pile size

R = Upper Boundary - Lower Boundary + 1
```

## Important Complexity Rules

### Two Consecutive Binary Searches

```text
O(log n) + O(log n)

= O(2 log n)

= O(log n)
```

### Binary Search with Linear Feasibility Check

```text
O(log R) × O(n)

= O(n log R)
```

### Binary Search with Initial Linear Processing

```text
O(n) + O(n log(R + 1))

= O(n log(R + 1))
```

### Matrix Binary Search

```text
Total Elements = m × n

Time Complexity = O(log(m × n))

                = O(log m + log n)
```

---

# 11. Important Formulas and Templates

## 11.1 Midpoint Formula

```text
Lower Midpoint = left + (right - left) // 2

Upper Midpoint = left + (right - left + 1) // 2
```

---

## 11.2 Standard Binary Search Template

```python
left, right = 0, len(nums) - 1

while left <= right:
    mid = (left + right) // 2

    if nums[mid] == target:
        return mid

    elif nums[mid] < target:
        left = mid + 1

    else:
        right = mid - 1

return -1
```

---

## 11.3 First and Last Occurrence Template

```python
def findBoundary(findFirst):
    left, right = 0, len(nums) - 1
    result = -1

    while left <= right:
        mid = (left + right) // 2

        if nums[mid] < target:
            left = mid + 1

        elif nums[mid] > target:
            right = mid - 1

        else:
            result = mid

            if findFirst:
                right = mid - 1
            else:
                left = mid + 1

    return result
```

---

## 11.4 Lower Bound and Upper Bound Formulas

```text
Lower Bound = First index where nums[i] >= target

Upper Bound = First index where nums[i] > target

Frequency = Upper Bound - Lower Bound

Floor Index = Upper Bound - 1

Ceiling Index = Lower Bound
```

Validate index boundaries before accessing floor and ceiling values.

---

## 11.5 Rotated Sorted Array Template

```python
left, right = 0, len(nums) - 1

while left <= right:
    mid = (left + right) // 2

    if nums[mid] == target:
        return mid

    if nums[left] <= nums[mid]:
        if nums[left] <= target < nums[mid]:
            right = mid - 1
        else:
            left = mid + 1

    else:
        if nums[mid] < target <= nums[right]:
            left = mid + 1
        else:
            right = mid - 1

return -1
```

---

## 11.6 Minimum in Rotated Sorted Array

```python
left, right = 0, len(nums) - 1

while left < right:
    mid = (left + right) // 2

    if nums[mid] > nums[right]:
        left = mid + 1
    else:
        right = mid

return nums[left]
```

---

## 11.7 Matrix Conversion Formulas

```text
Total Elements = rows × cols

Right Boundary = rows × cols - 1

Row Index = mid // cols

Column Index = mid % cols

Virtual Index = row × cols + column
```

```python
value = matrix[mid // cols][mid % cols]
```

---

## 11.8 Minimum Feasible Answer Template ⭐

```python
left, right = minimumPossible, maximumPossible

while left <= right:
    mid = (left + right) // 2

    if isPossible(mid):
        right = mid - 1
    else:
        left = mid + 1

return left
```

Use when a feasible solution is guaranteed.

```text
[F, F, F, T, T, T]
          ↑
      First True
```

---

## 11.9 Maximum Feasible Answer Template ⭐

```python
left, right = minimumPossible, maximumPossible

while left <= right:
    mid = (left + right) // 2

    if isPossible(mid):
        left = mid + 1
    else:
        right = mid - 1

return right
```

Use when a feasible solution is guaranteed.

```text
[T, T, T, F, F, F]
       ↑
   Last True
```

---

## 11.10 Template When No Feasible Answer May Exist

### Minimum Feasible Answer

```python
left, right = minimumPossible, maximumPossible
ans = -1

while left <= right:
    mid = (left + right) // 2

    if isPossible(mid):
        ans = mid
        right = mid - 1
    else:
        left = mid + 1

return ans
```

### Maximum Feasible Answer

```python
left, right = minimumPossible, maximumPossible
ans = -1

while left <= right:
    mid = (left + right) // 2

    if isPossible(mid):
        ans = mid
        left = mid + 1
    else:
        right = mid - 1

return ans
```

Use a sentinel that matches the problem's requirements.

---

## 11.11 Ceiling Division Template

```python
def canFinish(speed):
    hours = 0

    for pile in piles:
        hours += (pile + speed - 1) // speed

        if hours > h:
            return False

    return True
```

### Applications

- Koko Eating Bananas.
- Smallest Divisor Given a Threshold.
- Problems involving independently rounded-up processing time.

---

## 11.12 Greedy Partition Template

```python
def isPossible(capacity):
    groups = 1
    currentSum = 0

    for value in nums:
        if currentSum + value > capacity:
            groups += 1
            currentSum = value
        else:
            currentSum += value

        if groups > allowedGroups:
            return False

    return True
```

Assumes nonnegative values and a capacity of at least `max(nums)`.

### Applications

- Capacity To Ship Packages Within D Days.
- Split Array Largest Sum.
- Allocate Minimum Number of Pages.
- Painter's Partition.

---

## 11.13 Consecutive Counting Template

```python
def isPossible(day):
    consecutive = groups = 0

    for value in nums:
        if value <= day:
            consecutive += 1

            if consecutive == k:
                groups += 1
                consecutive = 0

                if groups == requiredGroups:
                    return True
        else:
            consecutive = 0

    return False
```

### Applications

- Minimum Number of Days to Make m Bouquets.
- Counting non-overlapping consecutive groups satisfying a threshold.

---

## 11.14 Binary Search on Answer Master Table

| Problem | Left | Right | Feasibility | Objective |
|---|---|---|---|---|
| Koko Eating Bananas | 1 | max(piles) | hours ≤ h | First True |
| Ship Packages | max(weights) | sum(weights) | requiredDays ≤ days | First True |
| Make Bouquets | min(bloomDay) | max(bloomDay) | bouquets ≥ m | First True |
| Smallest Divisor | 1 | max(nums) | total ≤ threshold | First True |
| Split Array Largest Sum | max(nums) | sum(nums) | groups ≤ k | First True |
| Allocate Books | max(pages) | sum(pages) | students ≤ limit | First True |
| Magnetic Force Between Balls | 1 | max(position) − min(position) | placedBalls ≥ m | Last True |
| Aggressive Cows | 1 | max(stalls) − min(stalls) | placedCows ≥ k | Last True |

Distance-based placement problems generally require sorting positions before performing the feasibility check.

---

# 12. Interview Follow-up Questions

## Q1. Why is Binary Search O(log n)?

Every iteration eliminates approximately half of the remaining search space.

After `k` iterations, approximately `n / 2ᵏ` candidates remain.

The search completes when the interval contains one or zero candidates, giving logarithmic time complexity.

---

## Q2. Does Binary Search Always Require a Sorted Array?

No.

Standard binary search requires sorted input.

Binary Search on Answer requires a monotonic feasibility condition across candidate answers.

For example, Koko's piles may be unsorted, but increasing the eating speed never increases the number of hours required.

---

## Q3. What is the Difference Between Lower Bound and Upper Bound?

| Lower Bound | Upper Bound |
|---|---|
| First element ≥ target | First element > target |
| Includes equal values | Excludes equal values |
| `bisect_left()` | `bisect_right()` |

---

## Q4. How Do You Find the Frequency of a Target in O(log n)?

```python
frequency = bisect_right(nums, target) - bisect_left(nums, target)
```

Alternatively, using first and last occurrences:

```python
if first == -1:
    return 0

return last - first + 1
```

---

## Q5. Why Use `left <= right`?

In an inclusive search interval, both boundary positions are candidates.

When `left == right`, one element remains to be checked.

This is useful for exact target search and inclusive boundary search.

---

## Q6. Why Use `left < right`?

A convergence search maintains an interval containing the desired answer.

When both pointers meet, a single candidate remains.

---

## Q7. When Should We Use `right = mid`?

Use it in a convergence search when the middle element could still be the desired answer.

Example:

```python
if nums[mid] < nums[right]:
    right = mid
```

---

## Q8. When Should We Use `right = mid - 1`?

Use it when the middle candidate can safely be excluded from the remaining search interval.

The candidate may already have been checked, saved separately or represented by the boundary invariant.

---

## Q9. Why Use an Upper Midpoint?

When a convergence template updates `left = mid`, an upper midpoint guarantees progress even when only two candidates remain.

```python
mid = left + (right - left + 1) // 2
```

---

## Q10. Why is at Least One Half of a Rotated Sorted Array Sorted?

A rotated ascending array has at most one descending break between adjacent elements.

That break cannot occur inside both halves simultaneously.

Therefore, at least one half remains sorted.

---

## Q11. What Happens When a Rotated Sorted Array Contains Duplicates?

Duplicate values can make it impossible to determine which half is sorted using ordinary boundary comparisons.

Example:

```text
nums = [1,1,1,0,1]
```

For rotated target search, when the target has already been checked and all three boundary values are equal, shrinking both boundaries can resolve the ambiguity.

```python
if nums[left] == nums[mid] == nums[right]:
    left += 1
    right -= 1
```

The worst-case time complexity can degrade to O(n).

Related problems:

- 81. Search in Rotated Sorted Array II
- 154. Find Minimum in Rotated Sorted Array II

---

## Q12. How Do You Find the Number of Rotations?

Find the index of the minimum element.

For a distinct ascending array rotated to the right:

```text
Right Rotations modulo n = Minimum Element Index
```

---

## Q13. Why Does Matrix Binary Search Use the Number of Columns?

Each complete row contains exactly `cols` elements.

Integer division identifies the row.

Modulo identifies the offset inside the row.

```python
row = mid // cols
col = mid % cols
```

---

## Q14. Can We Apply LC 74's Approach to LC 240?

The virtual-array approach requires global row-major ordering.

LC 240 guarantees that individual rows and columns are sorted, but consecutive rows can overlap in value.

A staircase search from the top-right or bottom-left corner is a standard efficient solution for LC 240.

---

## Q15. What is Binary Search on Answer?

Binary Search on Answer searches a range of candidate values.

For each candidate, a feasibility function determines whether it satisfies the requirements.

The monotonic nature of this function allows half of the candidate range to be eliminated during every iteration.

---

## Q16. How Do You Determine the Search Boundaries?

Identify:

- The smallest candidate that could possibly work.
- A sufficiently large candidate that is guaranteed to work for minimum-feasible problems.
- A valid lower bound and safe upper bound for maximum-feasible problems.

Examples:

| Problem | Lower Boundary | Upper Boundary |
|---|---|---|
| Koko | 1 | max(piles) |
| Shipping | max(weights) | sum(weights) |
| Bouquets | min(bloomDay) | max(bloomDay) |

---

## Q17. Why Does Binary Search on Answer Usually Take O(n log R)?

Each binary search iteration requires checking whether a candidate answer is feasible.

If the feasibility function traverses `n` elements:

```text
Feasibility Check = O(n)

Binary Search Iterations = O(log R)

Total = O(n log R)
```

Multiple independent scans to calculate the initial boundaries add O(n) time.

---

## Q18. Why Can't We Return Immediately After Finding a Feasible Answer?

An optimization problem requires finding the best feasible candidate.

A feasible candidate may have a smaller or larger feasible alternative depending on the objective.

Continue searching until the required boundary is located.

---

## Q19. How Do We Decide Between First True and Last True?

### Minimum Feasible Answer

```text
[F, F, F, T, T, T]

Find First True.
```

Examples:

- Minimum speed.
- Minimum capacity.
- Minimum days.

### Maximum Feasible Answer

```text
[T, T, T, F, F, F]

Find Last True.
```

Examples:

- Maximum minimum distance.
- Maximum feasible allocation.
- Largest valid threshold.

---

## Q20. Why Is Greedy Used Inside Binary Search?

Binary search determines which candidate answer to test.

The greedy algorithm efficiently determines whether that candidate is feasible.

Examples:

- Ship Packages → Load as many consecutive packages as possible.
- Make Bouquets → Create a bouquet immediately after finding enough consecutive flowers.
- Magnetic Force → Place each ball at the earliest position satisfying the required distance.

The greedy rule must be justified for the specific problem.

---

## Q21. Should We Return `left`, `right`, `mid` or `ans`?

| Objective | Return |
|---|---|
| Exact target found | `mid` |
| Exact target absent | `-1` |
| First occurrence | Saved result |
| Last occurrence | Saved result |
| Minimum feasible value using inclusive search | `left` |
| Maximum feasible value using inclusive search | `right` |
| Minimum feasible value using convergence | `left` |
| Maximum feasible value using convergence | `left` |
| Minimum element in rotated array | `nums[left]` |
| No guaranteed feasible answer | Saved answer or validated boundary |

---

# 13. Practice Tracker

## Part 1 – Modified Binary Search

| Problem | Difficulty | Pattern | Status |
|---|---|---|---|
| [34. Find First and Last Position of Element in Sorted Array](https://leetcode.com/problems/find-first-and-last-position-of-element-in-sorted-array/) | Medium | Boundary Search | ✅ Completed |
| [33. Search in Rotated Sorted Array](https://leetcode.com/problems/search-in-rotated-sorted-array/) | Medium | Sorted Half Identification | ✅ Completed |
| [153. Find Minimum in Rotated Sorted Array](https://leetcode.com/problems/find-minimum-in-rotated-sorted-array/) | Medium | Rotation Point | ✅ Completed |
| [74. Search a 2D Matrix](https://leetcode.com/problems/search-a-2d-matrix/) | Medium | Virtual 1D Array | ✅ Completed |

## Part 2 – Binary Search on Answer

| Problem | Difficulty | Pattern | Status |
|---|---|---|---|
| [875. Koko Eating Bananas](https://leetcode.com/problems/koko-eating-bananas/) | Medium | Minimum Speed | ✅ Completed |
| [1011. Capacity To Ship Packages Within D Days](https://leetcode.com/problems/capacity-to-ship-packages-within-d-days/) | Medium | Greedy Partitioning | ✅ Completed |
| [1482. Minimum Number of Days to Make m Bouquets](https://leetcode.com/problems/minimum-number-of-days-to-make-m-bouquets/) | Medium | Consecutive Counting | ✅ Completed |

## Phase 2 – Advanced Revision

| Problem | Difficulty | Pattern | Priority | Status |
|---|---|---|---|---|
| [162. Find Peak Element](https://leetcode.com/problems/find-peak-element/) | Medium | Binary Search on Slope | High | ⬜ Pending |
| [1283. Find the Smallest Divisor Given a Threshold](https://leetcode.com/problems/find-the-smallest-divisor-given-a-threshold/) | Medium | Minimum Feasible Answer | Medium | ⬜ Pending |
| [1552. Magnetic Force Between Two Balls](https://leetcode.com/problems/magnetic-force-between-two-balls/) | Medium | Maximum Feasible Answer | High | ⬜ Pending |

## Additional Practice Problems

| Problem | Difficulty | Pattern |
|---|---|---|
| [81. Search in Rotated Sorted Array II](https://leetcode.com/problems/search-in-rotated-sorted-array-ii/) | Medium | Rotated Array with Duplicates |
| [154. Find Minimum in Rotated Sorted Array II](https://leetcode.com/problems/find-minimum-in-rotated-sorted-array-ii/) | Hard | Rotation Point with Duplicates |
| [540. Single Element in a Sorted Array](https://leetcode.com/problems/single-element-in-a-sorted-array/) | Medium | Index Parity |
| [240. Search a 2D Matrix II](https://leetcode.com/problems/search-a-2d-matrix-ii/) | Medium | Sorted Matrix Search |
| [410. Split Array Largest Sum](https://leetcode.com/problems/split-array-largest-sum/) | Hard | Minimize Maximum |
| [2226. Maximum Candies Allocated to K Children](https://leetcode.com/problems/maximum-candies-allocated-to-k-children/) | Medium | Maximum Feasible Answer |
| [4. Median of Two Sorted Arrays](https://leetcode.com/problems/median-of-two-sorted-arrays/) | Hard | Binary Search on Partitions |

## Progress Summary

| Category | Completed |
|---|---:|
| Modified Binary Search | 4/4 |
| Binary Search on Answer | 3/3 |
| Phase 1 Total | 7/7 |
| Planned Phase 2 Revision | 0/3 |

---

# 14. Final Revision Cheat Sheet

## Pattern Identification

| When You See | Think Of |
|---|---|
| Sorted array | Binary Search |
| First occurrence | Find and go left |
| Last occurrence | Find and go right |
| First element ≥ target | Lower Bound |
| First element > target | Upper Bound |
| Frequency | Upper Bound − Lower Bound |
| Rotated array | Identify sorted half |
| Minimum in rotated array | Compare mid with right |
| Sorted matrix | Virtual 1D Binary Search |
| Minimum speed | Binary Search on Answer |
| Minimum capacity | Greedy Feasibility |
| Minimum days | Binary Search on Answer |
| Minimize maximum | First True |
| Maximize minimum | Last True |
| Large candidate range | Check monotonicity |
| Consecutive groups | Greedy counting |
| Independent rounded-up tasks | Ceiling division |

---

## Binary Search Master Table

| Problem | Left | Right | Comparison | Return |
|---|---|---|---|---|
| Standard Binary Search | 0 | n − 1 | `nums[mid]` vs target | mid or -1 |
| First Occurrence | 0 | n − 1 | Match → go left | result |
| Last Occurrence | 0 | n − 1 | Match → go right | result |
| Lower Bound | 0 | n − 1 | `nums[mid] >= target` | left |
| Upper Bound | 0 | n − 1 | `nums[mid] > target` | left |
| Rotated Target Search | 0 | n − 1 | Identify sorted half | mid or -1 |
| Rotated Minimum | 0 | n − 1 | `nums[mid]` vs `nums[right]` | nums[left] |
| Matrix Search | 0 | rows × cols − 1 | Virtual element vs target | Boolean |
| Koko | 1 | max(piles) | hours ≤ h | left |
| Ship Packages | max(weights) | sum(weights) | requiredDays ≤ days | left |
| Make Bouquets | min(bloomDay) | max(bloomDay) | bouquets ≥ m | left |

---

## Binary Search on Answer Comparison

| Feature | LC 875 – Koko | LC 1011 – Shipping | LC 1482 – Bouquets |
|---|---|---|---|
| Minimize | Eating speed | Ship capacity | Days |
| Input | Piles | Weights | Bloom days |
| Left | 1 | max(weights) | min(bloomDay) |
| Right | max(piles) | sum(weights) | max(bloomDay) |
| Mid represents | Speed | Capacity | Day |
| Helper | canFinish | canShip | canMake |
| Technique | Ceiling division | Greedy loading | Consecutive counting |
| Initialize | hours = 0 | requiredDays = 1 | bouquets = 0 |
| Additional state | None | currentLoad | consecutive |
| Feasibility | hours ≤ h | requiredDays ≤ days | bouquets ≥ m |
| Early termination | hours > h | requiredDays > days | bouquets == m |
| Impossible check | Guaranteed feasible | Guaranteed feasible | m × k > n |
| Objective | First True | First True | First True |
| Space | O(1) | O(1) | O(1) |

---

## Important Formulas in One Place

```text
STANDARD BINARY SEARCH
----------------------

Mid = left + (right - left) // 2

Search Left  = right = mid - 1

Search Right = left = mid + 1


BOUNDARY SEARCH
---------------

First Occurrence → Store Mid and Go Left

Last Occurrence → Store Mid and Go Right

Lower Bound → First Index >= Target

Upper Bound → First Index > Target

Frequency = Upper Bound - Lower Bound

Floor Index = Upper Bound - 1

Ceiling Index = Lower Bound


ROTATED SORTED ARRAY
--------------------

Left Half Sorted:
nums[left] <= nums[mid]

Target Within Left Half:
nums[left] <= target < nums[mid]

Target Within Right Half:
nums[mid] < target <= nums[right]


MINIMUM IN ROTATED ARRAY
------------------------

nums[mid] > nums[right]
    → left = mid + 1

nums[mid] < nums[right]
    → right = mid

Minimum Value = nums[left]

Minimum Index = left


MATRIX BINARY SEARCH
--------------------

Total Elements = rows × cols

Row Index = index // cols

Column Index = index % cols

Virtual Index = row × cols + column


CEILING DIVISION
----------------

ceil(a / b) = (a + b - 1) // b


MINIMUM FEASIBLE ANSWER
-----------------------

Possible   → right = mid - 1

Impossible → left = mid + 1

Return left


MAXIMUM FEASIBLE ANSWER
-----------------------

Possible   → left = mid + 1

Impossible → right = mid - 1

Return right


KOKO EATING BANANAS
-------------------

left = 1

right = max(piles)

hours += (pile + speed - 1) // speed

Possible = hours <= h


SHIP PACKAGES
-------------

left = max(weights)

right = sum(weights)

requiredDays = 1

currentLoad = 0

Exceeds Capacity:
    requiredDays += 1
    currentLoad = weight

Possible = requiredDays <= days


MAKE BOUQUETS
-------------

Impossible = m × k > n

left = min(bloomDay)

right = max(bloomDay)

Flower Available:
    bloom <= day

Create Bouquet:
    consecutive == k

Reset Consecutive:
    Bouquet Created
    OR
    Adjacency Broken

Possible = bouquets >= m


TIME COMPLEXITY
---------------

Standard Binary Search = O(log n)

Matrix Binary Search = O(log(m × n))

Binary Search on Answer = O(n × log(R + 1))

R = right - left + 1
```

---

## How to Explain the Approach in an Interview

### Standard Binary Search

> Since the array is sorted, I can compare the target with the middle element and eliminate half of the search space during each iteration. This reduces the time complexity from linear to logarithmic while maintaining constant auxiliary space.

### First and Last Occurrence

> My initial approach would be to traverse the entire array and track the first and last occurrences. Since the array is sorted, I can perform two modified binary searches. Whenever I find the target, I save its index and continue searching towards the required boundary. Both searches together take O(log n) time.

### Search in Rotated Sorted Array

> The important observation is that at least one half of a rotated sorted array with distinct elements is always sorted. I can identify that half using the boundary values and check whether the target falls within its range. Based on that comparison, I eliminate half of the search space during every iteration.

### Find Minimum in Rotated Sorted Array

> I can locate the rotation point by comparing the middle element with the rightmost element. If the middle element is greater, the minimum must exist after it. Otherwise, the middle element remains a possible minimum, so I keep it within the search interval. Eventually, both pointers converge at the minimum element.

### Search a 2D Matrix

> Since the matrix follows a global ascending order across rows, I can logically treat it as a sorted one-dimensional array. I convert each virtual middle index into row and column coordinates using integer division and modulo. This allows me to perform binary search in O(log(m × n)) time with constant auxiliary space.

### Binary Search on Answer

> My initial approach would be to check every possible answer and return the first valid one. The key observation is that feasibility changes monotonically as the candidate value increases. I can therefore binary search the range of possible answers and use a helper function to determine whether each candidate satisfies the requirements.

### Koko Eating Bananas

> I can search for the minimum eating speed between one and the largest pile size. For each candidate speed, I calculate the total hours using ceiling division independently for every pile. If Koko can finish within the given hours, I try a smaller speed. Otherwise, I increase the speed.

### Capacity To Ship Packages

> The minimum possible capacity is the heaviest package, and the maximum required capacity is the sum of all packages. For each candidate capacity, I greedily load packages in their original order and start a new day whenever the next package exceeds the capacity. I then search for the smallest capacity that satisfies the allowed number of days.

### Minimum Days to Make Bouquets

> Since flowers remain available after blooming, increasing the candidate day can only increase or preserve the number of bouquets we can create. I binary search between the earliest and latest bloom days. For each candidate day, I count consecutive bloomed flowers and create a bouquet whenever the count reaches k. I reset the count whenever a bouquet is created or adjacency is broken.

---

# 15. Memory Tricks

## Golden Rule 1 – Binary Search Identification

```text
Sorted Array → Binary Search

Partially Sorted Array → Modified Binary Search

Monotonic Feasibility → Binary Search on Answer
```

## Golden Rule 2 – Standard Binary Search

```text
Target Smaller → Go Left

Target Greater → Go Right

Target Equal → Return
```

## Golden Rule 3 – Boundary Search

```text
First Occurrence → Find, Store and Go Left

Last Occurrence → Find, Store and Go Right

Frequency → Upper Bound - Lower Bound
```

## Golden Rule 4 – Lower Bound and Upper Bound

```text
Lower Bound → First Greater Than or Equal

Upper Bound → First Strictly Greater
```

## Golden Rule 5 – Rotated Sorted Array

```text
Find Mid

Identify Sorted Half

Check Target Range

Eliminate Half
```

## Golden Rule 6 – Minimum in Rotated Array

```text
Mid > Right → Minimum After Mid

Mid < Right → Minimum At Mid or Before

Pointers Meet → Minimum Found
```

## Golden Rule 7 – Keep or Discard Mid

```text
Mid Can Still Be the Answer
    → Preserve Mid in the interval
      or save it before eliminating it.

Mid Cannot Be the Answer
    → Discard Mid.
```

## Golden Rule 8 – Matrix Conversion

```text
Division → Row

Modulo → Column

Both Use Number of Columns
```

## Golden Rule 9 – Binary Search on Answer

```text
Step 1 → Identify What to Minimize or Maximize

Step 2 → Determine Search Boundaries

Step 3 → Verify Monotonicity

Step 4 → Build Feasibility Function

Step 5 → Apply Binary Search

Step 6 → Return the Required Boundary
```

## Golden Rule 10 – Minimum Feasible Answer

```text
[F, F, F, T, T, T]
          ↑
      First True

Possible → Try Smaller

Impossible → Try Larger

Inclusive Search → Return Left
```

## Golden Rule 11 – Maximum Feasible Answer

```text
[T, T, T, F, F, F]
       ↑
   Last True

Possible → Try Larger

Impossible → Try Smaller

Inclusive Search → Return Right
```

## Golden Rule 12 – Feasibility Function Identification

```text
Independent Processing Time
    → Ceiling Division

Consecutive Package Allocation
    → Greedy Partitioning

Adjacent Elements Required
    → Consecutive Counting

Maximum Minimum Distance
    → Greedy Placement
```

## Golden Rule 13 – Search Boundaries

```text
Koko Eating Bananas
    → 1 to max(piles)

Ship Packages
    → max(weights) to sum(weights)

Make Bouquets
    → min(bloomDay) to max(bloomDay)

Smallest Divisor
    → 1 to max(nums)

Split Array Largest Sum
    → max(nums) to sum(nums)

Maximum Minimum Distance
    → 1 to max(position) - min(position)
```

## Golden Rule 14 – Complexity

```text
Eliminate Half Every Time
    → O(log n)

Binary Search + Linear Feasibility
    → O(n log R)

Iterative Binary Search
    → O(1) Auxiliary Space
```

---

## Final Revision Checklist

### Binary Search Fundamentals

- [x] Understand why binary search takes O(log n).
- [x] Understand inclusive search intervals.
- [x] Understand convergence search intervals.
- [x] Understand lower and upper midpoints.
- [x] Understand when to keep or discard mid.
- [x] Understand how to avoid infinite loops.
- [x] Understand monotonicity.

### Boundary Search

- [x] Find first occurrence.
- [x] Find last occurrence.
- [x] Understand lower bound.
- [x] Understand upper bound.
- [x] Calculate frequency using binary search.
- [x] Implement a reusable helper function.

### Modified Binary Search

- [x] Identify the sorted half of a rotated array.
- [x] Search for a target in a rotated array.
- [x] Find the minimum in a rotated sorted array.
- [x] Understand the rotation point.
- [x] Search a globally sorted 2D matrix.
- [x] Convert between 1D and 2D indices.

### Binary Search on Answer

- [x] Identify monotonic feasibility.
- [x] Determine lower and upper search boundaries.
- [x] Find the minimum feasible answer.
- [x] Implement a feasibility helper function.
- [x] Understand integer ceiling division.
- [x] Understand greedy sequential loading.
- [x] Understand consecutive flower counting.
- [x] Handle impossible conditions.
- [x] Apply early termination.
- [x] Analyze feasibility-check complexity.

### Advanced Revision

- [ ] Practice finding peak elements.
- [ ] Practice maximum feasible answer problems.
- [ ] Practice rotated arrays containing duplicates.
- [ ] Practice smallest divisor problems.
- [ ] Practice binary search on partitions.
- [ ] Practice maximum minimum distance problems.
- [ ] Practice median of two sorted arrays.

---

**Pattern 08 – Binary Search | Phase 1 Completed ✅**

**Problems Completed – 7/7**

**Next Pattern → Pattern 09 – Queue & Monotonic Deque**
