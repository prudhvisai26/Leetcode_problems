# Part 3 — Kadane's Algorithm

## 🎯 Concepts Covered

- [x] Kadane's Algorithm Fundamentals
- [x] Maximum Contiguous Subarray Sum
- [x] Minimum Contiguous Subarray Sum
- [x] Running Sum
- [x] Local Maximum vs Global Maximum
- [x] Extend or Restart Technique
- [x] Negative Number Handling
- [x] All-Negative Array Handling
- [x] Maximum Product Subarray
- [x] Modified Kadane's Algorithm
- [x] Prefix and Suffix Product Technique
- [x] Maximum and Minimum Product Tracking
- [x] Zero Handling
- [x] Even and Odd Negative Number Properties
- [x] Subarray Boundary Tracking
- [x] Circular Subarray Fundamentals
- [x] Dynamic Programming State Optimization

---

## 1. What is Kadane's Algorithm?

Kadane's Algorithm is a dynamic programming technique used
to find the maximum sum of a contiguous nonempty subarray
in linear time.

It eliminates the need to generate every possible subarray
by maintaining the best possible subarray ending at each
position.

### Example

```python
nums = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
```

Maximum sum subarray:

```python
[4, -1, 2, 1]
```

```text
4 + (-1) + 2 + 1 = 6
```

Output:

```python
6
```

### Core Intuition

At every position, we have two choices:

1. Continue the previous subarray by including the current element.
2. Discard the previous subarray and start fresh from the current element.

We choose whichever produces the better result.

### Example

```python
nums = [-2, 3, 4]
```

At element 3:

| Choice | Calculation | Result |
|--------|-------------|--------|
| Continue previous subarray | -2 + 3 | 1 |
| Start fresh | 3 | 3 |

Starting fresh produces a better result.

At element 4:

| Choice | Calculation | Result |
|--------|-------------|--------|
| Continue previous subarray | 3 + 4 | 7 |
| Start fresh | 4 | 4 |

Continuing the previous subarray produces a better result.

### Golden Formula

```python
curr_sum = max(num, curr_sum + num)

max_sum = max(max_sum, curr_sum)
```

### Mathematical Intuition

Suppose the previous running sum is negative.

```python
curr_sum = -5
num = 7
```

Continuing:

```text
-5 + 7 = 2
```

Starting fresh:

```text
7
```

Since 7 is greater than 2, carrying the negative running
sum forward provides no benefit.

Suppose the previous running sum is positive.

```python
curr_sum = 5
num = 7
```

Continuing:

```text
5 + 7 = 12
```

Starting fresh:

```text
7
```

Continuing produces a better result.

### Important Observation

A negative element does not necessarily require restarting
the subarray.

Consider:

```python
nums = [4, -1, 2, 1]
```

| Index | Element | Running Sum |
|-------|---------|-------------|
| 0 | 4 | 4 |
| 1 | -1 | 3 |
| 2 | 2 | 5 |
| 3 | 1 | 6 |

Even though -1 is negative, including it allows us to
obtain the maximum sum of 6.

We discard a negative running sum, not every negative element.

### Complexity

| Approach | Time Complexity | Space Complexity |
|----------|-----------------|------------------|
| Generate subarrays and recalculate sums | O(n³) | O(1) with explicit loops |
| Brute Force with Running Sum | O(n²) | O(1) |
| Dynamic Programming Array | O(n) | O(n) |
| Kadane's Algorithm | O(n) | O(1) |

---

## 2. Kadane's Algorithm vs Prefix Sum vs Sliding Window

These techniques are commonly used for contiguous
subarray problems.

However, their objectives are different.

### Kadane's Algorithm

Used when we need to optimize the sum or product of a
contiguous subarray.

```python
nums = [-2, 1, -3, 4, -1, 2, 1]
```

Question:

Find the maximum possible contiguous subarray sum.

```python
# Output: 6
```

### Prefix Sum

Used when we need to calculate range sums or identify
subarrays satisfying a particular sum condition.

```python
nums = [1, 1, 1]
k = 2
```

Question:

Count the number of subarrays whose sum equals K.

```python
# Output: 2
```

### Sliding Window

Used when we need to maintain a contiguous window satisfying
a specific constraint.

```python
nums = [2, 1, 5, 1, 3, 2]
k = 3
```

Question:

Find the maximum sum of a subarray of exactly three elements.

```python
# Output: 9

# [5, 1, 3]
```

### Comparison

| Feature | Kadane's Algorithm | Prefix Sum | Sliding Window |
|---------|--------------------|------------|----------------|
| Primary Purpose | Optimize contiguous sum or product | Range calculations and target matching | Maintain a window |
| Window Size | Variable | Variable | Fixed or variable |
| Negative Numbers | Supported | Supported | Depends on condition |
| HashMap Required | No for standard Kadane's | Sometimes | Sometimes |
| Historical Information | Best ending states | Previous cumulative values | Current window state |
| Common Time Complexity | O(n) | O(n) | O(n) |
| Additional Space | O(1) | O(1) to O(n) | O(1) to O(n) |
| Core Decision | Extend or restart | Find matching previous state | Expand or shrink |

### Pattern Selection

| Problem Statement | Preferred Technique |
|-------------------|---------------------|
| Maximum contiguous subarray sum | Kadane's Algorithm |
| Minimum contiguous subarray sum | Minimum Kadane's |
| Maximum contiguous product | Modified Kadane's |
| Maximum sum of exactly K elements | Fixed Sliding Window |
| Count subarrays with sum K | Prefix Sum + Frequency |
| Longest subarray with sum K | Prefix Sum + Earliest Index |
| Maximum consecutive ones with K flips | Variable Sliding Window |
| Multiple range sum queries | Prefix Array |
| Multiple range updates | Difference Array |
| Maximum sum of non-adjacent elements | Dynamic Programming |

---

## 3. How to Identify Kadane's Algorithm

Look for the following keywords in a problem.

| Problem Statement | Possible Technique |
|-------------------|--------------------|
| Maximum subarray sum | Standard Kadane's |
| Minimum subarray sum | Minimum Kadane's |
| Maximum product subarray | Modified Kadane's |
| Maximum circular subarray sum | Maximum + Minimum Kadane's |
| Maximum sum with one deletion | Kadane's with multiple states |
| Maximum absolute subarray sum | Maximum + Minimum Kadane's |
| Maximum difference between two positions | Kadane's on differences |
| Maximum sum after concatenation | Extended Kadane's |
| Maximum contiguous gain | Kadane's Algorithm |
| Maximum profit from consecutive changes | Kadane's on differences |

### Important Identification Conditions

- The problem involves a contiguous subarray or segment.
- The objective is to maximize or minimize a value.
- The subarray length is usually unrestricted.
- The array may contain positive, negative and zero values.
- A previous optimal ending state can help calculate the current state.
- We can decide whether to extend or restart a subarray.

### Common Keywords

```text
Maximum Sum

Minimum Sum

Maximum Product

Contiguous Subarray

Largest Sum

Maximum Gain

Maximum Absolute Sum

Circular Subarray

Best Ending Here
```

### When Standard Kadane's Algorithm Is Not Enough

| Condition | Alternative Technique |
|-----------|----------------------|
| Exactly K elements required | Fixed Sliding Window |
| Count all valid subarrays | Prefix Sum + HashMap |
| Find a specific target sum | Prefix Sum + HashMap |
| Non-contiguous elements allowed | Problem-specific DP or Greedy |
| Elements cannot be adjacent | House Robber DP |
| Maximum element in every window | Monotonic Deque |
| Multiple range updates | Difference Array |
| Length constraints on maximum sum | Prefix Sum + Deque or other constrained optimization |

### Core Question to Ask Yourself

> At every index, can I calculate the best subarray ending here
> by either extending a previous candidate or starting fresh?

If yes, Kadane's Algorithm or one of its variations may apply.

---

# 4. Important Kadane's Algorithm Variations

## Variation 1 — Standard Kadane's Algorithm

### When to Use

- Maximum contiguous subarray sum.
- Maximum continuous gain.
- Arrays containing positive and negative numbers.
- Finding the best unrestricted contiguous segment.

### Core Intuition

At every position, compare:

1. Starting a new subarray using the current element.
2. Extending the best previous subarray.

### Formula

```python
curr_sum = max(num, curr_sum + num)

max_sum = max(max_sum, curr_sum)
```

### Template

```python
curr_sum = nums[0]
max_sum = nums[0]

for i in range(1, len(nums)):
    num = nums[i]

    curr_sum = max(num, curr_sum + num)

    max_sum = max(max_sum, curr_sum)

return max_sum
```

### Example

```python
nums = [-2, 3, -1, 5, -6]
```

| Index | Number | Start Fresh | Continue | Current Sum | Maximum Sum |
|-------|--------|-------------|----------|-------------|-------------|
| 0 | -2 | -2 | — | -2 | -2 |
| 1 | 3 | 3 | 1 | 3 | 3 |
| 2 | -1 | -1 | 2 | 2 | 3 |
| 3 | 5 | 5 | 7 | 7 | 7 |
| 4 | -6 | -6 | 1 | 1 | 7 |

Maximum subarray:

```python
[3, -1, 5]
```

Output:

```python
7
```

Time Complexity: O(n)

Space Complexity: O(1)

### Related Problem

- LC 53 — Maximum Subarray

---

## Variation 2 — Kadane's Algorithm Using Reset Technique

This is another way of implementing standard Kadane's Algorithm.

### When to Use

- Maximum contiguous subarray sum.
- Running sum problems.
- When negative cumulative contributions can be discarded.

### Core Intuition

Whenever the running sum becomes negative, carrying it
forward decreases any future subarray sum.

Therefore, reset the running sum to zero after considering
it for the global maximum.

### Template

```python
curr_sum = 0
max_sum = float("-inf")

for num in nums:
    curr_sum += num

    max_sum = max(max_sum, curr_sum)

    if curr_sum < 0:
        curr_sum = 0

return max_sum
```

### Order of Operations

```text
1. ADD

2. UPDATE

3. RESET
```

### Example

```python
nums = [-2, 1, -3, 4, -1, 2, 1]
```

| Index | Number | Current Sum | Maximum Sum | After Reset |
|-------|--------|-------------|-------------|-------------|
| 0 | -2 | -2 | -2 | 0 |
| 1 | 1 | 1 | 1 | 1 |
| 2 | -3 | -2 | 1 | 0 |
| 3 | 4 | 4 | 4 | 4 |
| 4 | -1 | 3 | 4 | 3 |
| 5 | 2 | 5 | 5 | 5 |
| 6 | 1 | 6 | 6 | 6 |

Output:

```python
6
```

### Why Update Before Resetting?

Consider:

```python
nums = [-3, -2, -5, -1]
```

Incorrect implementation:

```python
curr_sum = 0
max_sum = float("-inf")

for num in nums:
    curr_sum += num

    if curr_sum < 0:
        curr_sum = 0

    max_sum = max(max_sum, curr_sum)
```

Incorrect output:

```python
0
```

Expected output:

```python
-1
```

Resetting before updating allows an empty subarray with
sum zero to incorrectly become the answer.

### Correct Implementation

```python
curr_sum += num

max_sum = max(max_sum, curr_sum)

if curr_sum < 0:
    curr_sum = 0
```

### Important Observation

The reset version stores a nonnegative contribution for
the next iteration after the reset.

The standard recurrence stores the actual maximum nonempty
subarray sum ending at the current position.

Both approaches produce the same global maximum.

### Related Problem

- LC 53 — Maximum Subarray

---

## Variation 3 — Minimum Subarray Sum

### When to Use

- Minimum contiguous subarray sum.
- Maximum loss.
- Finding the minimum segment for circular subarray problems.
- Maximum absolute subarray sum.

### Core Intuition

For maximum subarray sum, negative running sums hurt
future candidates.

For minimum subarray sum, positive running sums hurt
future candidates.

### Formula

```python
curr_min = min(num, curr_min + num)

min_sum = min(min_sum, curr_min)
```

### Template

```python
curr_min = nums[0]
min_sum = nums[0]

for i in range(1, len(nums)):
    num = nums[i]

    curr_min = min(num, curr_min + num)

    min_sum = min(min_sum, curr_min)

return min_sum
```

### Reset Technique

```python
curr_sum = 0
min_sum = float("inf")

for num in nums:
    curr_sum += num

    min_sum = min(min_sum, curr_sum)

    if curr_sum > 0:
        curr_sum = 0

return min_sum
```

### Example

```python
nums = [3, -4, 2, -3, -1, 7]
```

| Index | Number | Current Minimum | Global Minimum |
|-------|--------|-----------------|----------------|
| 0 | 3 | 3 | 3 |
| 1 | -4 | -4 | -4 |
| 2 | 2 | -2 | -4 |
| 3 | -3 | -5 | -5 |
| 4 | -1 | -6 | -6 |
| 5 | 7 | 1 | -6 |

Minimum subarray:

```python
[-4, 2, -3, -1]
```

Output:

```python
-6
```

### Maximum vs Minimum Kadane's

| Feature | Maximum Sum | Minimum Sum |
|---------|-------------|-------------|
| Comparison | max() | min() |
| Reset Condition | Running sum < 0 | Running sum > 0 |
| Global Initialization | Negative infinity | Positive infinity |
| Objective | Largest sum | Smallest sum |

Time Complexity: O(n)

Space Complexity: O(1)

---

## Variation 4 — Tracking Subarray Start and End Indices

### When to Use

- Return the actual maximum subarray.
- Return starting and ending positions.
- Find the boundaries of the optimal segment.

### Core Intuition

Whenever we discard a negative running sum, the next
element becomes a candidate starting position.

Whenever we find a new global maximum, record the
candidate start and current ending position.

### Template

```python
curr_sum = 0
max_sum = float("-inf")

temp_start = 0
start = 0
end = 0

for i, num in enumerate(nums):
    curr_sum += num

    if curr_sum > max_sum:
        max_sum = curr_sum
        start = temp_start
        end = i

    if curr_sum < 0:
        curr_sum = 0
        temp_start = i + 1

return max_sum, start, end
```

### Example

```python
nums = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
```

| Index | Number | Current Sum Before Reset | Max Sum | Next Candidate Start | Best Start | Best End |
|-------|--------|--------------------------|---------|----------------------|------------|----------|
| 0 | -2 | -2 | -2 | 1 | 0 | 0 |
| 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| 2 | -3 | -2 | 1 | 3 | 1 | 1 |
| 3 | 4 | 4 | 4 | 3 | 3 | 3 |
| 4 | -1 | 3 | 4 | 3 | 3 | 3 |
| 5 | 2 | 5 | 5 | 3 | 3 | 5 |
| 6 | 1 | 6 | 6 | 3 | 3 | 6 |
| 7 | -5 | 1 | 6 | 3 | 3 | 6 |
| 8 | 4 | 5 | 6 | 3 | 3 | 6 |

### Result

```python
max_sum = 6

start = 3
end = 6

subarray = nums[start:end + 1]

# [4, -1, 2, 1]
```

### Important Variables

| Variable | Purpose |
|----------|---------|
| `temp_start` | Candidate starting index |
| `start` | Best subarray starting index |
| `end` | Best subarray ending index |
| `curr_sum` | Running sum |
| `max_sum` | Global maximum sum |

### Complexity

Time Complexity: O(n)

Auxiliary Space Complexity: O(1)

Returning an actual Python list slice requires O(k)
additional output space for a subarray of length k.

---

## Variation 5 — Modified Kadane's Algorithm for Maximum Product

### When to Use

- Maximum contiguous subarray product.
- Arrays containing positive and negative numbers.
- Multiplication-based optimization.
- Problems where a minimum value can become a maximum.

### Why Standard Kadane's Algorithm Fails

Consider:

```python
nums = [-2, 3, -4]
```

If we discard negative products:

```text
-2 → Discard

3 → Keep

3 × -4 = -12 → Discard
```

We would miss:

```python
-2 * 3 * -4

# 24
```

A negative product can become a positive product when
multiplied by another negative number.

Therefore, we must preserve both maximum and minimum
products ending at the previous index.

### Important Variables

| Variable | Purpose |
|----------|---------|
| `curr_max` | Maximum product ending at current index |
| `curr_min` | Minimum product ending at current index |
| `max_product` | Maximum product found anywhere |
| `prev_max` | Previous maximum ending product |
| `prev_min` | Previous minimum ending product |

### Three Possible Candidates

At every index, we have three choices.

1. Start a new subarray using the current element.
2. Extend the previous maximum product.
3. Extend the previous minimum product.

### Formula

```python
curr_max = max(
    num,
    prev_max * num,
    prev_min * num
)

curr_min = min(
    num,
    prev_max * num,
    prev_min * num
)

max_product = max(max_product, curr_max)
```

### Template

```python
curr_max = nums[0]
curr_min = nums[0]
max_product = nums[0]

for i in range(1, len(nums)):
    num = nums[i]

    prev_max = curr_max
    prev_min = curr_min

    curr_max = max(num, prev_max * num, prev_min * num)

    curr_min = min(num, prev_max * num, prev_min * num)

    max_product = max(max_product, curr_max)

return max_product
```

### Example

```python
nums = [-2, 3, -4]
```

Initially:

```python
curr_max = -2
curr_min = -2
max_product = -2
```

### Index 1

```python
num = 3
```

Candidates:

```text
Start Fresh       = 3

Previous Maximum  = -2 × 3 = -6

Previous Minimum  = -2 × 3 = -6
```

```python
curr_max = max(3, -6, -6)

# 3

curr_min = min(3, -6, -6)

# -6
```

### Index 2

```python
num = -4
```

Candidates:

```text
Start Fresh       = -4

Previous Maximum  = 3 × -4 = -12

Previous Minimum  = -6 × -4 = 24
```

```python
curr_max = max(-4, -12, 24)

# 24

curr_min = min(-4, -12, 24)

# -12
```

Output:

```python
24
```

### Dry Run Summary

| Index | Num | Previous Max | Previous Min | Current Max | Current Min | Global Max |
|-------|-----|--------------|--------------|-------------|-------------|------------|
| 0 | -2 | — | — | -2 | -2 | -2 |
| 1 | 3 | -2 | -2 | 3 | -6 | 3 |
| 2 | -4 | 3 | -6 | 24 | -12 | 24 |

### Why Do We Need Previous Values?

Incorrect:

```python
curr_max = max(num, curr_max * num, curr_min * num)

curr_min = min(num, curr_max * num, curr_min * num)
```

The second calculation uses the newly updated `curr_max`,
which can incorrectly multiply the current element twice.

Correct:

```python
prev_max = curr_max
prev_min = curr_min

curr_max = max(num, prev_max * num, prev_min * num)

curr_min = min(num, prev_max * num, prev_min * num)
```

### Related Problem

- LC 152 — Maximum Product Subarray

Time Complexity: O(n)

Space Complexity: O(1)

---

## Variation 6 — Prefix and Suffix Product

### When to Use

- Maximum product subarray with integer elements.
- Arrays containing positive numbers, negative numbers and zeros.
- Problems where both traversal directions reveal optimal candidates.

### Core Intuition

For nonzero integers, every element has an absolute value
of at least one.

Multiplying additional nonzero integer elements cannot
decrease the absolute magnitude of a product.

The sign of the product depends on the number of
negative elements.

### Case 1 — Even Number of Negative Elements

```python
nums = [-2, 3, -4]
```

```text
-2 × 3 × -4 = 24
```

The entire nonzero segment produces a positive product.

```python
# Maximum Product = 24
```

### Case 2 — Odd Number of Negative Elements

```python
nums = [-2, 3, -4, 5, -6]
```

Entire product:

```text
-2 × 3 × -4 × 5 × -6 = -720
```

To obtain a positive product, we can exclude an odd
number of negative elements.

The two important candidates are:

1. Remove the prefix through the first negative element.
2. Remove the suffix starting at the last negative element.

### Remove Through the First Negative

```python
[3, -4, 5, -6]
```

```text
3 × -4 × 5 × -6 = 360
```

### Remove From the Last Negative

```python
[-2, 3, -4, 5]
```

```text
-2 × 3 × -4 × 5 = 120
```

Maximum product:

```python
max(360, 120)

# 360
```

### Why Traverse Both Directions?

A left-to-right traversal considers prefixes.

A right-to-left traversal considers suffixes.

Together, they consider both ways of excluding the
necessary negative boundary.

### Case 3 — Zero Elements

```python
nums = [2, 3, 0, -2, -4]
```

Zero divides the array into independent nonzero segments.

```python
[2, 3]

# Product = 6

[0]

# Product = 0

[-2, -4]

# Product = 8
```

Maximum product:

```python
8
```

Whenever a product becomes zero, we reset it to one
before processing the next element.

### Why Reset to 1?

One is the multiplicative identity.

```python
1 * 5

# 5
```

Resetting to zero would prevent the running product
from recovering.

```python
0 * 5

# 0
```

### Template

```python
prefix = suffix = 1

max_product = float("-inf")

n = len(nums)

for i in range(n):
    if prefix == 0:
        prefix = 1

    if suffix == 0:
        suffix = 1

    prefix *= nums[i]
    suffix *= nums[n - 1 - i]

    max_product = max(max_product, prefix, suffix)

return max_product
```

### Dry Run

```python
nums = [2, 3, -2, 4]
```

| Index | Left Element | Right Element | Prefix | Suffix | Maximum Product |
|-------|--------------|---------------|--------|--------|-----------------|
| 0 | 2 | 4 | 2 | 4 | 4 |
| 1 | 3 | -2 | 6 | -8 | 6 |
| 2 | -2 | 3 | -12 | -24 | 6 |
| 3 | 4 | 2 | -48 | -48 | 6 |

Output:

```python
6
```

### Important Limitation

The prefix and suffix technique relies on nonzero elements
having absolute values of at least one.

It is not guaranteed to work for arbitrary fractional values.

Example:

```python
nums = [0.5, 4, 0.5]
```

Prefix products:

```python
[0.5, 2, 1]
```

Suffix products:

```python
[0.5, 2, 1]
```

The actual maximum product is:

```python
[4]

# Output: 4
```

Modified Kadane's Algorithm handles this case.

### Related Problem

- LC 152 — Maximum Product Subarray

Time Complexity: O(n)

Space Complexity: O(1)

---

## Variation 7 — Maximum Circular Subarray Sum

### When to Use

- Circular arrays.
- Subarrays that can wrap around the ending position.
- Maximum sum involving both the suffix and prefix of an array.

### Example

```python
nums = [5, -3, 5]
```

Standard maximum subarray:

```python
[5, -3, 5]

# Sum = 7
```

Circular maximum subarray:

```python
[5, 5]

# Sum = 10
```

The last element connects to the first element.

### Core Intuition

There are two possible cases.

### Case 1 — Maximum Subarray Does Not Wrap

Use standard Kadane's Algorithm.

```python
max_sum
```

### Case 2 — Maximum Subarray Wraps Around

Find the minimum contiguous subarray and exclude it
from the total array sum.

```python
circular_sum = total_sum - min_sum
```

### Formula

```python
result = max(max_sum, total_sum - min_sum)
```

### Example

```python
nums = [5, -3, 5]
```

```text
Total Sum = 5 - 3 + 5 = 7

Minimum Subarray Sum = -3

Circular Sum = 7 - (-3)

             = 10
```

### Important Edge Case — All Negative Numbers

```python
nums = [-3, -2, -5]
```

```text
Total Sum = -10

Minimum Subarray Sum = -10

Circular Sum = -10 - (-10)

             = 0
```

This incorrectly represents an empty subarray.

Since a nonempty subarray is required, return the standard
maximum sum when all elements are negative.

### Template

```python
curr_max = max_sum = nums[0]
curr_min = min_sum = nums[0]

total_sum = nums[0]

for i in range(1, len(nums)):
    num = nums[i]

    total_sum += num

    curr_max = max(num, curr_max + num)
    max_sum = max(max_sum, curr_max)

    curr_min = min(num, curr_min + num)
    min_sum = min(min_sum, curr_min)

if max_sum < 0:
    return max_sum

return max(max_sum, total_sum - min_sum)
```

### Related Problem

- LC 918 — Maximum Sum Circular Subarray

Time Complexity: O(n)

Space Complexity: O(1)

---

## Variation 8 — Maximum Absolute Subarray Sum

### When to Use

- Maximum absolute contiguous subarray sum.
- Problems where both large positive and large negative
  results are valuable.

### Core Intuition

The maximum absolute sum can come from either:

1. The maximum positive subarray sum.
2. The absolute value of the minimum negative subarray sum.

### Formula

```python
result = max(abs(max_sum), abs(min_sum))
```

### Example

```python
nums = [2, -5, 1, -4, 3]
```

```text
Maximum Subarray Sum = 3

Minimum Subarray Sum = -8

Maximum Absolute Sum = max(3, 8)

                     = 8
```

### Template

```python
curr_max = max_sum = nums[0]
curr_min = min_sum = nums[0]

for i in range(1, len(nums)):
    num = nums[i]

    curr_max = max(num, curr_max + num)
    max_sum = max(max_sum, curr_max)

    curr_min = min(num, curr_min + num)
    min_sum = min(min_sum, curr_min)

return max(abs(max_sum), abs(min_sum))
```

### Related Problem

- LC 1749 — Maximum Absolute Sum of Any Subarray

Time Complexity: O(n)

Space Complexity: O(1)

---

## Variation 9 — Kadane's Algorithm on Differences

### When to Use

- Maximum profit from buying and selling once.
- Maximum difference between a later and an earlier value.
- Maximum cumulative gain across consecutive changes.

### Example

```python
prices = [7, 1, 5, 3, 6, 4]
```

Calculate consecutive differences.

```python
differences = [-6, 4, -2, 3, -2]
```

| Day Transition | Calculation | Difference |
|----------------|-------------|------------|
| 0 → 1 | 1 - 7 | -6 |
| 1 → 2 | 5 - 1 | 4 |
| 2 → 3 | 3 - 5 | -2 |
| 3 → 4 | 6 - 3 | 3 |
| 4 → 5 | 4 - 6 | -2 |

Maximum subarray of differences:

```python
[4, -2, 3]
```

```text
4 + (-2) + 3 = 5
```

Equivalent transaction:

```text
Buy at 1

Sell at 6

Profit = 5
```

### Mathematical Intuition

```text
(prices[2] - prices[1])
+ (prices[3] - prices[2])
+ (prices[4] - prices[3])

= prices[4] - prices[1]
```

Intermediate values cancel each other.

### Template

```python
curr_profit = 0
max_profit = 0

for i in range(1, len(prices)):
    difference = prices[i] - prices[i - 1]

    curr_profit = max(0, curr_profit + difference)

    max_profit = max(max_profit, curr_profit)

return max_profit
```

### Why Initialize Maximum Profit to Zero?

The problem allows us to avoid making a transaction.

Therefore, zero profit is a valid result even when all
prices decrease.

This differs from LC 53, where a nonempty subarray
must be selected.

### Related Problem

- LC 121 — Best Time to Buy and Sell Stock

Time Complexity: O(n)

Space Complexity: O(1)

---

## Variation 10 — Kadane's Algorithm with One Deletion

### When to Use

- Maximum subarray sum after deleting at most one element.
- Problems where one unfavorable element can be skipped.
- Dynamic programming with additional states.

### Core Intuition

Maintain two states.

1. Maximum ending sum without deleting any element.
2. Maximum ending sum after deleting exactly one element
   from the considered segment.

### Example

```python
nums = [1, -2, 0, 3]
```

Without deletion:

```python
[3]

# Maximum Sum = 3
```

Delete -2:

```python
[1, 0, 3]

# Maximum Sum = 4
```

### Formula

```python
without_delete = max(
    num,
    prev_without_delete + num
)

with_delete = max(
    prev_without_delete,
    prev_with_delete + num
)
```

### Explanation

For the deletion state, we have two possibilities.

- Delete the current element and preserve the previous
  sum without deletion.
- Keep the current element and extend a segment where
  a deletion has already occurred.

### Template

```python
without_delete = nums[0]
with_delete = float("-inf")

max_sum = nums[0]

for i in range(1, len(nums)):
    num = nums[i]

    prev_without_delete = without_delete
    prev_with_delete = with_delete

    without_delete = max(
        num,
        prev_without_delete + num
    )

    with_delete = max(
        prev_without_delete,
        prev_with_delete + num
    )

    max_sum = max(max_sum, without_delete, with_delete)

return max_sum
```

### Related Problem

- LC 1186 — Maximum Subarray Sum with One Deletion

Time Complexity: O(n)

Space Complexity: O(1)

---

# 5. Important Python Concepts

## Negative Infinity

```python
max_sum = float("-inf")
```

Negative infinity is smaller than every finite integer.

### Example

```python
max_sum = float("-inf")

print(max(max_sum, -10))
```

Output:

```python
-10
```

### Why Not Initialize Maximum Sum to Zero?

```python
nums = [-5, -2, -8]
```

Incorrect:

```python
max_sum = 0
```

Every element is smaller than zero.

Therefore, the maximum remains zero even though zero
is not a valid nonempty subarray sum.

Correct:

```python
max_sum = float("-inf")
```

Alternative:

```python
max_sum = nums[0]
```

---

## Positive Infinity

```python
min_sum = float("inf")
```

Positive infinity is greater than every finite integer.

Useful when finding:

- Minimum subarray sum.
- Minimum product.
- Minimum cost.
- Minimum distance.

### Example

```python
min_sum = float("inf")

print(min(min_sum, 10))
```

Output:

```python
10
```

---

## Multiple Variable Initialization

Instead of writing:

```python
curr_max = nums[0]
curr_min = nums[0]
max_product = nums[0]
```

We can write:

```python
curr_max = curr_min = max_product = nums[0]
```

Similarly:

```python
prefix = suffix = 1
```

This is safe for immutable numeric values.

---

## Multiple Arguments in max() and min()

Instead of writing:

```python
max_product = max(max_product, max(prefix, suffix))
```

We can write:

```python
max_product = max(max_product, prefix, suffix)
```

### Example

```python
print(max(-4, -12, 24))

print(min(-4, -12, 24))
```

Output:

```text
24
-12
```

Useful for Modified Kadane's Algorithm.

---

## Simultaneous Assignment

Python evaluates the right-hand side expressions before
assigning the new values.

### Example

```python
a = 2
b = 5

a, b = b, a
```

Output:

```python
a = 5
b = 2
```

### Modified Kadane's Application

```python
curr_max, curr_min = (
    max(num, curr_max * num, curr_min * num),
    min(num, curr_max * num, curr_min * num)
)
```

Both calculations use the previous values of `curr_max`
and `curr_min`.

### Why Is This Useful?

It prevents accidental usage of newly updated values.

However, explicitly storing `prev_max` and `prev_min`
can improve readability during interviews.

---

## Swapping Maximum and Minimum Products

When multiplying by a negative number, the ordering of
previous products reverses.

```python
curr_max = 5
curr_min = -3
num = -2
```

```text
5 × -2 = -10

-3 × -2 = 6
```

The previous minimum produces the new maximum.

We can swap the states before multiplication.

```python
if num < 0:
    curr_max, curr_min = curr_min, curr_max
```

Then calculate:

```python
curr_max = max(num, curr_max * num)

curr_min = min(num, curr_min * num)
```

### Complete Alternative Template

```python
curr_max = curr_min = max_product = nums[0]

for i in range(1, len(nums)):
    num = nums[i]

    if num < 0:
        curr_max, curr_min = curr_min, curr_max

    curr_max = max(num, curr_max * num)
    curr_min = min(num, curr_min * num)

    max_product = max(max_product, curr_max)

return max_product
```

---

## Reverse Index Calculation

To access elements from the opposite direction:

```python
nums[n - 1 - i]
```

### Example

```python
nums = [2, 3, -2, 4]

n = len(nums)
```

| i | Left Index | Right Index | Left Value | Right Value |
|---|------------|-------------|------------|-------------|
| 0 | 0 | 3 | 2 | 4 |
| 1 | 1 | 2 | 3 | -2 |
| 2 | 2 | 1 | -2 | 3 |
| 3 | 3 | 0 | 4 | 2 |

### Template

```python
for i in range(len(nums)):
    left = nums[i]

    right = nums[len(nums) - 1 - i]
```

### Alternative Using Negative Indexing

```python
for i in range(len(nums)):
    left = nums[i]

    right = nums[-i - 1]
```

---

## Avoiding Unnecessary List Slicing

This implementation creates an additional list:

```python
for num in nums[1:]:
    pass
```

The slice `nums[1:]` requires O(n) additional space.

To maintain O(1) auxiliary space:

```python
for i in range(1, len(nums)):
    num = nums[i]
```

This is particularly important when claiming constant
space complexity in interviews.

---

## Additive and Multiplicative Identity

| Operation | Identity | Example |
|-----------|----------|---------|
| Addition | 0 | `0 + 5 = 5` |
| Multiplication | 1 | `1 × 5 = 5` |

### Running Sum Initialization

```python
curr_sum = 0
```

### Running Product Initialization

```python
prefix = 1
suffix = 1
```

### Maximum and Minimum Initialization

```python
max_sum = float("-inf")

min_sum = float("inf")
```

### Important Rule

The identity used to initialize a running calculation
is different from the initial answer when a nonempty
subarray is required.

---

# 6. Problems Practiced

## Problem 1 — LC 53: Maximum Subarray

[LeetCode Problem](https://leetcode.com/problems/maximum-subarray/)

**Difficulty:** Medium

**Pattern:** Kadane's Algorithm

### Problem

Given an integer array `nums`, find the contiguous
nonempty subarray with the largest sum and return its sum.

### Example 1

```python
nums = [-2, 1, -3, 4, -1, 2, 1, -5, 4]

# Output: 6
```

Maximum subarray:

```python
[4, -1, 2, 1]
```

```text
4 + (-1) + 2 + 1 = 6
```

### Example 2

```python
nums = [1]

# Output: 1
```

### Example 3

```python
nums = [5, 4, -1, 7, 8]

# Output: 23
```

### Example 4

```python
nums = [-3, -2, -5, -1]

# Output: -1
```

---

### Brute Force

1. Iterate through every possible starting index.
2. Initialize the current sum to zero.
3. Expand the subarray using another loop.
4. Add every element to the current sum.
5. Update the maximum sum for every possible subarray.

```python
def maxSubArray(nums):
    max_sum = float("-inf")

    for i in range(len(nums)):
        curr_sum = 0

        for j in range(i, len(nums)):
            curr_sum += nums[j]

            max_sum = max(max_sum, curr_sum)

    return max_sum
```

### Brute Force Dry Run

```python
nums = [-2, 3, -1]
```

| Start | End | Subarray | Sum | Maximum Sum |
|-------|-----|----------|-----|-------------|
| 0 | 0 | `[-2]` | -2 | -2 |
| 0 | 1 | `[-2, 3]` | 1 | 1 |
| 0 | 2 | `[-2, 3, -1]` | 0 | 1 |
| 1 | 1 | `[3]` | 3 | 3 |
| 1 | 2 | `[3, -1]` | 2 | 3 |
| 2 | 2 | `[-1]` | -1 | 3 |

Output:

```python
3
```

**Time Complexity:** O(n²)

**Space Complexity:** O(1)

### Bottleneck

We repeatedly evaluate overlapping subarrays for
different starting positions.

The problem only requires the maximum possible sum,
so we can eliminate starting positions that cannot
improve future candidates.

---

### Optimal Approach 1 — Kadane's Algorithm Using Reset

1. Initialize the current sum to zero.
2. Initialize the maximum sum to negative infinity.
3. Add the current element to the running sum.
4. Update the global maximum.
5. Reset the running sum whenever it becomes negative.

### Mathematical Intuition

Suppose:

```python
curr_sum = -5

next_num = 7
```

Continuing the previous subarray:

```text
-5 + 7 = 2
```

Starting fresh:

```text
7
```

Starting fresh produces a better result.

### General Proof

Let the current running sum be S, where S is negative.

Let the sum of any future continuation be X.

```text
S < 0

S + X < X
```

Therefore, attaching a negative running sum to a future
segment always produces a smaller sum than starting
from that future segment.

We can safely discard the negative running sum after
considering it for the current answer.

---

### Dry Run

```python
nums = [-2, 1, -3, 4, -1, 2, 1, -5, 4]

curr_sum = 0
max_sum = float("-inf")
```

| Index | Number | Current Sum | Maximum Sum | After Reset |
|-------|--------|-------------|-------------|-------------|
| 0 | -2 | -2 | -2 | 0 |
| 1 | 1 | 1 | 1 | 1 |
| 2 | -3 | -2 | 1 | 0 |
| 3 | 4 | 4 | 4 | 4 |
| 4 | -1 | 3 | 4 | 3 |
| 5 | 2 | 5 | 5 | 5 |
| 6 | 1 | 6 | 6 | 6 |
| 7 | -5 | 1 | 6 | 1 |
| 8 | 4 | 5 | 6 | 5 |

### Step-by-Step Explanation

#### Index 0

```python
num = -2

curr_sum = 0 + (-2)

# -2

max_sum = max(float("-inf"), -2)

# -2
```

The running sum is negative.

```python
curr_sum = 0
```

#### Index 1

```python
num = 1

curr_sum = 0 + 1

# 1

max_sum = max(-2, 1)

# 1
```

#### Index 2

```python
num = -3

curr_sum = 1 + (-3)

# -2
```

The running sum becomes negative.

```python
max_sum = 1

curr_sum = 0
```

#### Index 3

```python
num = 4

curr_sum = 0 + 4

# 4

max_sum = 4
```

#### Index 4

```python
num = -1

curr_sum = 4 + (-1)

# 3

max_sum = 4
```

Although the current element is negative, the running
sum is still positive.

Therefore, we continue the current subarray.

#### Index 5

```python
num = 2

curr_sum = 3 + 2

# 5

max_sum = 5
```

#### Index 6

```python
num = 1

curr_sum = 5 + 1

# 6

max_sum = 6
```

#### Index 7

```python
num = -5

curr_sum = 6 + (-5)

# 1

max_sum = 6
```

#### Index 8

```python
num = 4

curr_sum = 1 + 4

# 5

max_sum = 6
```

Maximum subarray:

```python
[4, -1, 2, 1]
```

Output:

```python
6
```

---

### Important Edge Case — All Negative Numbers

```python
nums = [-3, -2, -5, -1]
```

| Index | Number | Current Sum | Maximum Sum | After Reset |
|-------|--------|-------------|-------------|-------------|
| 0 | -3 | -3 | -3 | 0 |
| 1 | -2 | -2 | -2 | 0 |
| 2 | -5 | -5 | -2 | 0 |
| 3 | -1 | -1 | -1 | 0 |

Output:

```python
-1
```

### Common Incorrect Implementation

```python
curr_sum = 0
max_sum = float("-inf")

for num in nums:
    curr_sum += num

    if curr_sum > 0:
        max_sum = max(max_sum, curr_sum)
    else:
        curr_sum = 0
```

Problem:

The maximum sum is updated only when the current sum
is positive.

This fails for arrays containing only negative numbers
or zeros.

### Correct Order

```python
curr_sum += num

max_sum = max(max_sum, curr_sum)

if curr_sum < 0:
    curr_sum = 0
```

---

### Code — Approach 1

```python
class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        curr_sum = 0
        max_sum = float("-inf")

        for num in nums:
            curr_sum += num

            # Update maximum before resetting
            max_sum = max(max_sum, curr_sum)

            # Discard negative running sum
            if curr_sum < 0:
                curr_sum = 0

        return max_sum
```

**Time Complexity:** O(n)

**Space Complexity:** O(1)

---

### Optimal Approach 2 — Standard Kadane's Recurrence

Instead of explicitly resetting the running sum, we can
compare the current element with the extended subarray.

### Formula

```python
curr_sum = max(num, curr_sum + num)

max_sum = max(max_sum, curr_sum)
```

### Approach

1. Initialize both current and maximum sums with the first element.
2. Traverse the array starting from index one.
3. Compare starting fresh with extending the previous subarray.
4. Store the better result as the current sum.
5. Update the global maximum.

### Dry Run

```python
nums = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
```

| Index | Num | Start Fresh | Continue | Current Sum | Maximum Sum |
|-------|-----|-------------|----------|-------------|-------------|
| 0 | -2 | -2 | — | -2 | -2 |
| 1 | 1 | 1 | -1 | 1 | 1 |
| 2 | -3 | -3 | -2 | -2 | 1 |
| 3 | 4 | 4 | 2 | 4 | 4 |
| 4 | -1 | -1 | 3 | 3 | 4 |
| 5 | 2 | 2 | 5 | 5 | 5 |
| 6 | 1 | 1 | 6 | 6 | 6 |
| 7 | -5 | -5 | 1 | 1 | 6 |
| 8 | 4 | 4 | 5 | 5 | 6 |

Output:

```python
6
```

### Code — Approach 2

```python
class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        curr_sum = max_sum = nums[0]

        for i in range(1, len(nums)):
            num = nums[i]

            # Extend previous subarray or start fresh
            curr_sum = max(num, curr_sum + num)

            # Update global maximum
            max_sum = max(max_sum, curr_sum)

        return max_sum
```

**Time Complexity:** O(n)

**Space Complexity:** O(1)

---

### Comparison of Both Approaches

| Feature | Reset Technique | Standard Recurrence |
|---------|-----------------|---------------------|
| Initialization | `0` and `-inf` | First element |
| Traversal | Start at index 0 | Start at index 1 |
| Reset | Explicit | Automatic |
| Negative Handling | Reset after updating | Compare both candidates |
| Time Complexity | O(n) | O(n) |
| Space Complexity | O(1) | O(1) |
| Dynamic Programming Interpretation | Implicit | Direct |

### Key Takeaways

- Use Kadane's Algorithm for maximum contiguous subarray sum.
- Maintain a running sum and a global maximum.
- Negative running sums hurt future subarrays.
- A negative element does not necessarily require resetting.
- Update the global maximum before resetting.
- Initialize correctly to handle all-negative arrays.
- The current maximum and global maximum serve different purposes.
- Both implementations are optimal.

### Memory Trick

```text
ADD → UPDATE → RESET
```

Alternative:

```text
EXTEND OR RESTART → UPDATE MAXIMUM
```

---

## Problem 2 — LC 152: Maximum Product Subarray

[LeetCode Problem](https://leetcode.com/problems/maximum-product-subarray/)

**Difficulty:** Medium

**Pattern:** Prefix and Suffix Product / Modified Kadane's Algorithm

### Problem

Given an integer array `nums`, find the contiguous nonempty
subarray that has the largest product and return its product.

### Example 1

```python
nums = [2, 3, -2, 4]

# Output: 6
```

Maximum product subarray:

```python
[2, 3]

# 2 * 3 = 6
```

### Example 2

```python
nums = [-2, 0, -1]

# Output: 0
```

The elements -2 and -1 cannot form a valid subarray
without including zero.

### Example 3

```python
nums = [-2, 3, -4]

# Output: 24
```

```text
-2 × 3 × -4 = 24
```

### Example 4

```python
nums = [-2]

# Output: -2
```

---

### Brute Force

1. Iterate through every possible starting index.
2. Initialize the current product to one.
3. Expand the subarray using another loop.
4. Multiply each element into the current product.
5. Update the maximum product for every possible subarray.

```python
def maxProduct(nums):
    max_product = float("-inf")

    for i in range(len(nums)):
        curr_product = 1

        for j in range(i, len(nums)):
            curr_product *= nums[j]

            max_product = max(max_product, curr_product)

    return max_product
```

### Brute Force Dry Run

```python
nums = [-2, 3, -4]
```

| Start | End | Subarray | Product | Maximum Product |
|-------|-----|----------|---------|-----------------|
| 0 | 0 | `[-2]` | -2 | -2 |
| 0 | 1 | `[-2, 3]` | -6 | -2 |
| 0 | 2 | `[-2, 3, -4]` | 24 | 24 |
| 1 | 1 | `[3]` | 3 | 24 |
| 1 | 2 | `[3, -4]` | -12 | 24 |
| 2 | 2 | `[-4]` | -4 | 24 |

Output:

```python
24
```

**Time Complexity:** O(n²)

**Space Complexity:** O(1)

### Bottleneck

We repeatedly calculate products for overlapping subarrays
across different starting positions.

### Why Standard Kadane's Algorithm Cannot Be Applied Directly

In maximum sum problems, a negative running sum can be
discarded safely.

However, multiplication behaves differently.

```python
nums = [-2, 3, -4]
```

| Expression | Result |
|------------|--------|
| `-2 × 3` | -6 |
| `3 × -4` | -12 |
| `-2 × 3 × -4` | 24 |

A negative product may become the largest positive product
after multiplication by another negative number.

Therefore, immediately discarding negative products
can eliminate the optimal solution.

---

### Optimal Approach 1 — Prefix and Suffix Product

### Core Intuition

Traverse the array simultaneously from the left and right.

The prefix traversal considers products starting from
the beginning of each nonzero segment.

The suffix traversal considers products ending at the
end of each nonzero segment.

Together, these traversals handle both possible boundaries
for removing an unwanted negative factor.

### Approach

1. Initialize prefix and suffix products to one.
2. Initialize the maximum product to negative infinity.
3. Traverse the array from both directions simultaneously.
4. Reset a running product to one if its previous value was zero.
5. Multiply the appropriate elements and update the global maximum.

---

### Mathematical Intuition

#### Case 1 — All Positive Numbers

```python
nums = [2, 3, 4]
```

```text
2 × 3 × 4 = 24
```

Since every integer is positive and at least one,
the entire array produces a maximum product.

```python
# Output: 24
```

#### Case 2 — Even Number of Negative Elements

```python
nums = [-2, 3, -4]
```

```text
Negative × Negative = Positive
```

```python
-2 * 3 * -4

# 24
```

The entire nonzero segment produces a positive product.

#### Case 3 — Odd Number of Negative Elements

```python
nums = [-2, 3, -4, 5, -6]
```

Number of negative elements:

```python
3
```

Entire product:

```python
-2 * 3 * -4 * 5 * -6

# -720
```

To obtain a positive product, we need to remove an odd
number of negative factors.

The best candidates can be obtained by excluding:

- The prefix through the first negative.
- The suffix beginning at the last negative.

##### Remove the First Negative Boundary

```python
[3, -4, 5, -6]

# 360
```

##### Remove the Last Negative Boundary

```python
[-2, 3, -4, 5]

# 120
```

Maximum:

```python
max(360, 120)

# 360
```

#### Case 4 — Zero Elements

```python
nums = [2, 3, 0, -2, -4]
```

A zero separates the array into independent nonzero segments.

```python
[2, 3]     # Product = 6

[0]        # Product = 0

[-2, -4]   # Product = 8
```

Output:

```python
8
```

A zero must also be considered as a valid answer.

---

### Why Does This Approach Work?

For a nonzero integer segment:

- Every element has absolute value greater than or equal to one.
- Extending a product cannot reduce its absolute magnitude.
- An even number of negative elements produces a positive product.
- An odd number of negative elements produces a negative product.

If the segment has an even number of negatives, its entire
product is an optimal positive candidate.

If the segment has an odd number of negatives, any positive
subarray must exclude at least the first negative or the
last negative, along with any elements required by contiguity.

The longest valid prefix or suffix in each direction has
an absolute product at least as large as any positive
subarray contained within it.

Single negative elements and zeros are also considered
during traversal.

---

### Dry Run 1 — Standard Example

```python
nums = [2, 3, -2, 4]

prefix = 1
suffix = 1
max_product = float("-inf")

n = 4
```

| i | Left Value | Right Value | Prefix | Suffix | Maximum Product |
|---|------------|-------------|--------|--------|-----------------|
| 0 | 2 | 4 | 2 | 4 | 4 |
| 1 | 3 | -2 | 6 | -8 | 6 |
| 2 | -2 | 3 | -12 | -24 | 6 |
| 3 | 4 | 2 | -48 | -48 | 6 |

### Index 0

```python
prefix = 1 * 2

# 2

suffix = 1 * 4

# 4

max_product = max(float("-inf"), 2, 4)

# 4
```

### Index 1

```python
prefix = 2 * 3

# 6

suffix = 4 * -2

# -8

max_product = max(4, 6, -8)

# 6
```

### Index 2

```python
prefix = 6 * -2

# -12

suffix = -8 * 3

# -24

max_product = max(6, -12, -24)

# 6
```

### Index 3

```python
prefix = -12 * 4

# -48

suffix = -24 * 2

# -48

max_product = max(6, -48, -48)

# 6
```

Maximum product subarray:

```python
[2, 3]
```

Output:

```python
6
```

---

### Dry Run 2 — Even Number of Negative Elements

```python
nums = [-2, 3, -4]
```

| i | Left Value | Right Value | Prefix | Suffix | Maximum Product |
|---|------------|-------------|--------|--------|-----------------|
| 0 | -2 | -4 | -2 | -4 | -2 |
| 1 | 3 | 3 | -6 | -12 | -2 |
| 2 | -4 | -2 | 24 | 24 | 24 |

Output:

```python
24
```

---

### Dry Run 3 — Odd Number of Negative Elements

```python
nums = [-2, 3, -4, 5, -6]
```

| i | Left Value | Right Value | Prefix | Suffix | Maximum Product |
|---|------------|-------------|--------|--------|-----------------|
| 0 | -2 | -6 | -2 | -6 | -2 |
| 1 | 3 | 5 | -6 | -30 | -2 |
| 2 | -4 | -4 | 24 | 120 | 120 |
| 3 | 5 | 3 | 120 | 360 | 360 |
| 4 | -6 | -2 | -720 | -720 | 360 |

Maximum product subarray:

```python
[3, -4, 5, -6]
```

Output:

```python
360
```

Notice that the maximum product is discovered through
the suffix traversal.

A prefix-only traversal would return 120.

---

### Dry Run 4 — Zero in the Array

```python
nums = [-2, 0, -1]
```

| i | Left Value | Right Value | Prefix | Suffix | Maximum Product |
|---|------------|-------------|--------|--------|-----------------|
| 0 | -2 | -1 | -2 | -1 | -1 |
| 1 | 0 | 0 | 0 | 0 | 0 |
| 2 | -1 | -2 | -1 | -2 | 0 |

At index 1, both products become zero.

Before processing index 2:

```python
prefix = 1

suffix = 1
```

The maximum product remains zero.

Output:

```python
0
```

---

### Dry Run 5 — Multiple Zeros

```python
nums = [0, -2, -3, 0, 4, -1]
```

| i | Left Value | Right Value | Prefix | Suffix | Maximum Product |
|---|------------|-------------|--------|--------|-----------------|
| 0 | 0 | -1 | 0 | -1 | 0 |
| 1 | -2 | 4 | -2 | -4 | 0 |
| 2 | -3 | 0 | 6 | 0 | 6 |
| 3 | 0 | -3 | 0 | -3 | 6 |
| 4 | 4 | -2 | 4 | 6 | 6 |
| 5 | -1 | 0 | -4 | 0 | 6 |

Output:

```python
6
```

---

### Why Reset Before Multiplication?

Correct:

```python
if prefix == 0:
    prefix = 1

prefix *= nums[i]

max_product = max(max_product, prefix)
```

This allows zero to be considered as a candidate during
the iteration in which it appears.

Incorrect:

```python
prefix *= nums[i]

if prefix == 0:
    prefix = 1

max_product = max(max_product, prefix)
```

Consider:

```python
nums = [0]
```

The incorrect implementation would return one instead
of zero.

---

### Code — Approach 1

```python
class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        prefix = suffix = 1
        max_product = float("-inf")
        n = len(nums)

        for i in range(n):
            # Restart after encountering zero
            if prefix == 0:
                prefix = 1

            if suffix == 0:
                suffix = 1

            # Calculate products from both directions
            prefix *= nums[i]
            suffix *= nums[n - 1 - i]

            # Update the global maximum
            max_product = max(max_product, prefix, suffix)

        return max_product
```

**Time Complexity:** O(n)

**Space Complexity:** O(1)

### Key Takeaways — Approach 1

- Never discard negative products immediately.
- A negative product can become positive later.
- Traverse from both directions.
- Zero separates independent nonzero segments.
- Reset products to one after encountering zero.
- Record zero as a candidate before restarting.
- Initialize the maximum product to negative infinity.
- This technique relies on the integer input constraint.

---

### Optimal Approach 2 — Modified Kadane's Algorithm

### Core Intuition

At every index, maintain both the maximum and minimum
products of nonempty subarrays ending at that position.

A positive number preserves the ordering of products.

A negative number reverses the ordering of products.

A zero makes every product ending at that position equal
to zero.

### Why Do We Need Both Maximum and Minimum Products?

Consider:

```python
nums = [-2, 3, -4]
```

At index 1, the possible subarrays ending at 3 are:

| Subarray | Product |
|----------|---------|
| `[3]` | 3 |
| `[-2, 3]` | -6 |

Therefore:

```python
curr_max = 3

curr_min = -6
```

Now we encounter -4.

| Choice | Calculation | Result |
|--------|-------------|--------|
| Start fresh | -4 | -4 |
| Extend previous maximum | 3 × -4 | -12 |
| Extend previous minimum | -6 × -4 | 24 |

The previous minimum produces the new maximum product.

If we only maintained the maximum product, we would
miss the correct answer.

---

### Approach

1. Initialize the current maximum, current minimum and
   global maximum with the first element.
2. Traverse the array starting from index one.
3. Preserve the previous maximum and minimum products.
4. Calculate the new maximum and minimum using all three candidates.
5. Update the global maximum using the current maximum.

### Mathematical Formula

```text
Current Maximum =
    Maximum of:
        Current Element
        Previous Maximum × Current Element
        Previous Minimum × Current Element

Current Minimum =
    Minimum of:
        Current Element
        Previous Maximum × Current Element
        Previous Minimum × Current Element
```

```python
curr_max = max(num, prev_max * num, prev_min * num)

curr_min = min(num, prev_max * num, prev_min * num)

max_product = max(max_product, curr_max)
```

### Why Are Three Candidates Sufficient?

Every nonempty contiguous subarray ending at the current
index must either:

- Start at the current index.
- Extend a subarray ending at the previous index.

For a positive current element, the previous maximum
produces the largest extended product.

For a negative current element, the previous minimum
produces the largest extended product.

For zero, all extended products become zero.

Therefore, tracking the previous maximum and minimum is
sufficient to calculate both new extremes.

---

### Dry Run 1 — Standard Example

```python
nums = [2, 3, -2, 4]

curr_max = 2
curr_min = 2
max_product = 2
```

| Index | Num | Start Fresh | Prev Max × Num | Prev Min × Num | Curr Max | Curr Min | Global Max |
|-------|-----|-------------|----------------|----------------|----------|----------|------------|
| 0 | 2 | 2 | — | — | 2 | 2 | 2 |
| 1 | 3 | 3 | 6 | 6 | 6 | 3 | 6 |
| 2 | -2 | -2 | -12 | -6 | -2 | -12 | 6 |
| 3 | 4 | 4 | -8 | -48 | 4 | -48 | 6 |

Output:

```python
6
```

### Index 1

```python
num = 3

prev_max = 2
prev_min = 2
```

```python
curr_max = max(3, 2 * 3, 2 * 3)

# max(3, 6, 6) = 6
```

```python
curr_min = min(3, 2 * 3, 2 * 3)

# min(3, 6, 6) = 3
```

```python
max_product = max(2, 6)

# 6
```

### Index 2

```python
num = -2

prev_max = 6
prev_min = 3
```

```python
curr_max = max(-2, 6 * -2, 3 * -2)

# max(-2, -12, -6) = -2
```

```python
curr_min = min(-2, 6 * -2, 3 * -2)

# min(-2, -12, -6) = -12
```

```python
max_product = max(6, -2)

# 6
```

### Index 3

```python
num = 4

prev_max = -2
prev_min = -12
```

```python
curr_max = max(4, -2 * 4, -12 * 4)

# max(4, -8, -48) = 4
```

```python
curr_min = min(4, -2 * 4, -12 * 4)

# min(4, -8, -48) = -48
```

```python
max_product = max(6, 4)

# 6
```

---

### Dry Run 2 — Negative Product Becomes Maximum

```python
nums = [-2, 3, -4]
```

| Index | Num | Start Fresh | Prev Max × Num | Prev Min × Num | Curr Max | Curr Min | Global Max |
|-------|-----|-------------|----------------|----------------|----------|----------|------------|
| 0 | -2 | -2 | — | — | -2 | -2 | -2 |
| 1 | 3 | 3 | -6 | -6 | 3 | -6 | 3 |
| 2 | -4 | -4 | -12 | 24 | 24 | -12 | 24 |

Output:

```python
24
```

The previous minimum product of -6 becomes the new
maximum product of 24.

---

### Dry Run 3 — Zero Handling

```python
nums = [-2, 0, -1]
```

| Index | Num | Start Fresh | Prev Max × Num | Prev Min × Num | Curr Max | Curr Min | Global Max |
|-------|-----|-------------|----------------|----------------|----------|----------|------------|
| 0 | -2 | -2 | — | — | -2 | -2 | -2 |
| 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2 | -1 | -1 | 0 | 0 | 0 | -1 | 0 |

Output:

```python
0
```

### Why Don't We Need Explicit Zero Handling?

When the current number is zero:

```python
curr_max = max(0, prev_max * 0, prev_min * 0)

# 0

curr_min = min(0, prev_max * 0, prev_min * 0)

# 0
```

At the next position, the current element is independently
considered as a new subarray.

Therefore, restarting is handled automatically.

---

### Importance of Preserving Previous Values

Incorrect implementation:

```python
curr_max = max(num, curr_max * num, curr_min * num)

curr_min = min(num, curr_max * num, curr_min * num)
```

Consider:

```python
nums = [-2, 3, -4, -2]
```

After processing the first two elements:

```python
curr_max = 3
curr_min = -6
```

At element -4:

```python
curr_max = max(-4, -12, 24)

# 24
```

If we use the updated maximum:

```python
curr_min = min(-4, 24 * -4, -6 * -4)

# min(-4, -96, 24)

# -96
```

This is incorrect.

The current element has effectively been multiplied twice.

The correct calculation uses the previous maximum.

```python
curr_min = min(-4, 3 * -4, -6 * -4)

# min(-4, -12, 24)

# -12
```

The incorrect minimum could produce a false maximum of
192 when processing the next -2.

### Correct Implementation

```python
prev_max = curr_max
prev_min = curr_min

curr_max = max(num, prev_max * num, prev_min * num)

curr_min = min(num, prev_max * num, prev_min * num)
```

---

### Code — Approach 2

```python
class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        curr_max = curr_min = max_product = nums[0]

        for i in range(1, len(nums)):
            num = nums[i]

            # Preserve previous maximum and minimum
            prev_max = curr_max
            prev_min = curr_min

            # Calculate both possible extremes
            curr_max = max(num, prev_max * num, prev_min * num)
            curr_min = min(num, prev_max * num, prev_min * num)

            # Update global maximum
            max_product = max(max_product, curr_max)

        return max_product
```

**Time Complexity:** O(n)

**Space Complexity:** O(1)

---

### Alternative Implementation — Swapping Maximum and Minimum

When the current number is negative, multiplying by it
reverses the ordering of the previous maximum and minimum.

We can swap them before multiplication.

```python
class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        curr_max = curr_min = max_product = nums[0]

        for i in range(1, len(nums)):
            num = nums[i]

            # Negative multiplication reverses ordering
            if num < 0:
                curr_max, curr_min = curr_min, curr_max

            curr_max = max(num, curr_max * num)
            curr_min = min(num, curr_min * num)

            max_product = max(max_product, curr_max)

        return max_product
```

**Time Complexity:** O(n)

**Space Complexity:** O(1)

### Key Takeaways — Approach 2

- Maintain both maximum and minimum ending products.
- A negative number can reverse their ordering.
- Always consider starting a new subarray.
- Preserve previous values before calculating new states.
- Zero handling happens automatically.
- Initialize all three variables with the first element.
- Update the global maximum after calculating the current maximum.

---

### Comparison of Both Optimal Approaches

| Feature | Prefix and Suffix Product | Modified Kadane's Algorithm |
|---------|---------------------------|-----------------------------|
| Time Complexity | O(n) | O(n) |
| Space Complexity | O(1) | O(1) |
| Traversal | Both directions | Left to right |
| Main Variables | Prefix and Suffix | Current Maximum and Minimum |
| Zero Handling | Explicit reset | Automatic |
| Negative Handling | Both traversal directions | Track both extremes |
| Initialization | Products = 1 | First element |
| Global Maximum | Negative infinity | First element |
| Integer Arrays | Supported | Supported |
| Arbitrary Fractional Values | Not guaranteed | Supported in exact arithmetic |
| Streaming Input | Requires access to both ends | Supported |
| Dynamic Programming | No explicit DP state | Yes |
| Interview Follow-Ups | Boundary reasoning | State transition reasoning |

### Which Approach Should We Use?

#### Prefix and Suffix Product

Useful when:

- The input contains integers.
- Both ends of the array are accessible.
- We can explain the even and odd negative count properties.
- We want a straightforward bidirectional traversal.

#### Modified Kadane's Algorithm

Useful when:

- We need a single-direction solution.
- Input arrives as a stream.
- We need to explain dynamic programming transitions.
- The problem may contain fractional values.
- The interviewer asks for additional optimization states.

### Memory Trick

```text
SUM

Negative running sum → Discard it.

PRODUCT

Negative running product → Preserve it.

ZERO

Prefix/Suffix → Record and restart.

Modified Kadane's → Handled automatically.
```

---

# 7. Important Python Tricks

```python
# Initialize maximum with negative infinity
max_sum = float("-inf")

# Initialize minimum with positive infinity
min_sum = float("inf")

# Initialize multiple variables
curr_sum = max_sum = nums[0]

# Initialize running products
prefix = suffix = 1

# Standard Kadane's recurrence
curr_sum = max(num, curr_sum + num)

# Update global maximum
max_sum = max(max_sum, curr_sum)

# Minimum Kadane's recurrence
curr_min = min(num, curr_min + num)

# Update global minimum
min_sum = min(min_sum, curr_min)

# Add current element
curr_sum += num

# Reset negative running sum
if curr_sum < 0:
    curr_sum = 0

# Reset positive running sum for minimum Kadane's
if curr_sum > 0:
    curr_sum = 0

# Preserve previous maximum and minimum
prev_max = curr_max
prev_min = curr_min

# Calculate maximum ending product
curr_max = max(num, prev_max * num, prev_min * num)

# Calculate minimum ending product
curr_min = min(num, prev_max * num, prev_min * num)

# Simultaneous assignment
curr_max, curr_min = (
    max(num, curr_max * num, curr_min * num),
    min(num, curr_max * num, curr_min * num)
)

# Swap maximum and minimum for negative multiplication
if num < 0:
    curr_max, curr_min = curr_min, curr_max

# Access corresponding element from the right
right_num = nums[n - 1 - i]

# Alternative negative indexing
right_num = nums[-i - 1]

# Reset zero product before the next multiplication
if prefix == 0:
    prefix = 1

# Calculate prefix and suffix products
prefix *= nums[i]
suffix *= nums[n - 1 - i]

# Maximum among multiple candidates
max_product = max(max_product, prefix, suffix)

# Minimum among multiple candidates
min_product = min(num, prev_max * num, prev_min * num)

# Track candidate starting index
temp_start = i + 1

# Extract maximum subarray
subarray = nums[start:end + 1]

# Maximum subarray length from boundaries
length = end - start + 1

# Circular sum candidate
circular_sum = total_sum - min_sum

# Maximum absolute subarray sum
result = max(abs(max_sum), abs(min_sum))

# Iterate from second element without creating a slice
for i in range(1, len(nums)):
    num = nums[i]

# Calculate consecutive difference
difference = nums[i] - nums[i - 1]
```

---

# 8. Common Mistakes

| Mistake | Why It Fails | Correct Approach |
|---------|--------------|------------------|
| Initializing maximum sum to zero | Fails for all-negative arrays | Initialize with first element or negative infinity |
| Resetting before updating maximum | Can incorrectly allow an empty subarray | Update maximum before resetting |
| Updating maximum only for positive sums | Misses negative and zero answers | Update for every element |
| Resetting for every negative element | Loses useful positive accumulated sums | Reset only negative running sums |
| Returning the final running sum | Best subarray may have ended earlier | Return global maximum |
| Confusing local and global maximum | Loses the best historical result | Maintain separate variables |
| Starting from index zero after initializing with first element | Processes first element twice | Start from index one |
| Initializing product with zero | Every multiplication remains zero | Initialize running product with one |
| Initializing maximum product to one | Can return an invalid empty product | Use first element or negative infinity |
| Discarding negative products | Misses future positive products | Preserve negative products |
| Tracking only maximum product | Previous minimum may become maximum | Maintain maximum and minimum |
| Updating maximum before calculating minimum without saving state | Reuses the current element incorrectly | Preserve previous values |
| Forgetting to reset zero products | Future prefix or suffix products remain zero | Restart before next multiplication |
| Resetting zero before recording it | Misses zero as a valid answer | Consider zero before restarting |
| Using only prefix traversal for LC 152 | Can miss a better suffix | Traverse both directions |
| Incorrect reverse index | Can cause wrong traversal or IndexError | Use `n - 1 - i` |
| Using prefix/suffix products with arbitrary fractions | Magnitude property may fail | Use Modified Kadane's |
| Forgetting circular all-negative case | Returns an invalid empty segment | Return standard maximum when negative |
| Using `nums[1:]` while claiming constant space | Creates an additional list | Use index-based traversal |
| Applying standard Kadane's to a fixed-size problem | Does not enforce window length | Use Fixed Sliding Window |

---

# 9. Edge Cases Checklist

## Maximum Subarray Sum

- [x] Single positive element
- [x] Single negative element
- [x] Single zero
- [x] All positive numbers
- [x] All negative numbers
- [x] All zeros
- [x] Mixed positive and negative numbers
- [x] Maximum subarray starts at index zero
- [x] Maximum subarray ends at the last index
- [x] Entire array produces maximum sum
- [x] Maximum subarray is a single element
- [x] Negative element inside optimal subarray
- [x] Multiple subarrays with the same maximum sum
- [x] Running sum becomes exactly zero
- [x] Global maximum occurs before the final index

## Maximum Product Subarray

- [x] Single positive element
- [x] Single negative element
- [x] Single zero
- [x] All positive numbers
- [x] All negative numbers
- [x] Even number of negative elements
- [x] Odd number of negative elements
- [x] Zero at the beginning
- [x] Zero at the end
- [x] Zero between negative elements
- [x] Multiple consecutive zeros
- [x] Maximum product discovered through prefix traversal
- [x] Maximum product discovered through suffix traversal
- [x] Previous minimum becomes the current maximum
- [x] Previous maximum becomes the current minimum
- [x] Entire array produces the maximum product
- [x] Maximum product is zero

## Circular Subarray

- [ ] Maximum subarray wraps around
- [ ] Maximum subarray does not wrap around
- [ ] All elements are negative
- [ ] Minimum subarray covers the entire array
- [ ] Single element circular array

### Important Test Cases — LC 53

| Input | Expected Output | Reason |
|-------|-----------------|--------|
| `[1]` | 1 | Single positive element |
| `[-5]` | -5 | Single negative element |
| `[0]` | 0 | Single zero |
| `[-3,-2,-5,-1]` | -1 | All negative |
| `[1,2,3,4]` | 10 | Entire array |
| `[0,0,0]` | 0 | All zeros |
| `[4,-1,2,1]` | 6 | Negative element inside solution |
| `[-2,1,-3,4,-1,2,1,-5,4]` | 6 | Standard example |
| `[5,-3,-4,6,-2,3]` | 7 | Restart required |
| `[5,4,-1,7,8]` | 23 | Entire array remains optimal |
| `[-2,0,-1]` | 0 | Zero is maximum |
| `[10,-20,3,4]` | 10 | Global maximum occurs early |

### Important Test Cases — LC 152

| Input | Expected Output | Reason |
|-------|-----------------|--------|
| `[2]` | 2 | Single positive element |
| `[-2]` | -2 | Single negative element |
| `[0]` | 0 | Single zero |
| `[2,3,-2,4]` | 6 | Standard example |
| `[-2,3,-4]` | 24 | Two negatives |
| `[-2,0,-1]` | 0 | Zero separates negatives |
| `[-2,-3,-4]` | 12 | Odd negative count |
| `[-2,-3,-4,-5]` | 120 | Even negative count |
| `[0,0,0]` | 0 | All zeros |
| `[2,3,0,-2,-4]` | 8 | Independent segments |
| `[-2,3,-4,5,-6]` | 360 | Suffix produces answer |
| `[0,-2,-3,0,4,-1]` | 6 | Multiple zeros |
| `[-1,-1,-1]` | 1 | Negative unit values |
| `[-2,3,-4,-2]` | 24 | Previous state preservation |

---

# 10. Complexity Cheat Sheet

| Problem / Technique | Brute Force Time | Optimal Time | Optimal Space |
|---------------------|------------------|--------------|---------------|
| LC 53 — Maximum Subarray | O(n²) | O(n) | O(1) |
| LC 152 — Prefix and Suffix Product | O(n²) | O(n) | O(1) |
| LC 152 — Modified Kadane's | O(n²) | O(n) | O(1) |
| Minimum Subarray Sum | O(n²) | O(n) | O(1) |
| Subarray Boundary Tracking | O(n²) | O(n) | O(1) |
| LC 918 — Circular Maximum Sum | O(n²) | O(n) | O(1) |
| LC 1749 — Maximum Absolute Sum | O(n²) | O(n) | O(1) |
| LC 121 — Stock Profit | O(n²) | O(n) | O(1) |
| LC 1186 — Maximum Sum with One Deletion | O(n²) with incremental state | O(n) | O(1) |

Complexities assume constant-time arithmetic on values
within the problem's numerical bounds.

### Important Python Operation Complexities

| Operation | Time Complexity | Additional Space |
|-----------|-----------------|------------------|
| Integer addition on bounded values | O(1) | O(1) |
| Integer multiplication on bounded values | O(1) | O(1) |
| `max(a, b)` | O(1) | O(1) |
| `max(a, b, c)` | O(1) | O(1) |
| `min(a, b, c)` | O(1) | O(1) |
| `abs(num)` on bounded values | O(1) | O(1) |
| Array indexing | O(1) | O(1) |
| Variable swapping | O(1) | O(1) |
| Single traversal | O(n) | O(1) with fixed state |
| Bidirectional traversal in one loop | O(n) | O(1) |
| `sum(nums)` | O(n) | O(1) |
| `max(nums)` | O(n) | O(1) |
| `nums[1:]` | O(n) | O(n) |
| `nums[::-1]` | O(n) | O(n) |
| `nums[start:end + 1]` | O(k) | O(k) |

### Why Is Prefix and Suffix Product O(n)?

```python
for i in range(n):
    prefix *= nums[i]
    suffix *= nums[n - 1 - i]
```

Each iteration performs two product calculations.

```text
Total Operations = 2n

O(2n) = O(n)
```

Processing both directions does not create a nested loop.

### Why Is Kadane's Algorithm O(1) Space?

Standard Kadane's maintains:

```python
curr_sum
max_sum
```

Modified Kadane's maintains:

```python
curr_max
curr_min
prev_max
prev_min
max_product
```

Prefix and Suffix Product maintains:

```python
prefix
suffix
max_product
```

The number of variables remains constant regardless
of the input size.

---

# 11. Formula Revision Cheat Sheet

| Concept | Formula |
|---------|---------|
| Maximum Ending Sum | `curr_sum = max(num, curr_sum + num)` |
| Global Maximum Sum | `max_sum = max(max_sum, curr_sum)` |
| Minimum Ending Sum | `curr_min = min(num, curr_min + num)` |
| Global Minimum Sum | `min_sum = min(min_sum, curr_min)` |
| Reset Negative Sum | `if curr_sum < 0: curr_sum = 0` |
| Reset Positive Sum | `if curr_sum > 0: curr_sum = 0` |
| Maximum Ending Product | `max(num, prev_max * num, prev_min * num)` |
| Minimum Ending Product | `min(num, prev_max * num, prev_min * num)` |
| Global Maximum Product | `max(max_product, curr_max)` |
| Prefix Product | `prefix *= nums[i]` |
| Suffix Product | `suffix *= nums[n - 1 - i]` |
| Reverse Index | `n - 1 - i` |
| Reset Zero Product | `if prefix == 0: prefix = 1` |
| Prefix/Suffix Maximum | `max(max_product, prefix, suffix)` |
| Circular Sum Candidate | `total_sum - min_sum` |
| Circular Maximum | `max(max_sum, total_sum - min_sum)` after edge check |
| Maximum Absolute Sum | `max(abs(max_sum), abs(min_sum))` |
| Subarray Length | `end - start + 1` |
| Candidate Starting Position | `i + 1` after reset |
| Consecutive Difference | `nums[i] - nums[i - 1]` |
| Negative Infinity | `float("-inf")` |
| Positive Infinity | `float("inf")` |
| Additive Identity | `0` |
| Multiplicative Identity | `1` |

---

## Dynamic Programming Interpretation

Kadane's Algorithm is a space-optimized form of dynamic
programming.

### Maximum Subarray DP State

```text
dp[i] = Maximum sum of a nonempty subarray ending at index i
```

### Base Case

```python
dp[0] = nums[0]
```

### Transition

```python
dp[i] = max(nums[i], dp[i - 1] + nums[i])
```

### Final Answer

```python
max(dp)
```

### Dynamic Programming Implementation

```python
def maxSubArray(nums):
    n = len(nums)

    dp = [0] * n

    dp[0] = nums[0]

    for i in range(1, n):
        dp[i] = max(nums[i], dp[i - 1] + nums[i])

    return max(dp)
```

Time Complexity: O(n)

Space Complexity: O(n)

### Space Optimization

Each state depends only on the previous state.

Therefore, we can replace the entire DP array with a
single variable.

```python
curr_sum = max(num, curr_sum + num)
```

Maintain another variable for the global answer.

```python
max_sum = max(max_sum, curr_sum)
```

Time Complexity: O(n)

Space Complexity: O(1)

---

## Maximum Product DP State

```text
max_dp[i] = Maximum product ending at index i

min_dp[i] = Minimum product ending at index i
```

### Transition

```python
max_dp[i] = max(
    nums[i],
    max_dp[i - 1] * nums[i],
    min_dp[i - 1] * nums[i]
)
```

```python
min_dp[i] = min(
    nums[i],
    max_dp[i - 1] * nums[i],
    min_dp[i - 1] * nums[i]
)
```

Since both states depend only on the previous index,
we can optimize the space to O(1).

### DP State Comparison

| Problem | Required Ending States |
|---------|------------------------|
| Maximum Subarray Sum | Current maximum sum |
| Minimum Subarray Sum | Current minimum sum |
| Maximum Product Subarray | Current maximum and minimum products |
| Maximum Circular Subarray | Current maximum and minimum sums |
| Maximum Absolute Subarray Sum | Current maximum and minimum sums |
| Maximum Sum with One Deletion | With deletion and without deletion |

---

# 12. Interview Follow-Up Questions

## Kadane's Algorithm Fundamentals

### Why do we use Kadane's Algorithm?

To find an optimal contiguous subarray sum in linear time
by maintaining the best subarray ending at each position.

### Is Kadane's Algorithm Greedy or Dynamic Programming?

Kadane's Algorithm can be understood as a space-optimized
dynamic programming solution.

It also has a greedy interpretation because it discards
negative contributions that cannot improve future sums.

### What is the difference between local and global maximum?

The local maximum represents the best nonempty subarray
ending at the current index.

The global maximum represents the best subarray found
anywhere during traversal.

### Why don't we need to store previous subarrays?

For the standard maximum sum objective, only the best sum
ending at the previous index can improve the next ending sum.

All smaller ending sums are dominated.

### Why does Kadane's Algorithm work in O(n)?

Every element is processed once, and each iteration
performs a constant number of comparisons and arithmetic
operations.

### Can Kadane's Algorithm handle negative numbers?

Yes. Handling negative cumulative contributions is one of
the main reasons the algorithm is useful.

### Can Kadane's Algorithm handle an empty array?

The standard implementation assumes a nonempty array.

If empty inputs are allowed, clarify the expected behavior
before choosing the initialization.

---

## LC 53 — Maximum Subarray

### Why reset when the running sum becomes negative?

A negative running sum decreases the value of every future
subarray that extends it.

Starting fresh produces a better result.

### Why don't we reset whenever an element is negative?

A negative element can still be part of an optimal subarray
when the accumulated sum remains beneficial.

Example:

```python
[4, -1, 2, 1]

# Maximum Sum = 6
```

### Why update the global maximum before resetting?

To ensure negative values are considered valid answers
when every array element is negative.

### Why initialize the maximum sum with negative infinity?

It ensures that every valid nonempty subarray sum,
including a negative number, can replace the initial value.

### Can we initialize both variables with the first element?

Yes.

```python
curr_sum = max_sum = nums[0]
```

Start traversal from index one and use the standard
extend-or-restart recurrence.

### What happens if the running sum equals zero?

Extending a zero-sum prefix and restarting at the next
element produce the same future sum.

Either choice is valid when only the maximum sum matters.

The choice can affect which subarray boundaries are returned
when multiple optimal answers exist.

### Why can't we return the final current sum?

The optimal subarray may end before the final array element.

Example:

```python
nums = [5, 4, -20, 2]
```

```text
Maximum Sum = 9

Final Running Sum = 2
```

The global maximum must be tracked independently.

### What happens when all elements are negative?

The maximum subarray consists of a single element with
the largest numerical value.

```python
nums = [-5, -2, -8]

# Output: -2
```

### How would you return the actual maximum subarray?

Maintain:

- A candidate starting index.
- The best starting index.
- The best ending index.

Update the best boundaries whenever a new maximum is found.

### How would you return the shortest subarray among equal maximum sums?

Restart after a zero running sum when appropriate and
compare candidate lengths whenever the sum equals the
global maximum.

### How would you return the longest subarray among equal maximum sums?

Preserve zero running sums and compare candidate lengths
whenever the sum equals the global maximum.

### Can this problem be solved using Prefix Sum?

Yes.

The maximum subarray sum equals the current prefix sum
minus the smallest earlier prefix sum.

```python
prefix_sum = 0
min_prefix = 0
max_sum = float("-inf")

for num in nums:
    prefix_sum += num

    max_sum = max(max_sum, prefix_sum - min_prefix)

    min_prefix = min(min_prefix, prefix_sum)

return max_sum
```

Time Complexity: O(n)

Space Complexity: O(1)

### Why update maximum before minimum prefix?

The current prefix must be compared against an earlier
prefix to guarantee a nonempty subarray.

### Can this problem be solved using Divide and Conquer?

Yes.

The maximum subarray lies in one of three locations:

1. Entirely inside the left half.
2. Entirely inside the right half.
3. Crossing the midpoint.

A standard divide-and-conquer solution takes O(n log n)
time and O(log n) recursion space.

Kadane's Algorithm achieves O(n) time and O(1) space.

---

## LC 152 — Maximum Product Subarray

### Why can't we directly apply standard Kadane's Algorithm?

Multiplication by a negative number can turn a minimum
product into a maximum product.

Discarding negative products can eliminate the optimal answer.

### Why do we maintain both maximum and minimum products?

The maximum product helps when the current number is positive.

The minimum product can become the maximum when multiplied
by a negative number.

### Why are there three candidates?

Every subarray ending at the current position either starts
fresh or extends a previous subarray.

The maximum and minimum previous ending products cover
both possible extremes after multiplication.

### Why preserve previous maximum and minimum values?

The new maximum and minimum must both be calculated using
the states from the previous index.

Using an already updated value can incorrectly include
the current element more than once.

### Why does swapping work for negative numbers?

Multiplying by a negative number reverses numerical ordering.

```text
5 > -3

After multiplying by -2:

-10 < 6
```

Therefore, the previous minimum becomes the better candidate
for the new maximum.

### Why does Modified Kadane's handle zero automatically?

Multiplication by zero resets both ending products to zero.

The next iteration considers the current element as an
independent candidate, allowing a new subarray to begin.

### Why initialize prefix and suffix products to one?

One is the multiplicative identity.

It allows the next element to retain its original value
when beginning a new segment.

### Why do we reset only when the product becomes zero?

Zero prevents future multiplication from recovering a
nonzero product.

A negative product can still become positive later.

### Why traverse from both directions?

An optimal positive product in an integer segment with an
odd number of negatives can require excluding either the
first negative boundary or the last negative boundary.

Both traversal directions cover these possibilities.

### Why can't we use only prefix products?

Consider:

```python
nums = [-2, 3, 4]
```

Prefix products:

```python
[-2, -6, -24]
```

The largest prefix product is -2.

However, the optimal subarray is:

```python
[3, 4]

# Product = 12
```

The suffix traversal discovers this answer.

### Why can't we use only suffix products?

Consider:

```python
nums = [3, 4, -2]
```

Suffix products in traversal order:

```python
[-2, -8, -24]
```

The optimal subarray is:

```python
[3, 4]

# Product = 12
```

The prefix traversal discovers this answer.

### What happens when all elements are negative?

An even number of negative elements produces a positive
product for the entire array.

An odd number of negative elements may require removing
a boundary containing a negative element.

For a single negative element, that element itself is
the answer.

### Can Prefix and Suffix Product handle decimal numbers?

The technique is not guaranteed to work with arbitrary
fractions because multiplying by values between zero and
one can reduce product magnitude.

Modified Kadane's handles this more general case.

### Which approach works for streaming input?

Modified Kadane's Algorithm.

It only needs the current element and previous ending states.

Prefix and suffix traversal requires access to both ends
of the array.

### Can we return the actual maximum product subarray?

Yes.

Maintain starting positions for both the current maximum
and current minimum ending products.

Whenever one candidate becomes the new maximum or minimum,
preserve the corresponding starting position.

Update the global boundaries whenever a new global maximum
is discovered.

---

# 13. Practice Tracker

## Completed Problems

- [x] [LC 53 — Maximum Subarray](https://leetcode.com/problems/maximum-subarray/) — Medium
- [x] [LC 152 — Maximum Product Subarray](https://leetcode.com/problems/maximum-product-subarray/) — Medium

## Approaches Covered

### LC 53 — Maximum Subarray

- [x] Brute Force
- [x] Kadane's Reset Technique
- [x] Standard Kadane's Recurrence
- [x] Dynamic Programming Interpretation
- [x] Prefix Sum Alternative
- [x] Subarray Boundary Tracking
- [x] All-Negative Array Handling

### LC 152 — Maximum Product Subarray

- [x] Brute Force
- [x] Prefix and Suffix Product
- [x] Modified Kadane's Algorithm
- [x] Maximum and Minimum Product Tracking
- [x] Negative Number Swapping Technique
- [x] Zero Handling
- [x] Even and Odd Negative Count Properties

## Additional Problems for Revision

| Problem | Difficulty | Concept |
|---------|------------|---------|
| [LC 918 — Maximum Sum Circular Subarray](https://leetcode.com/problems/maximum-sum-circular-subarray/) | Medium | Maximum + Minimum Kadane's |
| [LC 1749 — Maximum Absolute Sum of Any Subarray](https://leetcode.com/problems/maximum-absolute-sum-of-any-subarray/) | Medium | Maximum + Minimum Ending Sum |
| [LC 1186 — Maximum Subarray Sum with One Deletion](https://leetcode.com/problems/maximum-subarray-sum-with-one-deletion/) | Medium | Multiple DP States |
| [LC 1191 — K-Concatenation Maximum Sum](https://leetcode.com/problems/k-concatenation-maximum-sum/) | Medium | Extended Kadane's |
| [LC 1567 — Maximum Length of Subarray With Positive Product](https://leetcode.com/problems/maximum-length-of-subarray-with-positive-product/) | Medium | Positive and Negative Length Tracking |
| [LC 2272 — Substring With Largest Variance](https://leetcode.com/problems/substring-with-largest-variance/) | Hard | Modified Kadane's with Character Constraints |
| [LC 2321 — Maximum Score Of Spliced Array](https://leetcode.com/problems/maximum-score-of-spliced-array/) | Hard | Kadane's on Difference Arrays |
| [LC 363 — Max Sum of Rectangle No Larger Than K](https://leetcode.com/problems/max-sum-of-rectangle-no-larger-than-k/) | Hard | 2D Compression + Ordered Prefix Sums |
| [LC 689 — Maximum Sum of 3 Non-Overlapping Subarrays](https://leetcode.com/problems/maximum-sum-of-3-non-overlapping-subarrays/) | Hard | Fixed Windows + Dynamic Programming |

---

# 14. Final Revision Before Interview

## Pattern Recognition Checklist

Before writing code, ask yourself:

- [ ] Does the problem involve a contiguous subarray?
- [ ] Am I trying to maximize or minimize a value?
- [ ] Is the subarray length unrestricted?
- [ ] Can I extend the previous subarray?
- [ ] Can I start fresh from the current element?
- [ ] Does the problem involve addition or multiplication?
- [ ] Can a negative running value help later?
- [ ] Do I need both maximum and minimum ending states?
- [ ] Can zero appear in the input?
- [ ] Does the problem require a nonempty subarray?
- [ ] Should I initialize with zero, infinity or the first element?
- [ ] Am I updating the global answer before resetting?
- [ ] Do I need to preserve previous state values?
- [ ] Does the problem require actual subarray boundaries?
- [ ] Can I optimize dynamic programming space to O(1)?
- [ ] Have I considered all-negative arrays?
- [ ] Does the array wrap around?
- [ ] Is the input available as a stream?
- [ ] Does the input contain fractional values?

---

## Quick Problem Comparison

| Feature | LC 53 | LC 152 — Approach 1 | LC 152 — Approach 2 |
|---------|-------|---------------------|---------------------|
| Objective | Maximum Sum | Maximum Product | Maximum Product |
| Technique | Standard Kadane's | Prefix and Suffix | Modified Kadane's |
| Operation | Addition | Multiplication | Multiplication |
| Running Variables | Current Sum | Prefix and Suffix | Current Max and Min |
| Negative Running Value | Discard for future extension | Preserve | Preserve extremes |
| Zero Handling | Naturally supported | Explicit restart | Automatic |
| Initial Running Value | 0 or first element | 1 | First element |
| Global Initialization | -∞ or first element | -∞ | First element |
| Traversal | Left to right | Both directions | Left to right |
| HashMap Required | No | No | No |
| Additional Array Required | No | No | No |
| Time Complexity | O(n) | O(n) | O(n) |
| Space Complexity | O(1) | O(1) | O(1) |

---

## Connection with Previous Patterns

| Problem | Pattern | Information Maintained |
|---------|---------|------------------------|
| LC 560 | Prefix Sum + HashMap | Frequency of previous sums |
| LC 974 | Prefix Sum + Modulo | Frequency of remainders |
| LC 525 | Prefix Balance | Earliest index of each balance |
| LC 1094 | Difference Array | Changes at interval boundaries |
| LC 53 | Kadane's Algorithm | Best ending sum |
| LC 152 | Prefix and Suffix Product | Products from both directions |
| LC 152 | Modified Kadane's | Best and worst ending products |

### Important Observation

Different problems require different amounts of historical
information.

For LC 560, we need frequencies of potentially many previous
prefix sums.

For LC 525, we need the earliest index of potentially many
different balances.

For LC 53, only the best previous ending sum is required.

For LC 152, only the maximum and minimum previous ending
products are required in the Modified Kadane's approach.

This explains why Kadane's Algorithm can achieve O(1)
auxiliary space.

---

## How to Explain the Approach in an Interview

### LC 53 — Maximum Subarray

My initial approach would be to generate every possible
contiguous subarray and maintain a running sum for each
starting position.

This would take quadratic time because I would repeatedly
evaluate overlapping subarrays.

However, I noticed that whenever my running sum becomes
negative, carrying it forward can only reduce the sum
of any future continuation.

Therefore, I can maintain a running sum and a global maximum.

For every element, I add it to my running sum, update
the global maximum and reset the running sum whenever
it becomes negative.

I update the maximum before resetting so that the solution
also handles arrays containing only negative numbers.

This gives me O(n) time complexity and O(1) auxiliary space.

---

### LC 53 — Alternative Dynamic Programming Explanation

At every index, I want to calculate the maximum sum of
a nonempty subarray ending exactly at that position.

I have two choices.

I can either start a new subarray using the current element
or extend the best subarray ending at the previous position.

I choose whichever produces the larger sum and update
my global maximum.

Since the current state depends only on the previous
state, I can maintain two variables instead of storing
an entire dynamic programming array.

---

### LC 152 — Prefix and Suffix Product

My initial approach would be to generate every possible
contiguous subarray and calculate its product, which would
take quadratic time.

Unlike the maximum sum problem, I cannot discard a negative
running product because multiplying it by another negative
number can produce a positive result.

I noticed that zero separates the array into independent
nonzero segments.

Within each integer segment, an even number of negative
elements produces a positive product for the entire segment.

If there are an odd number of negative elements, I need
to consider excluding either the first negative boundary
or the last negative boundary.

Therefore, I maintain a prefix product from the left and
a suffix product from the right.

Whenever a product becomes zero, I consider zero as a
candidate and restart that product before processing
the next element.

I update the global maximum using both running products.

This gives me O(n) time complexity and O(1) auxiliary space.

---

### LC 152 — Modified Kadane's Algorithm

My initial observation is that the standard maximum sum
approach cannot be directly applied to multiplication.

A negative product can become the largest positive product
when multiplied by another negative number.

Therefore, at every position, I maintain both the maximum
and minimum products of subarrays ending at that position.

For each new element, I consider three possibilities.

I can start a new subarray using the current element,
extend the previous maximum product or extend the previous
minimum product.

I calculate the new maximum and minimum from those three
candidates and update my global maximum.

I also preserve the previous values before updating either
state to avoid using the current element more than once.

The solution naturally handles zeros and requires only
a constant number of variables.

This gives me O(n) time complexity and O(1) auxiliary space.

---

# 15. Final Memory Tricks

## Trick 1 — Extend or Restart

Whenever you encounter a maximum contiguous sum problem,
ask yourself:

```text
Should I continue the previous subarray?

Or should I start fresh from the current element?
```

```python
curr_sum = max(num, curr_sum + num)
```

---

## Trick 2 — Add, Update, Reset

For standard Kadane's Algorithm using the reset technique:

```python
curr_sum += num

max_sum = max(max_sum, curr_sum)

if curr_sum < 0:
    curr_sum = 0
```

Remember the order:

```text
ADD → UPDATE → RESET
```

---

## Trick 3 — Local vs Global Maximum

```python
curr_sum = max(num, curr_sum + num)

max_sum = max(max_sum, curr_sum)
```

Remember:

```text
Current Maximum → Best ending here.

Global Maximum → Best found anywhere.
```

---

## Trick 4 — Negative Sum vs Negative Product

| Condition | Action |
|-----------|--------|
| Negative running sum | Discard for future extension |
| Negative running product | Preserve |
| Positive running sum | Continue when maximizing |
| Positive running product | Keep as a candidate |
| Zero running product | Consider zero and allow restart |

### Reason

```text
Negative + Positive

May reduce the final sum.

Negative × Negative

Can create the maximum positive product.
```

---

## Trick 5 — Maximum Product Requires Two States

```python
curr_max = max(num, prev_max * num, prev_min * num)

curr_min = min(num, prev_max * num, prev_min * num)
```

Remember:

```text
Positive Number → Previous maximum can help.

Negative Number → Previous minimum can help.

Zero → Allow a fresh start.
```

---

## Trick 6 — Preserve Previous States

```python
prev_max = curr_max
prev_min = curr_min
```

Then calculate:

```python
curr_max = max(num, prev_max * num, prev_min * num)

curr_min = min(num, prev_max * num, prev_min * num)
```

Always calculate both new states using the same previous
iteration's values.

---

## Trick 7 — Prefix and Suffix Product

```python
prefix *= nums[i]

suffix *= nums[n - 1 - i]

max_product = max(max_product, prefix, suffix)
```

Remember:

```text
Even negatives → Entire nonzero segment.

Odd negatives → Consider removing either negative boundary.

Zero → Separate independent segments.
```

---

## Trick 8 — Initialization Rules

| Problem | Initialization |
|---------|----------------|
| Maximum Sum with Reset | `curr_sum = 0` |
| Global Maximum with Reset | `max_sum = float("-inf")` |
| Standard Maximum Kadane's | `curr_sum = max_sum = nums[0]` |
| Standard Minimum Kadane's | `curr_min = min_sum = nums[0]` |
| Prefix Product | `prefix = 1` |
| Suffix Product | `suffix = 1` |
| Modified Kadane's | `curr_max = curr_min = max_product = nums[0]` |

Remember:

```text
Addition → Start with 0.

Multiplication → Start with 1.

Maximum Answer → Start with -∞ or first valid value.

Minimum Answer → Start with +∞ or first valid value.
```

---

## Trick 9 — Maximum vs Minimum Kadane's

### Maximum

```python
curr_max = max(num, curr_max + num)

max_sum = max(max_sum, curr_max)
```

### Minimum

```python
curr_min = min(num, curr_min + num)

min_sum = min(min_sum, curr_min)
```

Remember:

```text
Maximum Sum → Discard negative contributions.

Minimum Sum → Discard positive contributions.
```

---

## Trick 10 — Recognize the Pattern Immediately

| Problem Clue | Think About |
|--------------|-------------|
| Maximum contiguous sum | Standard Kadane's |
| Minimum contiguous sum | Minimum Kadane's |
| Maximum contiguous product | Modified Kadane's |
| Integer product with negative values | Prefix and Suffix Product |
| Maximum circular sum | Total Sum - Minimum Sum |
| Maximum absolute sum | Maximum and Minimum Kadane's |
| Maximum sum with one deletion | Kadane's with two states |
| Maximum profit | Minimum price or Kadane's on differences |
| Fixed-length maximum sum | Sliding Window |
| Count subarrays with target sum | Prefix Sum + HashMap |
| Longest subarray with target sum | Prefix Sum + Earliest Index |
| Maximum non-adjacent sum | Dynamic Programming |

---

## Final Pattern Summary

| Problem | Core Learning |
|---------|---------------|
| LC 53 — Maximum Subarray | Discard negative running sums |
| LC 152 — Prefix and Suffix Product | Traverse both directions to handle negative boundaries |
| LC 152 — Modified Kadane's | Preserve both maximum and minimum ending products |

### Five Essential Formulas to Remember

```python
# 1. Maximum Subarray Sum
curr_sum = max(num, curr_sum + num)

# 2. Minimum Subarray Sum
curr_min = min(num, curr_min + num)

# 3. Maximum Product
curr_max = max(num, prev_max * num, prev_min * num)

# 4. Minimum Product
curr_min = min(num, prev_max * num, prev_min * num)

# 5. Global Maximum
best = max(best, current)
```

### One-Line Revision

> Kadane's Algorithm helps us decide whether to extend a previous subarray or start fresh.
>
> A negative running sum hurts future maximum sum candidates.
>
> A negative running product can become the maximum positive product.
>
> Prefix and Suffix Products handle integer product problems by exploring both directions.
>
> Modified Kadane's Algorithm preserves both maximum and minimum ending products.
>
> The local state represents the best result ending here, while the global state represents the best result found anywhere.

---
