# Part 2 — Prefix Sum and Difference Array

## 🎯 Concepts Covered

- [x] Prefix Sum Fundamentals
- [x] Running Sum
- [x] Range Sum Queries
- [x] Prefix Sum with HashMap
- [x] Frequency Counting
- [x] Complement Lookup
- [x] Modular Arithmetic
- [x] Negative Number Handling
- [x] Prefix Balance
- [x] Earliest Index Mapping
- [x] Empty Prefix Initialization
- [x] Difference Array
- [x] Range Updates
- [x] Overlapping Intervals
- [x] Inclusive and Exclusive Boundaries

---

## 1. What is a Prefix Sum?

A Prefix Sum is a technique used to calculate cumulative sums
of array elements.

It is particularly useful when dealing with contiguous subarrays,
repeated range queries and cumulative calculations.

### Example

```python
nums = [2, 4, 1, 5, 3]
```

| Index | Element | Prefix Sum |
|-------|---------|------------|
| 0 | 2 | 2 |
| 1 | 4 | 6 |
| 2 | 1 | 7 |
| 3 | 5 | 12 |
| 4 | 3 | 15 |

```python
prefix_sum = [2, 6, 7, 12, 15]
```

### Core Intuition

Instead of repeatedly calculating the sum of previous elements,
we maintain a running total.

```python
nums = [2, 4, 1, 5, 3]

prefix_sum = 0

for num in nums:
    prefix_sum += num
    print(prefix_sum)
```

Output:

```text
2
6
7
12
15
```

### Building a Prefix Sum Array

```python
nums = [2, 4, 1, 5, 3]

prefix = [0]

for num in nums:
    prefix.append(prefix[-1] + num)

print(prefix)
```

Output:

```python
[0, 2, 6, 7, 12, 15]
```

The additional zero represents an empty prefix before processing
any elements.

### Range Sum Calculation

Suppose we want to calculate the sum of elements from index 1
to index 3.

```python
nums = [2, 4, 1, 5, 3]

left = 1
right = 3
```

Brute Force:

```python
sum(nums[left:right + 1])

# 4 + 1 + 5 = 10
```

Using Prefix Sum:

```python
prefix[right + 1] - prefix[left]

# 12 - 2 = 10
```

### Formula

```text
Range Sum = prefix[right + 1] - prefix[left]
```

### Complexity

| Operation | Time Complexity |
|-----------|-----------------|
| Build Prefix Array | O(n) |
| Single Range Query | O(1) |
| q Range Queries | O(n + q) |
| Additional Space | O(n) |

---

## 2. Prefix Sum vs Difference Array

A Difference Array stores the change between consecutive
elements.

Taking the prefix sum of a difference array reconstructs
the original values.

### Example

```python
nums = [2, 2, 5, 5, 0]
```

| Index | Original Value | Difference |
|-------|----------------|------------|
| 0 | 2 | 2 |
| 1 | 2 | 0 |
| 2 | 5 | 3 |
| 3 | 5 | 0 |
| 4 | 0 | -5 |

```python
diff = [2, 0, 3, 0, -5]
```

### Building a Difference Array

```python
nums = [2, 2, 5, 5, 0]

diff = [0] * len(nums)

diff[0] = nums[0]

for i in range(1, len(nums)):
    diff[i] = nums[i] - nums[i - 1]

print(diff)
```

Output:

```python
[2, 0, 3, 0, -5]
```

### Reconstructing the Original Array

```python
diff = [2, 0, 3, 0, -5]

curr = 0
result = []

for change in diff:
    curr += change
    result.append(curr)

print(result)
```

Output:

```python
[2, 2, 5, 5, 0]
```

### Comparison

| Feature | Prefix Sum | Difference Array |
|---------|------------|------------------|
| Stores | Cumulative sum | Changes in values |
| Primary Purpose | Range queries | Range updates |
| Preprocessing | O(n) | O(n) |
| Range Sum Query | O(1) | Requires reconstruction |
| Range Update | O(n) worst case | O(1) |
| Reconstruction | Already cumulative | O(n) |
| Common Application | Subarray problems | Interval problems |

### Core Intuition

- Prefix Sum calculates accumulated values.
- Difference Array records where changes occur.
- Prefix Sum reconstructs values from a Difference Array.

---

## 3. How to Identify the Prefix Sum Pattern

Look for the following keywords in a problem.

| Problem Statement | Possible Technique |
|-------------------|--------------------|
| Contiguous subarray | Prefix Sum |
| Subarray sum equals K | Prefix Sum + HashMap |
| Number of subarrays | Prefix Sum + Frequency |
| Sum divisible by K | Prefix Sum + Modulo |
| Equal number of zeros and ones | Prefix Balance |
| Longest balanced subarray | Prefix Sum + Earliest Index |
| Multiple range sum queries | Prefix Array |
| Multiple range updates | Difference Array |
| Overlapping intervals | Difference Array |
| Passenger pickup and drop-off | Difference Array |
| Maximum simultaneous occupancy | Difference Array / Sweep Line |
| Negative numbers with target sum | Prefix Sum + HashMap |

### Prefix Sum vs Sliding Window

| Feature | Prefix Sum | Sliding Window |
|---------|------------|----------------|
| Negative Numbers | Supported | Depends on the condition |
| Exact Target Sum | Supported | Straightforward for positive numbers |
| Fixed-Size Window | Supported | Commonly preferred |
| Multiple Range Queries | Efficient | Less suitable |
| Additional Space | O(1) to O(n) | Depends on window state |
| Historical Information | Can store previous sums | Maintains current window |

### Why Can Sliding Window Fail with Negative Numbers?

```python
nums = [5, -2]
k = 3
```

If we remove 5 immediately because the current sum exceeds 3,
we lose the valid subarray.

```python
[5, -2]

# Sum = 3
```

Negative numbers can decrease the sum when expanding a window.

This breaks the monotonic behavior required by the usual
sum-based sliding window technique.

---

# 4. Important Prefix Sum and Difference Array Variations

## Variation 1 — Running Sum

### When to Use

- Cumulative totals
- Running calculations
- Tracking changes across an array

### Template

```python
prefix_sum = 0

for num in nums:
    prefix_sum += num
```

### Example

```python
nums = [1, 2, 3, 4]

prefix_sum = 0

for num in nums:
    prefix_sum += num
    print(prefix_sum)
```

Output:

```text
1
3
6
10
```

Time Complexity: O(n)

Space Complexity: O(1)

---

## Variation 2 — Range Sum Queries

### When to Use

- Multiple queries on the same array
- Frequently calculating sums between two indices
- Static arrays

### Template

```python
prefix = [0]

for num in nums:
    prefix.append(prefix[-1] + num)
```

### Query

```python
range_sum = prefix[right + 1] - prefix[left]
```

### Example

```python
nums = [1, 2, 3, 4, 5]

prefix = [0, 1, 3, 6, 10, 15]

left = 1
right = 3

result = prefix[right + 1] - prefix[left]

print(result)
```

Output:

```python
9
```

### Mathematical Intuition

```text
Sum(1 to 3) = Sum(0 to 3) - Sum(0 to 0)

            = 10 - 1

            = 9
```

---

## Variation 3 — Prefix Sum + Frequency HashMap

### When to Use

- Count subarrays with a specific sum.
- Count the number of valid starting positions.
- Handle repeated prefix sums.

### Mathematical Intuition

```text
Current Prefix Sum - Previous Prefix Sum = K

Previous Prefix Sum = Current Prefix Sum - K
```

Suppose:

```python
prefix_sum = 10
k = 4
```

We need to check whether a previous prefix sum of 6 exists.

```python
10 - 6 = 4
```

If prefix sum 6 appeared three times, there are three valid
subarrays ending at the current index.

### Template

```python
freq = {0: 1}

prefix_sum = 0
count = 0

for num in nums:
    prefix_sum += num

    count += freq.get(prefix_sum - k, 0)

    freq[prefix_sum] = freq.get(prefix_sum, 0) + 1
```

### Why Do We Initialize `{0: 1}`?

Before processing any element, there is exactly one empty
prefix with sum zero.

Consider:

```python
nums = [3]
k = 3
```

```python
prefix_sum = 3

required = 3 - 3

# required = 0
```

Since zero already exists in the dictionary, we count
the entire subarray.

Without initialization, we would miss subarrays starting
at index zero.

### Why Check Before Updating?

```python
nums = [0]
k = 0
```

Correct order:

```python
count += freq.get(prefix_sum - k, 0)

freq[prefix_sum] = freq.get(prefix_sum, 0) + 1
```

If we update first, the current prefix can match itself,
incorrectly counting an empty subarray.

### Related Problem

- LC 560 — Subarray Sum Equals K

---

## Variation 4 — Prefix Sum + Modular Arithmetic

### When to Use

- Subarray sum divisible by K
- Multiples of K
- Matching remainders
- Divisibility conditions

### Mathematical Intuition

Consider two prefix sums.

```text
Prefix Sum 1 = 12

Prefix Sum 2 = 7

K = 5
```

```python
12 % 5 = 2

7 % 5 = 2
```

Both have the same remainder.

```python
12 - 7 = 5

5 % 5 = 0
```

Therefore, their difference is divisible by K.

### Formula

```text
prefix_sum[i] % k == prefix_sum[j] % k

(prefix_sum[j] - prefix_sum[i]) % k == 0
```

### Mathematical Proof

```text
A = xK + r
B = yK + r

A - B = xK + r - yK - r

A - B = (x - y)K
```

The remainders cancel each other.

### Template

```python
freq = {0: 1}

prefix_sum = 0
count = 0

for num in nums:
    prefix_sum += num

    remainder = prefix_sum % k

    count += freq.get(remainder, 0)

    freq[remainder] = freq.get(remainder, 0) + 1
```

### Optimized Running Remainder

We can maintain only the remainder instead of the complete
prefix sum.

```python
remainder = (remainder + num) % k
```

### Related Problem

- LC 974 — Subarray Sums Divisible by K

---

## Variation 5 — Prefix Balance

### When to Use

- Equal number of zeros and ones
- Equal frequency of two categories
- Balanced subarrays
- Problems that can be transformed into zero-sum problems

### Core Intuition

Convert one category into -1 and the other into +1.

```python
nums = [0, 1, 0, 1]
```

Conceptual transformation:

```python
[-1, 1, -1, 1]
```

```text
-1 + 1 - 1 + 1 = 0
```

Whenever the sum is zero, the number of zeros and ones
is equal.

### Mathematical Formula

```text
Balance = Count(ones) - Count(zeros)

If Count(ones) == Count(zeros):

Balance = 0
```

### Template

```python
balance = 0

for num in nums:
    balance += -1 if num == 0 else 1
```

### Do We Need a New Transformed Array?

No.

We can perform the transformation while calculating
the running prefix sum.

```python
prefix_sum += -1 if num == 0 else 1
```

Benefits:

- No additional transformed array.
- Original input remains unchanged.
- Single traversal.
- Cleaner implementation.

### Related Problem

- LC 525 — Contiguous Array

---

## Variation 6 — Prefix Sum + Earliest Index

### When to Use

- Longest subarray with a specific sum
- Maximum length of a balanced subarray
- Maximum distance between matching prefix sums

### Core Intuition

When finding the maximum length, we need to know where
a prefix sum appeared for the first time.

Consider:

```python
nums = [0, 1, 0, 1]
```

| Index | Transformed Value | Prefix Sum |
|-------|-------------------|------------|
| -1 | — | 0 |
| 0 | -1 | -1 |
| 1 | 1 | 0 |
| 2 | -1 | -1 |
| 3 | 1 | 0 |

At index 3, prefix sum zero has already appeared at
indices -1 and 1.

Using earliest index:

```python
3 - (-1) = 4
```

Using latest index:

```python
3 - 1 = 2
```

The earliest occurrence provides the maximum possible length.

### Template

```python
first_index = {0: -1}

prefix_sum = 0
max_length = 0

for i, num in enumerate(nums):
    prefix_sum += num

    if prefix_sum - k in first_index:
        length = i - first_index[prefix_sum - k]
        max_length = max(max_length, length)

    if prefix_sum not in first_index:
        first_index[prefix_sum] = i
```

### Why Initialize `{0: -1}`?

Before processing the first element:

- Prefix sum is zero.
- No array index has been visited.
- The empty prefix ends at imaginary index -1.

Consider:

```python
nums = [0, 1]
```

| Index | Value | Balance |
|-------|-------|---------|
| -1 | — | 0 |
| 0 | 0 | -1 |
| 1 | 1 | 0 |

At index 1:

```python
length = 1 - (-1)

# length = 2
```

Without this initialization, we would miss the entire
balanced subarray.

### Related Problem

- LC 525 — Contiguous Array

---

## Variation 7 — Frequency vs Earliest Index vs Latest Index

The information stored in a HashMap depends on what the
problem asks us to calculate.

| Requirement | HashMap Value |
|-------------|---------------|
| Count valid subarrays | Frequency |
| Longest valid subarray | Earliest index |
| Shortest nonempty exact-sum subarray | Latest index |
| Check existence | HashSet or stored prefix |
| Return subarray boundaries | Index |
| Count divisible subarrays | Remainder frequency |

### Frequency Mapping

```python
freq = {0: 1}

freq[prefix_sum] = freq.get(prefix_sum, 0) + 1
```

### Earliest Index Mapping

```python
first_index = {0: -1}

if prefix_sum not in first_index:
    first_index[prefix_sum] = i
```

### Latest Index Mapping

```python
last_index = {0: -1}

last_index[prefix_sum] = i
```

For the shortest nonempty exact-sum subarray, check for
a matching earlier prefix before updating the latest index.

### Memory Trick

```text
How many?  → Frequency

How long?  → Earliest Index

How short? → Latest Index
             (for exact-sum matching)

Exists?    → HashSet
```

---

## Variation 8 — Difference Array

### When to Use

- Multiple range updates
- Adding values across intervals
- Overlapping bookings
- Passenger occupancy
- Resource allocation
- Simultaneous events

### Brute Force Range Update

Suppose we need to add 3 to every index from 1 to 4.

```python
nums = [0, 0, 0, 0, 0, 0]

left = 1
right = 4
value = 3

for i in range(left, right + 1):
    nums[i] += value
```

Output:

```python
[0, 3, 3, 3, 3, 0]
```

Each range update can take O(n) time.

### Optimized Range Update

```python
diff = [0] * 7

diff[1] += 3
diff[5] -= 3
```

Difference Array:

```python
[0, 3, 0, 0, 0, -3, 0]
```

Prefix Sum Reconstruction:

| Index | Difference | Running Sum |
|-------|------------|-------------|
| 0 | 0 | 0 |
| 1 | 3 | 3 |
| 2 | 0 | 3 |
| 3 | 0 | 3 |
| 4 | 0 | 3 |
| 5 | -3 | 0 |

Final Array:

```python
[0, 3, 3, 3, 3, 0]
```

### Core Intuition

- Positive change starts a contribution.
- Negative change cancels the contribution.
- Prefix Sum carries the contribution across intermediate indices.

### General Template

```python
diff = [0] * (n + 1)

for left, right, value in updates:
    diff[left] += value
    diff[right + 1] -= value

curr = 0
result = []

for i in range(n):
    curr += diff[i]
    result.append(curr)
```

### Complexity

| Approach | Time Complexity |
|----------|-----------------|
| Brute Force | O(n × q) |
| Difference Array | O(n + q) |

Where:

- n = Number of positions
- q = Number of range updates

---

## Variation 9 — Inclusive vs Exclusive Boundaries

This is one of the most important concepts in Difference Array
problems.

### Inclusive Range `[L, R]`

Both starting and ending positions are included.

```python
left = 1
right = 4
value = 3
```

Affected positions:

```python
[1, 2, 3, 4]
```

Difference Array:

```python
diff[left] += value
diff[right + 1] -= value
```

The contribution stops immediately after the ending position.

### Exclusive End Range `[L, R)`

The starting position is included, but the ending position
is excluded.

```python
left = 1
right = 4
value = 3
```

Affected positions:

```python
[1, 2, 3]
```

Difference Array:

```python
diff[left] += value
diff[right] -= value
```

### Comparison

| Range Type | Start Update | End Update |
|------------|--------------|------------|
| Inclusive `[L, R]` | `diff[L] += value` | `diff[R + 1] -= value` |
| Exclusive `[L, R)` | `diff[L] += value` | `diff[R] -= value` |

### Car Pooling Example

```python
trip = [2, 1, 5]
```

Passengers enter at location 1 and leave at location 5.

They occupy the car at locations:

```python
[1, 2, 3, 4]
```

Therefore:

```python
diff[1] += 2
diff[5] -= 2
```

### Related Problems

- LC 1094 — Car Pooling
- LC 1109 — Corporate Flight Bookings

---

## Variation 10 — Overlapping Events

Multiple events can occur at the same location.

Consider:

```python
trips = [[2, 1, 5], [3, 5, 7]]

capacity = 3
```

At location 5:

- Two passengers leave.
- Three passengers enter.

```python
diff[5] -= 2
diff[5] += 3
```

Net change:

```python
diff[5] = 1
```

| Location | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|----------|---|---|---|---|---|---|---|---|
| Difference | 0 | 2 | 0 | 0 | 0 | 1 | 0 | -3 |
| Prefix Sum | 0 | 2 | 2 | 2 | 2 | 3 | 3 | 0 |

### Important Rule

Always accumulate changes.

Correct:

```python
diff[start] += passengers
diff[end] -= passengers
```

Incorrect:

```python
diff[start] = passengers
diff[end] = -passengers
```

Assignment overwrites previously recorded events.

---

# 5. Important Python Concepts

## Dictionary Initialization

### Frequency Dictionary

```python
freq = {0: 1}
```

Meaning:

One empty prefix exists with sum zero.

### Earliest Index Dictionary

```python
first_index = {0: -1}
```

Meaning:

The empty prefix ends before the first array element.

### Comparison

| Problem | Initialization | Purpose |
|---------|----------------|---------|
| LC 560 | `{0: 1}` | Count empty prefix |
| LC 974 | `{0: 1}` | Count remainder zero |
| LC 525 | `{0: -1}` | Store imaginary starting index |
| LC 1094 | `[0] * 1001` | Initialize location changes |

---

## Dictionary `.get()`

```python
freq = {}

value = freq.get(5, 0)
```

Output:

```python
0
```

The `.get()` method returns a default value when the
key does not exist.

### Frequency Counting

```python
freq[num] = freq.get(num, 0) + 1
```

Equivalent to:

```python
if num in freq:
    freq[num] += 1
else:
    freq[num] = 1
```

### Complement Lookup

```python
count += freq.get(prefix_sum - k, 0)
```

This avoids additional conditional statements.

---

## defaultdict

```python
from collections import defaultdict

freq = defaultdict(int)

freq[0] = 1
```

Missing keys accessed with square brackets are initialized
with zero.

### Example

```python
from collections import defaultdict

freq = defaultdict(int)

freq[0] = 1

prefix_sum = 0
count = 0

for num in nums:
    prefix_sum += num

    count += freq[prefix_sum - k]

    freq[prefix_sum] += 1
```

### Dictionary vs defaultdict

| Feature | dict | defaultdict |
|---------|------|-------------|
| Missing key access using `[]` | KeyError | Creates default value |
| Default lookup | `.get()` | Automatic with `[]` |
| Frequency counting | Supported | Convenient |
| Import required | No | Yes |

---

## Modulo with Negative Numbers

Python returns a nonnegative remainder when the divisor
is positive.

```python
print(-1 % 5)
print(-2 % 5)
print(-3 % 5)
print(-4 % 5)
print(-5 % 5)
```

Output:

```text
4
3
2
1
0
```

### Example

```python
-2 % 5 == 3 % 5

# True
```

Both values belong to the same remainder bucket.

### In Python

```python
remainder = prefix_sum % k
```

### In Languages Requiring Normalization

```text
remainder = ((prefix_sum % k) + k) % k
```

Python does not require this additional normalization
for positive divisors.

---

## enumerate()

Instead of writing:

```python
for i in range(len(nums)):
    num = nums[i]
```

We can write:

```python
for i, num in enumerate(nums):
    print(i, num)
```

This is useful when both index and value are required.

### Related Problem

LC 525 requires both the current index and the current value.

---

## Tuple Unpacking

Instead of writing:

```python
for trip in trips:
    passengers = trip[0]
    start = trip[1]
    end = trip[2]
```

We can write:

```python
for passengers, start, end in trips:
    diff[start] += passengers
    diff[end] -= passengers
```

Benefits:

- Cleaner implementation.
- Fewer unnecessary variables.
- Improved readability.

---

## itertools.accumulate()

Python provides a built-in utility for calculating cumulative
values.

```python
from itertools import accumulate

nums = [1, 2, 3, 4, 5]

prefix = list(accumulate(nums))

print(prefix)
```

Output:

```python
[1, 3, 6, 10, 15]
```

### Including an Initial Zero

```python
from itertools import accumulate

prefix = list(accumulate(nums, initial=0))

print(prefix)
```

Output:

```python
[0, 1, 3, 6, 10, 15]
```

### Difference Array Reconstruction

```python
from itertools import accumulate

diff = [0, 2, 0, 3, 0, -2, 0, -3]

result = list(accumulate(diff))

print(result)
```

Output:

```python
[0, 2, 2, 5, 5, 3, 3, 0]
```

---

# 6. Problems Practiced

## Problem 1 — LC 560: Subarray Sum Equals K

[LeetCode Problem](https://leetcode.com/problems/subarray-sum-equals-k/)

**Difficulty:** Medium

**Pattern:** Prefix Sum + HashMap

### Problem

Given an integer array `nums` and an integer `k`,
return the total number of contiguous subarrays whose
sum equals `k`.

### Example

```python
nums = [1, 1, 1]
k = 2

# Output: 2
```

Valid subarrays:

```python
[1, 1]  # Indices 0 to 1
[1, 1]  # Indices 1 to 2
```

### Brute Force

1. Iterate through every possible starting index.
2. Initialize the current sum to zero.
3. Expand the subarray using another loop.
4. Add each element to the current sum.
5. Increment the count whenever the sum equals K.

```python
def subarraySum(nums, k):
    count = 0

    for i in range(len(nums)):
        curr_sum = 0

        for j in range(i, len(nums)):
            curr_sum += nums[j]

            if curr_sum == k:
                count += 1

    return count
```

Time Complexity: O(n²)

Space Complexity: O(1)

### Bottleneck

We repeatedly calculate overlapping subarray sums for
different starting positions.

### Optimal Approach

1. Initialize a frequency dictionary with `{0: 1}`.
2. Maintain a running prefix sum.
3. Calculate the required previous prefix sum.
4. Add its frequency to the result.
5. Store the current prefix sum frequency.

### Mathematical Intuition

```text
Current Prefix Sum - Previous Prefix Sum = K

Previous Prefix Sum = Current Prefix Sum - K
```

### Dry Run

```python
nums = [1, -1, 1]
k = 1

freq = {0: 1}
prefix_sum = 0
count = 0
```

| Index | Number | Prefix Sum | Required | Frequency | Count |
|-------|--------|------------|----------|-----------|-------|
| 0 | 1 | 1 | 0 | 1 | 1 |
| 1 | -1 | 0 | -1 | 0 | 1 |
| 2 | 1 | 1 | 0 | 2 | 3 |

### Dictionary Evolution

```python
# Initially
{0: 1}

# Index 0
{0: 1, 1: 1}

# Index 1
{0: 2, 1: 1}

# Index 2
{0: 2, 1: 2}
```

Valid subarrays:

```python
[1]          # Index 0
[1, -1, 1]  # Indices 0 to 2
[1]          # Index 2
```

Output:

```python
3
```

### Key Takeaways

- Store frequencies of previous prefix sums.
- Initialize the dictionary with `{0: 1}`.
- Check the required complement before updating frequency.
- Repeated prefix sums represent multiple starting positions.
- Negative numbers are supported.

### Code

```python
class Solution:
    def subarraySum(self, nums: list[int], k: int) -> int:
        freq = {0: 1}
        prefix_sum = 0
        count = 0

        for num in nums:
            prefix_sum += num

            # Count valid previous prefix sums
            count += freq.get(prefix_sum - k, 0)

            # Store current prefix sum frequency
            freq[prefix_sum] = freq.get(prefix_sum, 0) + 1

        return count
```

**Time Complexity:** O(n) average

**Space Complexity:** O(n)

---

## Problem 2 — LC 974: Subarray Sums Divisible by K

[LeetCode Problem](https://leetcode.com/problems/subarray-sums-divisible-by-k/)

**Difficulty:** Medium

**Pattern:** Prefix Sum + HashMap + Modular Arithmetic

### Problem

Given an integer array `nums` and a positive integer `k`,
return the number of nonempty contiguous subarrays whose
sum is divisible by `k`.

### Example

```python
nums = [4, 5, 0, -2, -3, 1]
k = 5

# Output: 7
```

### Brute Force

1. Iterate through every possible starting index.
2. Initialize the current sum to zero.
3. Expand the subarray using another loop.
4. Check whether the current sum is divisible by K.
5. Increment the count whenever the remainder is zero.

```python
def subarraysDivByK(nums, k):
    count = 0

    for i in range(len(nums)):
        curr_sum = 0

        for j in range(i, len(nums)):
            curr_sum += nums[j]

            if curr_sum % k == 0:
                count += 1

    return count
```

Time Complexity: O(n²)

Space Complexity: O(1)

### Bottleneck

We repeatedly calculate overlapping subarray sums and
perform divisibility checks.

### Optimal Approach

1. Initialize a frequency dictionary with `{0: 1}`.
2. Maintain a running prefix sum.
3. Calculate the remainder using modulo K.
4. Add the frequency of the same remainder to the count.
5. Update the current remainder frequency.

### Mathematical Intuition

```text
If two prefix sums have the same remainder,
their difference is divisible by K.
```

Example:

```python
prefix_sum_1 = 4
prefix_sum_2 = 9
k = 5
```

```python
4 % 5 = 4

9 % 5 = 4

9 - 4 = 5
```

Therefore:

```python
(9 - 4) % 5 == 0
```

### Dry Run

```python
nums = [4, 5, 0, -2, -3, 1]
k = 5

freq = {0: 1}
prefix_sum = 0
count = 0
```

| Index | Number | Prefix Sum | Remainder | Previous Frequency | Count |
|-------|--------|------------|-----------|--------------------|-------|
| 0 | 4 | 4 | 4 | 0 | 0 |
| 1 | 5 | 9 | 4 | 1 | 1 |
| 2 | 0 | 9 | 4 | 2 | 3 |
| 3 | -2 | 7 | 2 | 0 | 3 |
| 4 | -3 | 4 | 4 | 3 | 6 |
| 5 | 1 | 5 | 0 | 1 | 7 |

### Dictionary Evolution

```python
# Initially
{0: 1}

# Index 0
{0: 1, 4: 1}

# Index 1
{0: 1, 4: 2}

# Index 2
{0: 1, 4: 3}

# Index 3
{0: 1, 4: 3, 2: 1}

# Index 4
{0: 1, 4: 4, 2: 1}

# Index 5
{0: 2, 4: 4, 2: 1}
```

### Valid Subarrays

```python
[4, 5, 0, -2, -3, 1]
[5]
[5, 0]
[5, 0, -2, -3]
[0]
[0, -2, -3]
[-2, -3]
```

Output:

```python
7
```

### Key Takeaways

- Store remainder frequencies.
- Equal remainders guarantee divisibility.
- Initialize remainder zero with frequency one.
- Python handles negative modulo for positive divisors.
- There are at most K distinct remainders.
- Checking only remainder zero misses valid subarrays.

### Code

```python
class Solution:
    def subarraysDivByK(self, nums: list[int], k: int) -> int:
        freq = {0: 1}
        prefix_sum = 0
        count = 0

        for num in nums:
            prefix_sum += num

            # Calculate current remainder
            remainder = prefix_sum % k

            # Count previous matching remainders
            count += freq.get(remainder, 0)

            # Update remainder frequency
            freq[remainder] = freq.get(remainder, 0) + 1

        return count
```

**Time Complexity:** O(n) average

**Space Complexity:** O(min(n + 1, k))

---

## Problem 3 — LC 525: Contiguous Array

[LeetCode Problem](https://leetcode.com/problems/contiguous-array/)

**Difficulty:** Medium

**Pattern:** Prefix Balance + HashMap + Earliest Index

### Problem

Given a binary array `nums`, return the maximum length
of a contiguous subarray containing an equal number of
zeros and ones.

### Example

```python
nums = [0, 0, 1, 0, 1, 1, 0]

# Output: 6
```

### Brute Force

1. Iterate through every possible starting index.
2. Initialize separate counters for zeros and ones.
3. Expand the subarray using another loop.
4. Update the corresponding counter.
5. Update maximum length whenever both counters are equal.

```python
def findMaxLength(nums):
    max_length = 0

    for i in range(len(nums)):
        zeros = 0
        ones = 0

        for j in range(i, len(nums)):
            if nums[j] == 0:
                zeros += 1
            else:
                ones += 1

            if zeros == ones:
                max_length = max(max_length, j - i + 1)

    return max_length
```

Time Complexity: O(n²)

Space Complexity: O(1)

### Bottleneck

We repeatedly calculate the frequency of zeros and ones
for overlapping subarrays.

### Optimal Approach

1. Treat every zero as -1 and every one as +1.
2. Maintain a running prefix sum.
3. Store the earliest occurrence of every prefix sum.
4. Whenever a prefix sum repeats, calculate the distance.
5. Update the maximum balanced subarray length.

### Mathematical Intuition

```text
Prefix Sum = Count(ones) - Count(zeros)
```

When zeros and ones are equal:

```text
Count(ones) - Count(zeros) = 0
```

If two prefix sums are equal:

```text
prefix_sum[i] == prefix_sum[j]

prefix_sum[j] - prefix_sum[i] = 0
```

Therefore, the subarray from index `i + 1` to index `j`
contains equal numbers of zeros and ones.

```text
Length = j - i
```

### Dry Run

```python
nums = [0, 0, 1, 0, 1, 1, 0]
```

Conceptual transformation:

```python
[-1, -1, 1, -1, 1, 1, -1]
```

Initially:

```python
first_index = {0: -1}

prefix_sum = 0
max_length = 0
```

| Index | Number | Prefix Sum | Action | Max Length |
|-------|--------|------------|--------|------------|
| 0 | 0 | -1 | Store -1 at index 0 | 0 |
| 1 | 0 | -2 | Store -2 at index 1 | 0 |
| 2 | 1 | -1 | 2 - 0 = 2 | 2 |
| 3 | 0 | -2 | 3 - 1 = 2 | 2 |
| 4 | 1 | -1 | 4 - 0 = 4 | 4 |
| 5 | 1 | 0 | 5 - (-1) = 6 | 6 |
| 6 | 0 | -1 | 6 - 0 = 6 | 6 |

### Final Dictionary

```python
first_index = {
    0: -1,
    -1: 0,
    -2: 1
}
```

Output:

```python
6
```

### Why Do We Store the Earliest Index?

Suppose the same prefix sum appears at indices:

```python
[1, 3, 7]
```

Using earliest index:

```python
7 - 1 = 6
```

Using latest index:

```python
7 - 3 = 4
```

Preserving the first occurrence maximizes the possible
subarray length.

### Why Do We Initialize `{0: -1}`?

```python
nums = [0, 1]
```

| Index | Number | Prefix Sum |
|-------|--------|------------|
| -1 | — | 0 |
| 0 | 0 | -1 |
| 1 | 1 | 0 |

```python
length = 1 - (-1)

# Output: 2
```

### Why Don't We Need a Transformed Array?

We can transform each element while calculating the
running prefix sum.

```python
prefix_sum += -1 if num == 0 else 1
```

This preserves the original input and avoids unnecessary
additional storage.

### Key Takeaways

- Convert equal-frequency problems into zero-sum problems.
- Store prefix sums as keys and earliest indices as values.
- Initialize the dictionary with `{0: -1}`.
- Never overwrite an existing earliest index.
- A repeated prefix sum indicates a balanced subarray.
- Calculate the transformation on the fly.

### Code

```python
class Solution:
    def findMaxLength(self, nums: list[int]) -> int:
        first_index = {0: -1}
        prefix_sum = 0
        max_length = 0

        for i, num in enumerate(nums):
            # Treat 0 as -1 and 1 as +1
            prefix_sum += -1 if num == 0 else 1

            if prefix_sum in first_index:
                length = i - first_index[prefix_sum]
                max_length = max(max_length, length)
            else:
                # Preserve the earliest occurrence
                first_index[prefix_sum] = i

        return max_length
```

**Time Complexity:** O(n) average

**Space Complexity:** O(n)

---

## Problem 4 — LC 1094: Car Pooling

[LeetCode Problem](https://leetcode.com/problems/car-pooling/)

**Difficulty:** Medium

**Pattern:** Difference Array + Prefix Sum

### Problem

Given a car with a fixed passenger capacity and an array
of trips, determine whether all passengers can be picked
up and dropped off without exceeding capacity.

Each trip contains:

```python
[number_of_passengers, pickup_location, dropoff_location]
```

### Example

```python
trips = [[2, 1, 5], [3, 3, 7]]

capacity = 4

# Output: False
```

### Brute Force

1. Create an array of size 1001 initialized with zeros.
2. Traverse each trip.
3. Increment the passenger count at every location from
   the pickup location to the drop-off location, excluding
   the drop-off location.
4. Return False if any location exceeds capacity.
5. Otherwise, return True.

```python
def carPooling(trips, capacity):
    passengers = [0] * 1001

    for count, start, end in trips:
        for location in range(start, end):
            passengers[location] += count

            if passengers[location] > capacity:
                return False

    return True
```

Time Complexity: O(n × m)

Space Complexity: O(m)

Where:

- n = Number of trips
- m = Number of possible locations

### Bottleneck

Consider:

```python
trip = [2, 1, 1000]
```

The brute-force approach updates 999 positions.

However, passengers only enter and leave at two locations.

- Location 1 → Two passengers enter.
- Location 1000 → Two passengers leave.

We can record only these two changes.

### Optimal Approach

1. Create a difference array of size 1001.
2. Add passengers at the pickup location.
3. Subtract passengers at the drop-off location.
4. Calculate the running prefix sum.
5. Return False if the current passenger count exceeds capacity.

### Mathematical Intuition

For every trip:

```python
[passengers, start, end]
```

Apply:

```python
diff[start] += passengers
diff[end] -= passengers
```

The positive value starts the passenger contribution.

The negative value cancels the passenger contribution.

```text
Running Prefix Sum = Actual Passenger Count
```

### Dry Run

```python
trips = [[2, 1, 5], [3, 3, 7]]

capacity = 4
```

Initially:

```python
diff = [0, 0, 0, 0, 0, 0, 0, 0]
```

### Trip 1

```python
[2, 1, 5]
```

```python
diff[1] += 2
diff[5] -= 2
```

```python
diff = [0, 2, 0, 0, 0, -2, 0, 0]
```

### Trip 2

```python
[3, 3, 7]
```

```python
diff[3] += 3
diff[7] -= 3
```

```python
diff = [0, 2, 0, 3, 0, -2, 0, -3]
```

### Difference Array Visualization

| Location | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|----------|---|---|---|---|---|---|---|---|
| Initially | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Trip 1 | 0 | 2 | 0 | 0 | 0 | -2 | 0 | 0 |
| Trip 2 Applied | 0 | 2 | 0 | 3 | 0 | -2 | 0 | -3 |
| Prefix Sum | 0 | 2 | 2 | 5 | 5 | 3 | 3 | 0 |

### Capacity Validation

| Location | Change | Current Passengers | Status |
|----------|--------|--------------------|--------|
| 0 | 0 | 0 | Valid |
| 1 | +2 | 2 | Valid |
| 2 | 0 | 2 | Valid |
| 3 | +3 | 5 | Capacity Exceeded |

```python
5 > 4
```

Return immediately.

Output:

```python
False
```

### Edge Case — Same Pickup and Drop-Off Location

```python
trips = [[2, 1, 5], [3, 5, 7]]

capacity = 3
```

At location 5:

```python
diff[5] -= 2
diff[5] += 3
```

Net change:

```python
-2 + 3 = 1
```

| Location | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|----------|---|---|---|---|---|---|---|---|
| Difference | 0 | 2 | 0 | 0 | 0 | 1 | 0 | -3 |
| Prefix Sum | 0 | 2 | 2 | 2 | 2 | 3 | 3 | 0 |

Output:

```python
True
```

### Why Array Size 1001?

The problem constraints allow locations between 0 and 1000,
inclusive.

```python
0 <= start < end <= 1000
```

Therefore:

```python
diff = [0] * 1001
```

This provides valid indices from 0 through 1000.

### Why O(n + m)?

The optimized solution contains two consecutive loops.

First loop:

```python
for passengers, start, end in trips:
    diff[start] += passengers
    diff[end] -= passengers
```

Time Complexity: O(n)

Second loop:

```python
for change in diff:
    curr += change
```

Time Complexity: O(m)

Total:

```text
O(n) + O(m) = O(n + m)
```

Since m is fixed at 1001:

```text
Time Complexity  = O(n)

Space Complexity = O(1)
```

### Key Takeaways

- Use a Difference Array for multiple range updates.
- Update only the boundaries.
- Pickup location is inclusive.
- Drop-off location is exclusive.
- Always accumulate changes.
- Prefix Sum reconstructs actual passenger counts.
- Return False only when capacity is exceeded.
- Exactly filling the car is valid.
- Input trips do not need to be sorted.

### Code

```python
class Solution:
    def carPooling(self, trips: list[list[int]], capacity: int) -> bool:
        diff = [0] * 1001

        # Record passenger changes at trip boundaries
        for passengers, start, end in trips:
            diff[start] += passengers
            diff[end] -= passengers

        curr = 0

        # Reconstruct passenger count using prefix sum
        for change in diff:
            curr += change

            if curr > capacity:
                return False

        return True
```

**Time Complexity:** O(n + m)

**Space Complexity:** O(m)

Under the given fixed location constraints:

**Time Complexity:** O(n)

**Space Complexity:** O(1)

---

# 7. Important Python Tricks

```python
# Initialize running prefix sum
prefix_sum = 0

# Initialize prefix array
prefix = [0]

# Build prefix array
for num in nums:
    prefix.append(prefix[-1] + num)

# Calculate inclusive range sum
range_sum = prefix[right + 1] - prefix[left]

# Initialize frequency dictionary
freq = {0: 1}

# Initialize earliest index dictionary
first_index = {0: -1}

# Retrieve frequency safely
frequency = freq.get(key, 0)

# Increment frequency
freq[key] = freq.get(key, 0) + 1

# Calculate required previous prefix sum
required = prefix_sum - k

# Count matching prefix sums
count += freq.get(required, 0)

# Calculate remainder
remainder = prefix_sum % k

# Maintain running remainder
remainder = (remainder + num) % k

# Transform binary values on the fly
prefix_sum += -1 if num == 0 else 1

# Store earliest occurrence
if prefix_sum not in first_index:
    first_index[prefix_sum] = i

# Alternative earliest occurrence storage
first_index.setdefault(prefix_sum, i)

# Calculate subarray length
length = i - first_index[prefix_sum]

# Update maximum length
max_length = max(max_length, length)

# Initialize difference array
diff = [0] * (n + 1)

# Inclusive range update
diff[left] += value
diff[right + 1] -= value

# Exclusive end range update
diff[start] += value
diff[end] -= value

# Tuple unpacking
for passengers, start, end in trips:
    diff[start] += passengers
    diff[end] -= passengers

# Reconstruct values
curr = 0

for change in diff:
    curr += change

# Built-in prefix sum
from itertools import accumulate

prefix = list(accumulate(nums, initial=0))
```

---

# 8. Common Mistakes

| Mistake | Why It Fails | Correct Approach |
|---------|--------------|------------------|
| Forgetting `{0: 1}` | Misses subarrays starting at index zero | Initialize empty prefix frequency |
| Forgetting `{0: -1}` | Misses full balanced subarrays | Initialize imaginary index |
| Updating frequency before lookup | Can count empty subarrays | Lookup before updating |
| Using a HashSet for counting | Loses duplicate occurrences | Store frequencies |
| Storing frequency for longest length | Does not provide starting index | Store earliest index |
| Overwriting earliest index | Reduces possible maximum length | Preserve first occurrence |
| Checking only remainder zero | Misses matching nonzero remainders | Store all remainders |
| Using original values in LC 525 | Cannot represent balance | Convert zero to -1 |
| Creating unnecessary transformed arrays | Uses additional memory | Transform on the fly |
| Using assignment in Difference Array | Overwrites previous events | Use accumulation |
| Confusing inclusive and exclusive ranges | Produces boundary errors | Identify interval type first |
| Using `end + 1` in Car Pooling | Keeps passengers one location longer | Subtract at end |
| Using `>= capacity` | Rejects valid full capacity | Use `> capacity` |
| Allocating only 1000 locations | Cannot access index 1000 | Allocate 1001 locations |
| Using ordinary sum-based sliding window with negative numbers | Loses valid subarrays | Consider Prefix Sum |
| Multiplying consecutive loop complexities | Overestimates runtime | Add independent loop costs |

---

# 9. Edge Cases Checklist

## Prefix Sum

- [x] Single element array
- [x] All positive numbers
- [x] All negative numbers
- [x] Mixed positive and negative numbers
- [x] All zeros
- [x] Target equals zero
- [x] Entire array satisfies condition
- [x] No valid subarray
- [x] Repeated prefix sums
- [x] Valid subarray starts at index zero

## Modular Arithmetic

- [x] Negative prefix sums
- [x] K equals one
- [x] Repeated remainders
- [x] Entire sum divisible by K
- [x] Nonzero matching remainders
- [x] Zero-sum subarrays

## Prefix Balance

- [x] All zeros
- [x] All ones
- [x] Alternating zeros and ones
- [x] Entire array balanced
- [x] Multiple balanced subarrays
- [x] Repeated negative balances

## Difference Array

- [x] Single trip
- [x] Multiple overlapping trips
- [x] Same pickup location
- [x] Same drop-off location
- [x] Simultaneous pickup and drop-off
- [x] Capacity exactly reached
- [x] Capacity exceeded
- [x] Maximum ending location
- [x] Unsorted input trips
- [x] Non-overlapping intervals

### Important Test Cases

| Problem | Input | Expected Output |
|---------|-------|-----------------|
| LC 560 | `[0,0,0], k=0` | 6 |
| LC 560 | `[1,-1,1], k=1` | 3 |
| LC 560 | `[5,-2], k=3` | 1 |
| LC 974 | `[1,2,3], k=1` | 6 |
| LC 974 | `[-2,5], k=5` | 1 |
| LC 525 | `[0,1]` | 2 |
| LC 525 | `[1,1,1]` | 0 |
| LC 525 | `[0,1,0,1]` | 4 |
| LC 1094 | `[[2,1,5],[3,3,7]], capacity=4` | False |
| LC 1094 | `[[2,1,5],[3,5,7]], capacity=3` | True |
| LC 1094 | `[[2,0,1000]], capacity=2` | True |

---

# 10. Complexity Cheat Sheet

| Problem | Brute Force Time | Optimal Time | Optimal Space |
|---------|------------------|--------------|---------------|
| LC 560 — Subarray Sum Equals K | O(n²) | O(n) | O(n) |
| LC 974 — Subarray Sums Divisible by K | O(n²) | O(n) | O(min(n + 1, k)) |
| LC 525 — Contiguous Array | O(n²) | O(n) | O(n) |
| LC 1094 — Car Pooling | O(n × m) | O(n + m) | O(m) |

HashMap-based time complexities assume average-case
dictionary operations.

### Important Operation Complexities

| Operation | Time Complexity |
|-----------|-----------------|
| Running sum update | O(1) |
| Prefix array construction | O(n) |
| Prefix range query | O(1) |
| Dictionary lookup | O(1) average |
| Dictionary insertion | O(1) average |
| Dictionary frequency update | O(1) average |
| Modulo operation on bounded integers | O(1) |
| Difference Array boundary update | O(1) |
| Difference Array reconstruction | O(n) |
| q Difference Array updates | O(q) |
| q Updates + Reconstruction | O(q + n) |

### Consecutive Loops vs Nested Loops

Consecutive loops:

```python
for num in nums:
    pass

for change in diff:
    pass
```

```text
Time Complexity = O(n + m)
```

Nested loops:

```python
for num in nums:
    for change in diff:
        pass
```

```text
Time Complexity = O(n × m)
```

---

# 11. Formula Revision Cheat Sheet

| Concept | Formula |
|---------|---------|
| Running Prefix Sum | `prefix_sum += num` |
| Prefix Array Construction | `prefix[i + 1] = prefix[i] + nums[i]` |
| Inclusive Range Sum | `prefix[R + 1] - prefix[L]` |
| Exclusive Range Sum | `prefix[R] - prefix[L]` |
| Required Previous Sum | `prefix_sum - k` |
| Zero-Sum Subarray | `current_prefix == previous_prefix` |
| Divisible Subarray | `current_prefix % k == previous_prefix % k` |
| Running Remainder | `(remainder + num) % k` |
| Binary Transformation | `-1 if num == 0 else 1` |
| Prefix Balance | `count_ones - count_zeros` |
| Balanced Subarray Length | `i - first_index[prefix_sum]` |
| Frequency Initialization | `{0: 1}` |
| Earliest Index Initialization | `{0: -1}` |
| Inclusive Range Start | `diff[L] += value` |
| Inclusive Range End | `diff[R + 1] -= value` |
| Exclusive Range Start | `diff[L] += value` |
| Exclusive Range End | `diff[R] -= value` |
| Difference Array Reconstruction | `curr += diff[i]` |
| Total Number of Subarrays | `n * (n + 1) // 2` |
| Pairs of Equal Prefixes | `freq * (freq - 1) // 2` |

### Why `n × (n + 1) / 2`?

For an array of size 4:

```python
nums = [1, 2, 3, 4]
```

| Starting Index | Possible Subarrays |
|----------------|--------------------|
| 0 | 4 |
| 1 | 3 |
| 2 | 2 |
| 3 | 1 |

```text
Total = 4 + 3 + 2 + 1

      = 10
```

General formula:

```text
n × (n + 1) / 2
```

### Why `frequency × (frequency - 1) / 2`?

If the same prefix sum appears four times, any two distinct
occurrences form a zero-sum subarray.

```text
4 × (4 - 1) / 2

= 6
```

This is equivalent to choosing two positions from four
occurrences.

---

# 12. Interview Follow-Up Questions

## Prefix Sum Fundamentals

### Why do we use Prefix Sum?

To avoid repeatedly calculating overlapping subarray sums
and efficiently answer range queries.

### Can Prefix Sum handle negative numbers?

Yes. Prefix subtraction remains valid regardless of whether
the elements are positive, negative or zero.

### Do we always need a Prefix Sum array?

No. A running prefix sum is sufficient when the problem only
requires the current total and selected historical information.

### When should we build a complete Prefix Sum array?

When multiple arbitrary range queries need to be answered
on an unchanged array.

### Can we use Prefix Sum when the array changes frequently?

A standard prefix array may require O(n) work after a point
update. Fenwick Trees and Segment Trees are useful alternatives
for frequent updates and queries.

---

## LC 560 — Subarray Sum Equals K

### Why do we store frequencies?

Multiple previous prefix sums can satisfy the same target,
representing different valid starting positions.

### Why initialize the dictionary with `{0: 1}`?

To account for the empty prefix and count valid subarrays
starting at index zero.

### Why check the dictionary before updating it?

To prevent the current prefix from matching itself and
counting an empty subarray.

### Why can't we use a HashSet?

A HashSet stores unique values and loses the number of
occurrences of each prefix sum.

### Can we solve this using Sliding Window?

For strictly positive numbers, a sliding window can be used.
For arbitrary integers, Prefix Sum with a HashMap handles
negative values reliably.

### What if the interviewer asks for the longest subarray
with sum K?

Store the earliest index of each prefix sum and calculate
the distance whenever the required complement exists.

---

## LC 974 — Subarray Sums Divisible by K

### Why do equal remainders indicate divisibility?

Subtracting two numbers with the same remainder cancels
the remainder, leaving a multiple of K.

### Why do we store remainders instead of complete prefix sums?

Only the remainder determines whether the difference is
divisible by K.

### Why is the maximum number of distinct remainders K?

For a positive divisor K, the possible remainders range
from zero through K - 1.

### Can we replace the HashMap with an array?

Yes.

```python
freq = [0] * k

freq[0] = 1
```

This requires O(k) initialization time and O(k) space.

### What happens when K equals one?

Every integer is divisible by one.

Therefore, every nonempty subarray is valid.

```python
n * (n + 1) // 2
```

### How are negative numbers handled?

Python returns a nonnegative remainder for positive divisors,
so negative prefix sums work directly with modulo.

---

## LC 525 — Contiguous Array

### Why convert zero to -1?

To transform equal numbers of zeros and ones into a
zero-sum condition.

### Why don't we create another transformed array?

The transformation can be performed while calculating the
running prefix sum.

### Why store the earliest index?

The earliest occurrence provides the maximum distance
from the current index.

### Why initialize the dictionary with `{0: -1}`?

The empty prefix has sum zero and ends before the array starts.

### Why does the length formula not include `+1`?

If the previous matching prefix ends at index j, the
balanced subarray begins at index j + 1.

```text
Length = i - (j + 1) + 1

       = i - j
```

### Can the dictionary contain values other than -1 and 1
as keys?

Yes. The dictionary stores cumulative balances.

```python
nums = [0, 0, 0, 1, 1, 1]
```

```python
prefix_sums = [-1, -2, -3, -2, -1, 0]
```

The balance can range from -n to n.

### What if the interviewer asks for the actual subarray?

Store the starting and ending indices whenever a longer
balanced subarray is found.

```python
start = first_index[prefix_sum] + 1

end = i
```

---

## LC 1094 — Car Pooling

### Why use a Difference Array?

Each trip represents a range update. Recording the two
boundaries reduces each update to O(1).

### Why subtract passengers at the ending location?

Passengers leave the car at that location, so their
contribution must stop there.

### Why don't we subtract at `end + 1`?

The drop-off location is excluded from the occupied interval.

### What happens when passengers enter and leave at
the same location?

All changes are accumulated, and their net contribution
determines the passenger count after that stop.

### Why don't we sort the trips?

The Difference Array records changes by location.
The final prefix sum traversal processes locations in order.

### Why is the space complexity O(1) under the given constraints?

The location array always contains 1001 entries, independent
of the number of trips.

### What if locations range up to one billion?

A large fixed array would waste memory.

We can use a dictionary to store only locations where changes
occur and process the sorted locations.

```python
from collections import defaultdict

def carPooling(trips, capacity):
    events = defaultdict(int)

    for passengers, start, end in trips:
        events[start] += passengers
        events[end] -= passengers

    curr = 0

    for location in sorted(events):
        curr += events[location]

        if curr > capacity:
            return False

    return True
```

Time Complexity: O(n + u log u) average

Space Complexity: O(u)

Where u is the number of unique event locations.

### Difference Array vs Sweep Line

| Feature | Difference Array | Sweep Line with Sorted Events |
|---------|------------------|-------------------------------|
| Coordinate Range | Small and bounded | Large or sparse |
| Sorting Required | No | Yes |
| Time Complexity | O(n + m) | O(n + u log u) average |
| Space Complexity | O(m) | O(u) |
| Best Use Case | Dense locations | Sparse events |

---

# 13. Practice Tracker

## Completed Problems

- [x] [LC 560 — Subarray Sum Equals K](https://leetcode.com/problems/subarray-sum-equals-k/) — Medium
- [x] [LC 974 — Subarray Sums Divisible by K](https://leetcode.com/problems/subarray-sums-divisible-by-k/) — Medium
- [x] [LC 525 — Contiguous Array](https://leetcode.com/problems/contiguous-array/) — Medium
- [x] [LC 1094 — Car Pooling](https://leetcode.com/problems/car-pooling/) — Medium

## Additional Problems for Revision

| Problem | Difficulty | Concept |
|---------|------------|---------|
| [LC 930 — Binary Subarrays With Sum](https://leetcode.com/problems/binary-subarrays-with-sum/) | Medium | Prefix Sum + Frequency |
| [LC 1248 — Count Number of Nice Subarrays](https://leetcode.com/problems/count-number-of-nice-subarrays/) | Medium | Binary Transformation |
| [LC 523 — Continuous Subarray Sum](https://leetcode.com/problems/continuous-subarray-sum/) | Medium | Modulo + Earliest Index |
| [LC 1109 — Corporate Flight Bookings](https://leetcode.com/problems/corporate-flight-bookings/) | Medium | Inclusive Difference Array |
| [LC 1314 — Matrix Block Sum](https://leetcode.com/problems/matrix-block-sum/) | Medium | 2D Prefix Sum |
| [LC 304 — Range Sum Query 2D - Immutable](https://leetcode.com/problems/range-sum-query-2d-immutable/) | Medium | 2D Range Queries |
| [LC 1590 — Make Sum Divisible by P](https://leetcode.com/problems/make-sum-divisible-by-p/) | Medium | Modulo + Latest Index |
| [LC 1371 — Find the Longest Substring Containing Vowels in Even Counts](https://leetcode.com/problems/find-the-longest-substring-containing-vowels-in-even-counts/) | Medium | Prefix State + Bitmask |
| [LC 2381 — Shifting Letters II](https://leetcode.com/problems/shifting-letters-ii/) | Medium | Difference Array |
| [LC 862 — Shortest Subarray with Sum at Least K](https://leetcode.com/problems/shortest-subarray-with-sum-at-least-k/) | Hard | Prefix Sum + Monotonic Deque |
| [LC 1074 — Number of Submatrices That Sum to Target](https://leetcode.com/problems/number-of-submatrices-that-sum-to-target/) | Hard | 2D Prefix Sum + HashMap |

---

# 14. Final Revision Before Interview

## Pattern Recognition Checklist

Before writing code, ask yourself:

- [ ] Does the problem involve contiguous subarrays?
- [ ] Am I repeatedly calculating overlapping sums?
- [ ] Can I represent the current state using a running sum?
- [ ] Do I need to count valid subarrays?
- [ ] Do I need the longest valid subarray?
- [ ] Do I need the shortest exact-sum subarray?
- [ ] Should I store frequencies or indices?
- [ ] Does the problem involve divisibility?
- [ ] Can I transform the input into a zero-sum problem?
- [ ] Are there multiple range updates?
- [ ] Is the ending boundary inclusive or exclusive?
- [ ] Do I need an empty prefix?
- [ ] Can I avoid creating an additional array?
- [ ] Have I considered negative numbers?
- [ ] Have I handled repeated prefix sums?

## Quick Problem Comparison

| Feature | LC 560 | LC 974 | LC 525 | LC 1094 |
|---------|--------|--------|--------|---------|
| Running Prefix Sum | Yes | Yes | Yes | Yes |
| HashMap | Yes | Yes | Yes | No |
| Frequency Counting | Yes | Yes | No | No |
| Earliest Index | No | No | Yes | No |
| Modulo | No | Yes | No | No |
| Binary Transformation | No | No | Yes | No |
| Difference Array | No | No | No | Yes |
| Initialization | `{0: 1}` | `{0: 1}` | `{0: -1}` | `[0] * 1001` |
| Objective | Count | Count | Maximum Length | Capacity Validation |

## How to Explain the Approach in an Interview

### LC 560

My initial approach would be to generate every possible
subarray and calculate its sum, which takes quadratic time.

However, I can optimize this by maintaining a running prefix
sum and storing the frequency of previously encountered
prefix sums.

At each index, I check how many previous prefix sums equal
the current prefix sum minus K.

Each matching prefix represents a valid subarray ending at
the current index.

### LC 974

I can use the mathematical property that two numbers with
the same remainder have a difference divisible by K.

Therefore, I maintain a running prefix sum and store the
frequency of each remainder.

Whenever a remainder repeats, all previous occurrences
represent valid subarrays ending at the current index.

### LC 525

I can transform the problem into a zero-sum subarray problem
by treating zeros as negative one and ones as positive one.

Whenever the same prefix sum appears again, the subarray
between those positions contains equal numbers of zeros
and ones.

Since I need the maximum length, I preserve the earliest
occurrence of every prefix sum.

### LC 1094

My initial approach would update every location covered
by each trip.

However, the passenger count changes only at pickup and
drop-off locations.

I can record those changes using a Difference Array and
calculate the actual passenger count through a running
prefix sum.

If the passenger count exceeds capacity at any location,
I return false immediately.

---

# 15. Final Memory Tricks

## Trick 1 — What Should I Store?

| Question | Store |
|----------|-------|
| How many subarrays? | Frequency |
| Longest exact-sum subarray? | Earliest Index |
| Shortest nonempty exact-sum subarray? | Latest Index |
| Does a matching prefix exist? | HashSet |
| Is the sum divisible by K? | Remainder |
| Where does a range change? | Difference Array |

---

## Trick 2 — Dictionary Initialization

```python
# Counting subarrays
freq = {0: 1}

# Finding maximum length
first_index = {0: -1}
```

Remember:

```text
Frequency → One empty prefix exists.

Index → Empty prefix ends at index -1.
```

---

## Trick 3 — Identify the Required Prefix

```python
# Exact target sum
required = prefix_sum - k

# Divisibility
required = prefix_sum % k

# Equal zeros and ones
prefix_sum += -1 if num == 0 else 1
```

---

## Trick 4 — Query Before Updating

```python
# First check previous information
count += freq.get(prefix_sum - k, 0)

# Then store current information
freq[prefix_sum] = freq.get(prefix_sum, 0) + 1
```

This prevents the current prefix from matching itself.

---

## Trick 5 — Preserve the Earliest Index

```python
if prefix_sum not in first_index:
    first_index[prefix_sum] = i
```

Earlier starting position means a longer possible subarray.

---

## Trick 6 — Difference Array Boundaries

```python
# Inclusive ending position
diff[left] += value
diff[right + 1] -= value

# Exclusive ending position
diff[left] += value
diff[right] -= value
```

Remember:

```text
Start contribution → Add

Stop contribution → Subtract

Actual value → Prefix Sum
```

---

## Trick 7 — Recognize the Pattern Immediately

| Problem Clue | Think About |
|--------------|-------------|
| Repeated range sums | Prefix Array |
| Subarray equals K | Prefix Sum + HashMap |
| Subarray divisible by K | Prefix Sum + Modulo |
| Equal zeros and ones | Prefix Balance |
| Maximum length | Earliest Index |
| Number of valid subarrays | Frequency |
| Multiple interval updates | Difference Array |
| Large sparse coordinates | Sweep Line |
| Negative numbers in exact-sum problems | Prefix Sum |

---

## Final Pattern Summary

| Problem | Core Learning |
|---------|---------------|
| LC 560 | Find the required previous prefix sum |
| LC 974 | Equal remainders guarantee divisibility |
| LC 525 | Equal prefix balances indicate balanced subarrays |
| LC 1094 | Record boundary changes and reconstruct occupancy |

### One-Line Revision

> Prefix Sum helps us reuse previous calculations.
>
> HashMap helps us remember useful historical information.
>
> Modular Arithmetic helps us identify divisible differences.
>
> Prefix Balance converts equal-frequency conditions into zero-sum conditions.
>
> Difference Array helps us perform efficient range updates.

---
