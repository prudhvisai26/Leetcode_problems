# Pattern 09 – Queue & Monotonic Deque

## 📚 Table of Contents

1. [Introduction](#1-introduction)
2. [Types of Queues](#2-types-of-queues)
3. [How to Identify Queue Problems](#3-how-to-identify-queue-problems)
4. [Queue Variations and Templates](#4-queue-variations-and-templates)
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

## What is a Queue?

A Queue is a linear data structure that follows the **FIFO (First In, First Out)** principle.

The first element inserted into the queue is the first element removed.

### Example

```text
enQueue(10) → [10]
enQueue(20) → [10, 20]
enQueue(30) → [10, 20, 30]

deQueue()   → Removes 10

Queue       → [20, 30]

Front()     → 20
Rear()      → 30
```

## Why Do We Use a Queue?

- Process elements in their original arrival order.
- Maintain the earliest unprocessed element.
- Simulate repeated rounds of processing.
- Implement circular buffers.
- Process elements level by level.
- Perform Breadth-First Search (BFS).
- Maintain maximum and minimum elements in sliding windows.
- Efficiently remove expired elements.
- Simulate scheduling and resource allocation.

## Real-World Applications

- CPU scheduling.
- Printer job scheduling.
- Customer service systems.
- Message queues.
- Network packet processing.
- Circular buffers.
- Task scheduling.
- Breadth-First Search.
- Streaming data processing.
- Sliding window analytics.

## Basic Queue Operations

| Operation | Description | Time Complexity |
|---|---|---|
| Enqueue | Insert an element at the rear | O(1) |
| Dequeue | Remove an element from the front | O(1) |
| Front | Retrieve the first element | O(1) |
| Rear | Retrieve the last element | O(1) |
| IsEmpty | Check whether the queue is empty | O(1) |
| IsFull | Check whether a bounded queue is full | O(1) |
| Size | Retrieve the number of elements | O(1) |
| Search | Search for an arbitrary element | O(n) |
| Minimum | Find the minimum using `min()` | O(n) |
| Maximum | Find the maximum using `max()` | O(n) |

These complexities assume an efficient queue implementation such as a deque or circular array.

---

## Stack vs Queue vs Deque vs Heap

| Feature | Stack | Queue | Deque | Heap |
|---|---|---|---|---|
| Processing order | LIFO | FIFO | Both ends | Priority |
| Insert | Top | Rear | Both ends | Heap insertion |
| Remove | Top | Front | Both ends | Highest-priority element |
| Primary purpose | Recent elements | Earliest elements | Flexible processing | Priority processing |
| Insertion | O(1) amortized | O(1) | O(1) | O(log n) |
| Removal | O(1) amortized | O(1) | O(1) | O(log n) |
| Retrieve next element | O(1) | O(1) | O(1) | O(1) |

### Important Question for Pattern Recognition

Whenever you are confused about which data structure to use, ask yourself:

**Which element do I need to process next?**

| Required Element | Data Structure |
|---|---|
| Most recently inserted | Stack |
| Earliest inserted | Queue |
| Smallest available | Min Heap |
| Largest available | Max Heap |
| Elements from either end | Deque |
| Nearest greater or smaller element | Monotonic Stack |
| Maximum or minimum inside a moving window | Monotonic Deque |

---

# 2. Types of Queues

## 2.1 Normal Queue

A normal queue follows FIFO ordering.

Elements are inserted from the rear and removed from the front.

### Example

```text
Initial Queue = []

Insert 10 → [10]
Insert 20 → [10, 20]
Insert 30 → [10, 20, 30]

Remove    → [20, 30]
Remove    → [30]
Remove    → []
```

### When to Use

- First come, first served.
- Process elements in arrival order.
- Store pending tasks.
- Level-order traversal.
- Breadth-First Search.

### Python Implementation

```python
from collections import deque

queue = deque()

queue.append(10)
queue.append(20)
queue.append(30)

queue.popleft()

print(queue)
```

```text
Output = deque([20, 30])
```

---

## 2.2 Circular Queue

A circular queue uses a fixed-size buffer and wraps around to reuse previously occupied positions.

The last physical position connects logically to the first position.

### Example

```text
Capacity = 3

Initial Array = [_, _, _]

Insert 1 → [1, _, _]
Insert 2 → [1, 2, _]
Insert 3 → [1, 2, 3]

Remove 1 → [_, 2, 3]

Insert 4 → [4, 2, 3]
```

```text
Physical Array = [4, 2, 3]

Logical Queue = [2, 3, 4]

Front = 2
Rear = 4
```

### When to Use

- Fixed-size buffer.
- Limited storage.
- Reusing empty positions.
- Circular traversal.
- Constant-time insertion and deletion.
- Avoiding element shifting.

### Important Formulas

```text
Next Index = (index + 1) % capacity

Previous Index = (index - 1 + capacity) % capacity
```

### Problems

- 622. Design Circular Queue
- 641. Design Circular Deque

---

## 2.3 Double-Ended Queue (Deque)

A deque allows insertion and deletion at both the front and rear.

### Example

```text
Initial Deque = []

append(10)     → [10]
append(20)     → [10, 20]
appendleft(5)  → [5, 10, 20]
append(30)     → [5, 10, 20, 30]

popleft()      → [10, 20, 30]
pop()          → [10, 20]
```

### When to Use

- Insert and remove elements from both ends.
- Sliding window problems.
- Maintain maximum and minimum candidates.
- Remove expired elements.
- 0-1 BFS.

### Python Implementation

```python
from collections import deque

dq = deque()

dq.append(10)
dq.append(20)
dq.appendleft(5)

dq.pop()
dq.popleft()
```

### Important Operations

| Operation | Python | Time |
|---|---|---|
| Insert rear | `dq.append(x)` | O(1) |
| Insert front | `dq.appendleft(x)` | O(1) |
| Remove rear | `dq.pop()` | O(1) |
| Remove front | `dq.popleft()` | O(1) |
| Access front | `dq[0]` | O(1) |
| Access rear | `dq[-1]` | O(1) |

---

## 2.4 Monotonic Decreasing Deque

A Monotonic Decreasing Deque maintains elements in decreasing or non-increasing order from front to rear.

The maximum element is always available at the front.

### When to Use

- Sliding window maximum.
- Maximum element in a changing window.
- Maintaining maximum candidates.
- Optimizing certain dynamic programming transitions.

### Example

```text
Input = [1, 3, -1, -3, 5]
```

The following example shows deque values before considering window expiration.

| Incoming Element | Removed From Rear | Deque Values |
|---:|---|---|
| 1 | None | [1] |
| 3 | 1 | [3] |
| -1 | None | [3,-1] |
| -3 | None | [3,-1,-3] |
| 5 | -3,-1,3 | [5] |

### Important Condition

```python
while dq and nums[dq[-1]] < nums[i]:
    dq.pop()

dq.append(i)
```

### Retrieve Maximum

```python
maximum = nums[dq[0]]
```

### Problems

- 239. Sliding Window Maximum
- 1438. Longest Continuous Subarray With Absolute Diff Less Than or Equal to Limit
- 1696. Jump Game VI

---

## 2.5 Monotonic Increasing Deque

A Monotonic Increasing Deque maintains elements in increasing or non-decreasing order from front to rear.

The minimum element is always available at the front.

### When to Use

- Sliding window minimum.
- Minimum element in a changing window.
- Maintaining minimum candidates.
- Prefix sum optimization.

### Example

```text
Input = [8, 2, 4, 7, 1]
```

The following example shows deque values before considering window expiration.

| Incoming Element | Removed From Rear | Deque Values |
|---:|---|---|
| 8 | None | [8] |
| 2 | 8 | [2] |
| 4 | None | [2,4] |
| 7 | None | [2,4,7] |
| 1 | 7,4,2 | [1] |

### Important Condition

```python
while dq and nums[dq[-1]] > nums[i]:
    dq.pop()

dq.append(i)
```

### Retrieve Minimum

```python
minimum = nums[dq[0]]
```

### Problems

- 1438. Longest Continuous Subarray With Absolute Diff Less Than or Equal to Limit
- 862. Shortest Subarray with Sum at Least K

---

## 2.6 Queue Simulation

Queue Simulation is used when participants or tasks are processed in a particular order and may participate again in future rounds.

### Example

```text
Initial Queue = [A, B, C, D]

A completes its turn.

Updated Queue = [B, C, D, A]

B completes its turn.

Updated Queue = [C, D, A, B]
```

This is known as **Round-Robin Processing**.

### When to Use

- Repeated voting rounds.
- Multiple competing groups.
- Participants waiting for their turn.
- Repeated task scheduling.
- Elimination-based simulations.
- Reprocessing surviving elements.

### Important Formula

```text
Next Scheduled Turn = Current Index + n
```

### Problems

- 649. Dota2 Senate
- 1823. Find the Winner of the Circular Game

---

## 2.7 Priority Queue

A priority queue processes elements according to priority.

It is commonly implemented using a heap.

### When to Use

- Retrieve the smallest available element.
- Retrieve the largest available element.
- Top K elements.
- Scheduling based on priority.
- Shortest path algorithms.

### Example

```python
import heapq

heap = []

heapq.heappush(heap, 30)
heapq.heappush(heap, 10)
heapq.heappush(heap, 20)

print(heapq.heappop(heap))
```

```text
Output = 10
```

Priority Queue problems are covered separately in Pattern 17.

---

## Queue Pattern Comparison

| Pattern | Primary Purpose | Information Stored |
|---|---|---|
| Normal Queue | FIFO processing | Values or tasks |
| Circular Queue | Reuse fixed-size storage | Values and pointers |
| Deque | Process both ends | Values or indices |
| Decreasing Deque | Maintain maximum | Candidate indices |
| Increasing Deque | Maintain minimum | Candidate indices |
| Two Monotonic Deques | Maintain maximum and minimum | Candidate indices |
| Queue Simulation | Repeated processing | Participants or indices |
| Priority Queue | Priority-based processing | Values or priority tuples |
| BFS Queue | Level-by-level traversal | Nodes or coordinates |

---

# 3. How to Identify Queue Problems

## Important Keywords

| Problem Statement Keywords | Pattern to Consider |
|---|---|
| First come, first served | Queue |
| Process in arrival order | Queue |
| Earliest unprocessed element | Queue |
| Process elements one by one in order | Queue |
| Repeated rounds | Queue Simulation |
| Participants receive another turn | Re-enqueue |
| Round-robin processing | Queue Simulation |
| Two competing groups | Two Queues |
| Original position determines priority | Store indices |
| Fixed-size buffer | Circular Queue |
| Reuse empty positions | Circular Queue |
| Insert and remove from both ends | Deque |
| Maximum in every window | Monotonic Decreasing Deque |
| Minimum in every window | Monotonic Increasing Deque |
| Maintain maximum and minimum | Two Monotonic Deques |
| Difference between maximum and minimum | Sliding Window + Deques |
| Remove expired elements | Deque |
| Level-order traversal | BFS + Queue |
| Minimum steps in an unweighted graph | BFS + Queue |
| Multiple starting points | Multi-Source BFS |
| Spread simultaneously | Multi-Source BFS |
| Highest-priority element | Priority Queue |

---

## Three Questions to Identify a Queue

### Question 1 – Does Processing Order Matter?

If elements must be processed in the same order in which they arrive, consider FIFO processing.

### Question 2 – Do I Repeatedly Need the Earliest Available Element?

If the earliest unprocessed element is required, consider removing elements from the front of a queue.

### Question 3 – Can an Element Participate Again?

If an element completes its current turn and receives another opportunity later, consider inserting it back into the queue.

---

## How to Identify Queue Simulation

Consider LC 649 – Dota2 Senate.

| Observation | Thought Process |
|---|---|
| Senators vote in order | FIFO |
| Earliest senator acts first | Queue |
| Two opposing parties | Two Queues |
| Senator survives and votes again | Re-enqueue |
| Original voting order matters | Store indices |
| Next round starts | Add n |
| Ban earliest opponent | Greedy |

### Memory Trick

```text
Ordered Processing → Queue

Repeated Turns → Queue Simulation

Competing Ordered Groups → Two Queues

Future Voting Position → Current Index + n
```

---

## How to Identify Monotonic Deque Problems

Ask yourself the following questions:

1. Is there a continuous subarray or sliding window?
2. Do I repeatedly need the maximum or minimum?
3. Are new elements entering from the right?
4. Are old elements leaving from the left?
5. Would recalculating the maximum or minimum repeatedly be expensive?

If these conditions hold, consider a Monotonic Deque.

### Example

```text
nums = [1,3,-1,-3,5,3,6,7]

k = 3
```

Every time the window moves:

- One new element enters.
- One old element expires.
- The current maximum is required.

A Monotonic Deque efficiently supports all three operations.

---

## When to Use One Deque vs Two Deques

| Requirement | Data Structure |
|---|---|
| Only window maximum | One decreasing deque |
| Only window minimum | One increasing deque |
| Both window maximum and minimum | Two monotonic deques |
| Maximum absolute difference | Two monotonic deques |
| Fixed-size window maximum | One decreasing deque |
| Variable window with bounded range | Two monotonic deques |

---

## When to Store Values, Indices or Tuples

| Requirement | Store |
|---|---|
| Simple FIFO processing | Values |
| Original position matters | Indices |
| Expiration checking | Indices |
| Sliding window maximum | Indices |
| Sliding window minimum | Indices |
| Voting priority | Indices |
| Tree traversal | Tree nodes |
| Grid BFS | Coordinate tuples |
| Shortest distance | Node and distance tuples |
| Circular queue | Values with head and tail pointers |

### Important Observation

Storing an index gives access to both the position and its corresponding value.

```python
index = dq[0]
value = nums[index]
```

---

# 4. Queue Variations and Templates

## 4.1 Normal Queue Template

```python
from collections import deque

queue = deque()

for value in nums:
    queue.append(value)

while queue:
    current = queue.popleft()
```

### Complexity

- Insertion – O(1)
- Removal – O(1)
- Total traversal – O(n)
- Space – O(n)

---

## 4.2 Circular Queue Template

```python
class CircularQueue:

    def __init__(self, k):
        self.capacity = k
        self.arr = [0] * k
        self.head = 0
        self.tail = 0
        self.size = 0

    def enqueue(self, value):
        if self.size == self.capacity:
            return False

        self.arr[self.tail] = value
        self.tail = (self.tail + 1) % self.capacity
        self.size += 1

        return True

    def dequeue(self):
        if self.size == 0:
            return False

        self.head = (self.head + 1) % self.capacity
        self.size -= 1

        return True
```

### Important Formulas

```text
Next Index = (index + 1) % capacity

Previous Index = (index - 1 + capacity) % capacity

Front Index = head

Next Insertion Index = tail

Rear Index = (tail - 1) % capacity

Empty Condition = size == 0

Full Condition = size == capacity
```

---

## 4.3 Queue Simulation Template

```python
from collections import deque

queue = deque(range(n))

while queue:
    index = queue.popleft()

    if shouldContinue(index):
        queue.append(index + n)
```

The continuation condition must guarantee eventual termination.

---

## 4.4 Two-Queue Simulation Template

```python
from collections import deque

first = deque()
second = deque()

for i, participant in enumerate(participants):
    if participant == "A":
        first.append(i)
    else:
        second.append(i)

while first and second:
    a = first.popleft()
    b = second.popleft()

    if a < b:
        first.append(a + n)
    else:
        second.append(b + n)
```

### Important Observation

Each iteration eliminates one participant permanently.

Therefore, a simulation beginning with `n` participants requires at most `n - 1` elimination rounds.

---

## 4.5 Monotonic Decreasing Deque Template

Used to maintain the maximum element inside a sliding window.

```python
from collections import deque

maxDeque = deque()

for i, num in enumerate(nums):

    while maxDeque and nums[maxDeque[-1]] < num:
        maxDeque.pop()

    maxDeque.append(i)

    while maxDeque and maxDeque[0] < left:
        maxDeque.popleft()

    maximum = nums[maxDeque[0]]
```

Here, `left` represents the current valid window boundary.

### Important Rules

```text
Remove Smaller Values → Rear

Remove Expired Indices → Front

Retrieve Maximum → Front
```

---

## 4.6 Monotonic Increasing Deque Template

Used to maintain the minimum element inside a sliding window.

```python
from collections import deque

minDeque = deque()

for i, num in enumerate(nums):

    while minDeque and nums[minDeque[-1]] > num:
        minDeque.pop()

    minDeque.append(i)

    while minDeque and minDeque[0] < left:
        minDeque.popleft()

    minimum = nums[minDeque[0]]
```

### Important Rules

```text
Remove Greater Values → Rear

Remove Expired Indices → Front

Retrieve Minimum → Front
```

---

## 4.7 Fixed Sliding Window Maximum

```python
from collections import deque

def slidingWindowMaximum(nums, k):
    dq = deque()
    ans = []

    for i, num in enumerate(nums):

        while dq and nums[dq[-1]] < num:
            dq.pop()

        dq.append(i)

        if dq[0] <= i - k:
            dq.popleft()

        if i >= k - 1:
            ans.append(nums[dq[0]])

    return ans
```

---

## 4.8 Fixed Sliding Window Minimum

```python
from collections import deque

def slidingWindowMinimum(nums, k):
    dq = deque()
    ans = []

    for i, num in enumerate(nums):

        while dq and nums[dq[-1]] > num:
            dq.pop()

        dq.append(i)

        if dq[0] <= i - k:
            dq.popleft()

        if i >= k - 1:
            ans.append(nums[dq[0]])

    return ans
```

### Difference Between Maximum and Minimum Templates

| Requirement | Maximum Deque | Minimum Deque |
|---|---|---|
| Order | Decreasing | Increasing |
| Rear removal condition | `nums[dq[-1]] < num` | `nums[dq[-1]] > num` |
| Expiration condition | `dq[0] <= i - k` | `dq[0] <= i - k` |
| Retrieve answer | `nums[dq[0]]` | `nums[dq[0]]` |

---

## 4.9 Variable Sliding Window with Two Deques

```python
from collections import deque

def longestValidWindow(nums, limit):
    maxDeque = deque()
    minDeque = deque()

    left = 0
    maxLength = 0

    for right in range(len(nums)):

        while maxDeque and nums[maxDeque[-1]] < nums[right]:
            maxDeque.pop()

        maxDeque.append(right)

        while minDeque and nums[minDeque[-1]] > nums[right]:
            minDeque.pop()

        minDeque.append(right)

        while nums[maxDeque[0]] - nums[minDeque[0]] > limit:

            if maxDeque[0] == left:
                maxDeque.popleft()

            if minDeque[0] == left:
                minDeque.popleft()

            left += 1

        maxLength = max(maxLength, right - left + 1)

    return maxLength
```

---

## 4.10 Fixed vs Variable Sliding Window

| Feature | Fixed Sliding Window | Variable Sliding Window |
|---|---|---|
| Window size | Constant | Changes dynamically |
| Left pointer | Calculated or incremented once | Moves while invalid |
| Shrink condition | Window exceeds k | Problem-specific condition |
| Expired elements | At most one new expiration per step | Possibly multiple |
| Typical action | Record each window's answer | Update optimal length |
| Example | LC 239 | LC 1438 |

---

## 4.11 Monotonic Stack vs Monotonic Deque

| Feature | Monotonic Stack | Monotonic Deque |
|---|---|---|
| Insertion | Rear | Usually rear |
| Removal | Rear | Front and rear |
| Remove dominated elements | Yes | Yes |
| Remove expired indices from front | No | Yes |
| Next greater element | Suitable | Possible |
| Previous smaller element | Suitable | Possible |
| Sliding window maximum | Limited | Suitable |
| Sliding window minimum | Limited | Suitable |
| Typical complexity | O(n) | O(n) |

### Golden Rule

```text
Nearest Greater or Smaller → Monotonic Stack

Maximum or Minimum in a Moving Window → Monotonic Deque
```

---

## 4.12 Why is a Monotonic Deque O(n)?

A Monotonic Deque usually contains a `while` loop inside a `for` loop.

Each index is inserted exactly once and removed at most once.

An index may be removed from:

- The rear when a newer element dominates it.
- The front when it expires from the window.

Once removed, that index never enters the deque again.

```text
Total Insertions ≤ n

Total Rear Removals + Front Removals ≤ n

Total Deque Operations ≤ 2n

Time Complexity = O(n)
```

This is known as **Amortized Analysis**.

---

# 5. Python Concepts and Important Operations

## 5.1 Import Deque

```python
from collections import deque
```

## 5.2 Initialize a Deque

```python
dq = deque()
```

Initialize with existing values:

```python
dq = deque([10, 20, 30])
```

Initialize with indices:

```python
dq = deque(range(5))
```

```text
deque([0, 1, 2, 3, 4])
```

---

## 5.3 Insert at the Rear

```python
dq.append(10)
dq.append(20)
dq.append(30)
```

```text
deque([10, 20, 30])
```

---

## 5.4 Insert at the Front

```python
dq.appendleft(5)
```

```text
deque([5, 10, 20, 30])
```

---

## 5.5 Remove from the Front

```python
value = dq.popleft()
```

```text
value = 5

deque([10, 20, 30])
```

---

## 5.6 Remove from the Rear

```python
value = dq.pop()
```

```text
value = 30

deque([10, 20])
```

---

## 5.7 Access Front and Rear

```python
front = dq[0]
rear = dq[-1]
```

---

## 5.8 Check Whether a Deque is Empty

```python
if not dq:
    print("Empty")
```

---

## 5.9 Retrieve the Current Size

```python
size = len(dq)
```

---

## 5.10 Store and Retrieve Indices

```python
nums = [10, 20, 30]

dq = deque([0, 1, 2])

frontIndex = dq[0]
rearIndex = dq[-1]

frontValue = nums[dq[0]]
rearValue = nums[dq[-1]]
```

---

## 5.11 Store Tuples

```python
dq = deque()

dq.append((0, 10))
dq.append((1, 20))

index, value = dq.popleft()
```

---

## 5.12 Fixed Maximum Length

Python supports bounded deques.

```python
dq = deque(maxlen=3)

dq.append(1)
dq.append(2)
dq.append(3)
dq.append(4)
```

```text
deque([2, 3, 4])
```

When an additional element is inserted into a full bounded deque, an element is automatically discarded from the opposite end.

### Important Note

This behavior differs from LC 622, where insertion into a full queue must fail.

A bounded deque also cannot automatically manage monotonic window expiration because the number of candidates may be smaller than the window size.

---

## 5.13 Python List vs Deque

| Operation | List | Deque |
|---|---|---|
| Append rear | O(1) amortized | O(1) |
| Remove rear | O(1) amortized | O(1) |
| Insert front | O(n) | O(1) |
| Remove front | O(n) | O(1) |
| Access first element | O(1) | O(1) |
| Access last element | O(1) | O(1) |
| Access middle element | O(1) | O(n) worst case |

### Avoid Frequent Front Removal Using Lists

```python
queue = []

queue.append(10)
queue.append(20)

queue.pop(0)
```

### Preferred Implementation

```python
from collections import deque

queue = deque()

queue.append(10)
queue.append(20)

queue.popleft()
```

---

# 6. Problems Practiced

# Part 1 – Circular Queue

---

## 6.1 [622. Design Circular Queue](https://leetcode.com/problems/design-circular-queue/)

**Difficulty:** Medium

**Pattern:** Design | Circular Array | Modulo

### Problem Statement

Design a circular queue of fixed capacity `k` that follows FIFO ordering.

Implement the following operations without using a built-in queue.

| Operation | Description |
|---|---|
| `MyCircularQueue(k)` | Initialize a queue with capacity k |
| `enQueue(value)` | Insert an element |
| `deQueue()` | Remove the front element |
| `Front()` | Retrieve the front element |
| `Rear()` | Retrieve the rear element |
| `isEmpty()` | Check whether the queue is empty |
| `isFull()` | Check whether the queue is full |

### Example

```text
Capacity = 3

enQueue(1) → True
enQueue(2) → True
enQueue(3) → True
enQueue(4) → False

Rear() → 3

isFull() → True

deQueue() → True
enQueue(4) → True

Rear() → 4
```

### How to Identify

- Fixed-size storage.
- FIFO processing.
- Circular traversal.
- Reusing previously occupied positions.
- Constant-time insertion and deletion.

---

### Approach 1 – Brute Force Using Python List

#### Intuition

Use a normal Python list to simulate queue operations.

Insert elements at the end and remove elements from the beginning.

### Algorithm

1. Initialize an empty list.
2. Store the maximum capacity.
3. Use `append()` for insertion.
4. Use `pop(0)` for deletion.
5. Use the first and last indices for front and rear operations.

### Implementation

```python
class MyCircularQueue:

    def __init__(self, k: int):
        self.capacity = k
        self.queue = []

    def enQueue(self, value: int) -> bool:
        if self.isFull():
            return False

        self.queue.append(value)
        return True

    def deQueue(self) -> bool:
        if self.isEmpty():
            return False

        self.queue.pop(0)
        return True

    def Front(self) -> int:
        return self.queue[0] if self.queue else -1

    def Rear(self) -> int:
        return self.queue[-1] if self.queue else -1

    def isEmpty(self) -> bool:
        return len(self.queue) == 0

    def isFull(self) -> bool:
        return len(self.queue) == self.capacity
```

### Bottleneck

```text
Queue = [1, 2, 3, 4, 5]

After pop(0):

Queue = [2, 3, 4, 5]
```

Every remaining element shifts one position towards the beginning.

### Complexity

| Operation | Time |
|---|---|
| Initialization | O(1) |
| enQueue | O(1) amortized |
| deQueue | O(k) |
| Front | O(1) |
| Rear | O(1) |
| isEmpty | O(1) |
| isFull | O(1) |

**Space Complexity:** O(k)

---

### Approach 2 – Fixed-Size Circular Array

#### Intuition

Maintain pointers representing the logical front and next insertion position.

Whenever an element is removed, move the front pointer instead of physically shifting elements.

Use modulo arithmetic to wrap around the array and reuse available positions.

### Required Variables

| Variable | Purpose | Initial Value |
|---|---|---|
| `arr` | Fixed-size storage | `[0] * k` |
| `capacity` | Maximum queue size | k |
| `head` | Current front position | 0 |
| `tail` | Next insertion position | 0 |
| `size` | Number of active elements | 0 |

### Important Formulas

```text
Next Index = (index + 1) % capacity

Previous Index = (index - 1 + capacity) % capacity

Front Index = head

Rear Index = (tail - 1) % capacity

Empty = size == 0

Full = size == capacity
```

### Circular Movement

```text
Capacity = 3

(0 + 1) % 3 = 1

(1 + 1) % 3 = 2

(2 + 1) % 3 = 0
```

```text
0 → 1 → 2 → 0 → 1 → 2 → 0
```

### Operation 1 – Enqueue

1. Check whether the queue is full.
2. Return False if full.
3. Insert the value at the tail index.
4. Advance the tail circularly.
5. Increment the size.
6. Return True.

### Operation 2 – Dequeue

1. Check whether the queue is empty.
2. Return False if empty.
3. Advance the head circularly.
4. Decrement the size.
5. Return True.

### Operation 3 – Front

Return the element at the head index when the queue is non-empty.

### Operation 4 – Rear

Return the element immediately before the tail position when the queue is non-empty.

### Optimal Implementation

```python
class MyCircularQueue:

    def __init__(self, k: int):
        self.capacity = k
        self.arr = [0] * k
        self.head = 0
        self.tail = 0
        self.size = 0

    def enQueue(self, value: int) -> bool:
        if self.isFull():
            return False

        self.arr[self.tail] = value

        # Move to the next circular insertion position.
        self.tail = (self.tail + 1) % self.capacity
        self.size += 1

        return True

    def deQueue(self) -> bool:
        if self.isEmpty():
            return False

        # Remove logically without shifting elements.
        self.head = (self.head + 1) % self.capacity
        self.size -= 1

        return True

    def Front(self) -> int:
        if self.isEmpty():
            return -1

        return self.arr[self.head]

    def Rear(self) -> int:
        if self.isEmpty():
            return -1

        # Tail points one position beyond the rear element.
        return self.arr[(self.tail - 1) % self.capacity]

    def isEmpty(self) -> bool:
        return self.size == 0

    def isFull(self) -> bool:
        return self.size == self.capacity
```

### Dry Run

```text
Capacity = 3

Initial:

arr = [0, 0, 0]
head = 0
tail = 0
size = 0
```

| Operation | Physical Array | Head | Tail | Size | Return |
|---|---|---:|---:|---:|---|
| Initialize | [0,0,0] | 0 | 0 | 0 | None |
| enQueue(1) | [1,0,0] | 0 | 1 | 1 | True |
| enQueue(2) | [1,2,0] | 0 | 2 | 2 | True |
| enQueue(3) | [1,2,3] | 0 | 0 | 3 | True |
| enQueue(4) | [1,2,3] | 0 | 0 | 3 | False |
| Rear() | [1,2,3] | 0 | 0 | 3 | 3 |
| isFull() | [1,2,3] | 0 | 0 | 3 | True |
| deQueue() | [1,2,3] | 1 | 0 | 2 | True |
| enQueue(4) | [4,2,3] | 1 | 1 | 3 | True |
| Front() | [4,2,3] | 1 | 1 | 3 | 2 |
| Rear() | [4,2,3] | 1 | 1 | 3 | 4 |

### Detailed Explanation

#### Insert 1, 2 and 3

```text
Physical Array = [1, 2, 3]

Logical Queue = [1, 2, 3]

head = 0
tail = 0
size = 3
```

The tail wraps around after reaching the last index.

#### Remove the Front Element

```text
head = (0 + 1) % 3 = 1

size = 2
```

```text
Physical Array = [1, 2, 3]

Logical Queue = [2, 3]
```

Index 0 is now available for reuse.

#### Insert 4

```text
arr[0] = 4

tail = (0 + 1) % 3 = 1

size = 3
```

```text
Physical Array = [4, 2, 3]

Logical Queue = [2, 3, 4]

Front = 2

Rear = 4
```

### Why Maintain a Separate Size Variable?

An empty queue and a full queue can both have `head == tail`.

#### Empty Queue

```text
head = 0
tail = 0
size = 0
```

#### Full Queue

```text
head = 0
tail = 0
size = 3
```

The size variable distinguishes these two states.

### Why Don't We Physically Remove Elements?

The head pointer identifies the first active element.

Moving the head logically removes the previous front element.

Its position becomes available for future insertion.

### Why Does Tail Point to the Next Insertion Position?

After inserting an element, the tail pointer advances immediately.

Therefore:

```text
Next Insertion Index = tail

Last Inserted Index = (tail - 1) % capacity
```

### Why Does `arr[tail - 1]` Also Work in Python?

Python supports negative indexing.

```text
tail = 0

arr[tail - 1] = arr[-1]
```

This retrieves the final element of the physical array.

Modulo makes the circular indexing behavior explicit.

### Why Can't We Use Zero to Identify Empty Positions?

Zero is a valid input value.

The size variable determines whether the queue contains active elements.

---

### Approach 3 – Circular Queue Without a Tail Pointer

#### Intuition

The tail position can be calculated using the head and current size.

### Important Formulas

```text
Next Insertion Index = (head + size) % capacity

Rear Index = (head + size - 1) % capacity
```

### Implementation

```python
class MyCircularQueue:

    def __init__(self, k: int):
        self.capacity = k
        self.arr = [0] * k
        self.head = 0
        self.size = 0

    def enQueue(self, value: int) -> bool:
        if self.isFull():
            return False

        tail = (self.head + self.size) % self.capacity

        self.arr[tail] = value
        self.size += 1

        return True

    def deQueue(self) -> bool:
        if self.isEmpty():
            return False

        self.head = (self.head + 1) % self.capacity
        self.size -= 1

        return True

    def Front(self) -> int:
        if self.isEmpty():
            return -1

        return self.arr[self.head]

    def Rear(self) -> int:
        if self.isEmpty():
            return -1

        rear = (self.head + self.size - 1) % self.capacity

        return self.arr[rear]

    def isEmpty(self) -> bool:
        return self.size == 0

    def isFull(self) -> bool:
        return self.size == self.capacity
```

### Important Invariant

```text
tail = (head + size) % capacity
```

This relationship remains valid after every successful enqueue and dequeue.

### Edge Cases

| Scenario | Expected Behavior |
|---|---|
| Empty queue | Front and Rear return -1 |
| Dequeue from empty queue | False |
| Enqueue into full queue | False |
| Capacity equals one | Head and tail may remain equal |
| Insert zero | Zero is stored normally |
| Duplicate values | Each insertion is independent |
| Remove all elements | Size becomes zero |
| Tail reaches final position | Wrap around to index zero |
| Head reaches final position | Wrap around to index zero |
| Repeated insertion and deletion | Previously occupied positions are reused |

### Complexity Comparison

| Operation | Normal List | Circular Array |
|---|---|---|
| Initialization | O(1) | O(k) |
| enQueue | O(1) amortized | O(1) |
| deQueue | O(k) | O(1) |
| Front | O(1) | O(1) |
| Rear | O(1) | O(1) |
| isEmpty | O(1) | O(1) |
| isFull | O(1) | O(1) |
| Space | O(k) | O(k) |

### Key Takeaway

```text
Head → Current Front

Tail → Next Insertion Position

Size → Number of Active Elements

Enqueue → Insert, Move Tail, Increase Size

Dequeue → Move Head, Decrease Size

Circular Movement → Modulo
```

---

# Part 2 – Queue Simulation

---

## 6.2 [649. Dota2 Senate](https://leetcode.com/problems/dota2-senate/)

**Difficulty:** Medium

**Pattern:** Queue Simulation | Two Queues | Greedy

### Problem Statement

There are two parties in a senate:

- `R` represents Radiant.
- `D` represents Dire.

Senators participate in voting rounds according to their original order.

Each active senator can permanently ban an opposing senator.

A party wins when every remaining active senator belongs to that party.

Return `"Radiant"` or `"Dire"`.

### Example 1

```text
Input = "RD"

Output = "Radiant"
```

Radiant acts first and bans Dire.

### Example 2

```text
Input = "RDD"

Output = "Dire"
```

| Senator | Action |
|---|---|
| R at index 0 | Bans D at index 1 |
| D at index 1 | Skipped |
| D at index 2 | Bans R at index 0 |

Only Dire remains.

---

### How to Identify

| Observation | Pattern |
|---|---|
| Senators act in order | FIFO |
| Earliest active senator acts first | Queue |
| Multiple rounds | Queue Simulation |
| Two opposing parties | Two Queues |
| Original order determines priority | Store indices |
| Surviving senator participates again | Re-enqueue |
| Eliminate earliest opponent | Greedy |

---

### Approach 1 – Brute Force Simulation

#### Intuition

Simulate each senator's turn explicitly.

For every active senator, search for the next active opponent and remove that opponent from future rounds.

### Algorithm

1. Convert the input into a mutable list.
2. Count active senators from each party.
3. Traverse active senators circularly.
4. Search for the next opposing senator and ban them.
5. Continue until one party has no remaining senators.

### Implementation

```python
class Solution:
    def predictPartyVictory(self, senate: str) -> str:
        senators = list(senate)
        n = len(senators)

        radiant = senators.count("R")
        dire = senators.count("D")

        i = 0

        while radiant and dire:
            if senators[i] is not None:
                opponent = "D" if senators[i] == "R" else "R"

                j = (i + 1) % n

                while senators[j] != opponent:
                    j = (j + 1) % n

                senators[j] = None

                if opponent == "R":
                    radiant -= 1
                else:
                    dire -= 1

            i = (i + 1) % n

        return "Radiant" if radiant else "Dire"
```

### Bottleneck

Searching for an opposing senator can require traversing the remaining sequence repeatedly.

**Time Complexity:** O(n²)

**Space Complexity:** O(n)

---

### Approach 2 – Two Queues Using Python Lists

Store indices separately for Radiant and Dire senators.

```python
class Solution:
    def predictPartyVictory(self, senate: str) -> str:
        n = len(senate)
        radiant = []
        dire = []

        for i, party in enumerate(senate):
            if party == "R":
                radiant.append(i)
            else:
                dire.append(i)

        while radiant and dire:
            r = radiant.pop(0)
            d = dire.pop(0)

            if r < d:
                radiant.append(r + n)
            else:
                dire.append(d + n)

        return "Radiant" if radiant else "Dire"
```

### Bottleneck

Although the simulation logic is efficient, `pop(0)` takes O(n) time because Python shifts the remaining elements.

**Time Complexity:** O(n²)

**Space Complexity:** O(n)

---

### Approach 3 – Two Deques + Greedy

#### Intuition

Maintain two queues containing the scheduled voting indices of each party.

The senator with the smaller index votes first and eliminates the opposing senator.

The surviving senator receives another opportunity in the next round.

### Required Data Structures

| Queue | Purpose |
|---|---|
| `radiant` | Store Radiant voting indices |
| `dire` | Store Dire voting indices |

### Important Formula

```text
Next Voting Index = Current Index + n
```

### Algorithm

1. Initialize two empty deques.
2. Store each senator's index in the corresponding party's deque.
3. Remove the earliest senator from both queues.
4. Compare their voting indices.
5. Reinsert the senator with the smaller index using `index + n`.
6. Continue until one queue becomes empty.

### Optimal Implementation

```python
from collections import deque


class Solution:
    def predictPartyVictory(self, senate: str) -> str:
        n = len(senate)
        radiant, dire = deque(), deque()

        for i, party in enumerate(senate):
            if party == "R":
                radiant.append(i)
            else:
                dire.append(i)

        while radiant and dire:
            r = radiant.popleft()
            d = dire.popleft()

            # Earlier senator survives and votes next round.
            if r < d:
                radiant.append(r + n)
            else:
                dire.append(d + n)

        return "Radiant" if radiant else "Dire"
```

### Dry Run 1 – Multiple Rounds

```text
senate = "RDDRRD"

Index   = [0, 1, 2, 3, 4, 5]
Senator = [R, D, D, R, R, D]

n = 6

Radiant Queue = [0,3,4]
Dire Queue = [1,2,5]
```

| Iteration | R | D | Winner | Reinsert | Radiant Queue | Dire Queue |
|---|---:|---:|---|---|---|---|
| Initial | — | — | — | — | [0,3,4] | [1,2,5] |
| 1 | 0 | 1 | R | 0 + 6 = 6 | [3,4,6] | [2,5] |
| 2 | 3 | 2 | D | 2 + 6 = 8 | [4,6] | [5,8] |
| 3 | 4 | 5 | R | 4 + 6 = 10 | [6,10] | [8] |
| 4 | 6 | 8 | R | 6 + 6 = 12 | [10,12] | [] |

### Detailed Explanation

#### Iteration 1

```text
Radiant Index = 0
Dire Index = 1

0 < 1

Radiant bans Dire.

Next Radiant Turn = 0 + 6 = 6

Radiant = [3,4,6]
Dire = [2,5]
```

#### Iteration 2

```text
Radiant Index = 3
Dire Index = 2

3 > 2

Dire bans Radiant.

Next Dire Turn = 2 + 6 = 8

Radiant = [4,6]
Dire = [5,8]
```

#### Iteration 3

```text
Radiant Index = 4
Dire Index = 5

4 < 5

Radiant bans Dire.

Next Radiant Turn = 4 + 6 = 10

Radiant = [6,10]
Dire = [8]
```

#### Iteration 4

```text
Radiant Index = 6
Dire Index = 8

6 < 8

Radiant bans Dire.

Radiant = [10,12]
Dire = []

Output = "Radiant"
```

### Dry Run 2 – Dire Wins

```text
senate = "RDD"

n = 3

Radiant = [0]
Dire = [1,2]
```

| Iteration | R | D | Winner | Radiant Queue | Dire Queue |
|---|---:|---:|---|---|---|
| Initial | — | — | — | [0] | [1,2] |
| 1 | 0 | 1 | R | [3] | [2] |
| 2 | 3 | 2 | D | [] | [5] |

```text
Output = "Dire"
```

---

### Why Can't We Simply Count Senators?

```text
Input = "RD"

Radiant Count = 1
Dire Count = 1

Winner = Radiant
```

```text
Input = "DR"

Radiant Count = 1
Dire Count = 1

Winner = Dire
```

The voting order determines which senator gets the first opportunity to eliminate an opponent.

### Why Use Two Queues?

A single queue containing all senators would require additional information or searching to identify the next opposing senator.

Two queues provide immediate access to the earliest candidate from each party.

### Why Store Indices?

Indices represent the chronological order of voting opportunities.

They allow us to determine which senator acts first.

### Why Ban the Earliest Opposing Senator?

The earliest opponent poses the most immediate threat.

Banning that opponent prevents the earliest possible opposing action and gives the current party the best opportunity to preserve its senators.

### Why Add `n` to the Surviving Senator's Index?

```text
Original Index = 0

n = 6

Round 1 → 0

Round 2 → 6

Round 3 → 12
```

Adding `n` preserves the senator's relative position in the next voting round.

### Why Can't We Use Modulo?

Modulo would map future voting positions back into the original index range.

This could incorrectly allow a senator to act again before other pending senators complete their turns.

| Operation | Purpose |
|---|---|
| `index % n` | Reuse a physical array position |
| `index + n` | Schedule a future turn |

### Can We Use an Increasing Counter Instead?

Yes.

Assigning a new index greater than every previously assigned index also preserves chronological voting order.

```python
nextTurn = len(senate)

while radiant and dire:
    r = radiant.popleft()
    d = dire.popleft()

    if r < d:
        radiant.append(nextTurn)
    else:
        dire.append(nextTurn)

    nextTurn += 1
```

Using `index + n` directly represents the next scheduled voting round.

### Why is the Time Complexity O(n)?

Every iteration performs:

```text
Two removals

One reinsertion

One permanent elimination
```

The total number of active senators decreases by one during every iteration.

```text
Maximum Iterations = n - 1

Queue Operations Per Iteration = O(1)

Total Time Complexity = O(n)
```

### Edge Cases

| Input | Output |
|---|---|
| `"R"` | `"Radiant"` |
| `"D"` | `"Dire"` |
| `"RRRR"` | `"Radiant"` |
| `"DDDD"` | `"Dire"` |
| `"RD"` | `"Radiant"` |
| `"DR"` | `"Dire"` |
| `"RDRD"` | `"Radiant"` |
| `"RDD"` | `"Dire"` |
| `"RDDRRD"` | `"Radiant"` |
| `"RRDDD"` | `"Radiant"` |
| `"DDRR"` | `"Dire"` |

### Complexity Comparison

| Approach | Time | Auxiliary Space |
|---|---|---|
| Direct Simulation | O(n²) | O(n) |
| Two Python Lists | O(n²) | O(n) |
| Two Deques | O(n) | O(n) |

### Key Takeaway

```text
Two Parties → Two Queues

Original Order Matters → Store Indices

Smaller Index → Acts First

Larger Index → Eliminated

Surviving Senator → Re-enqueue

Next Turn → Index + n

One Empty Queue → Opposite Party Wins
```

---

# Part 3 – Monotonic Deque

---

## 6.3 [1438. Longest Continuous Subarray With Absolute Diff Less Than or Equal to Limit](https://leetcode.com/problems/longest-continuous-subarray-with-absolute-diff-less-than-or-equal-to-limit/)

**Difficulty:** Medium

**Pattern:** Variable Sliding Window | Two Monotonic Deques

### Problem Statement

Given an integer array `nums` and an integer `limit`, return the length of the longest continuous subarray where the absolute difference between any two elements is less than or equal to `limit`.

### Example 1

```text
Input: nums = [8,2,4,7]

limit = 4

Output = 2
```

| Subarray | Maximum | Minimum | Difference | Valid |
|---|---:|---:|---:|---|
| [8] | 8 | 8 | 0 | ✅ |
| [8,2] | 8 | 2 | 6 | ❌ |
| [8,2,4] | 8 | 2 | 6 | ❌ |
| [8,2,4,7] | 8 | 2 | 6 | ❌ |
| [2] | 2 | 2 | 0 | ✅ |
| [2,4] | 4 | 2 | 2 | ✅ |
| [2,4,7] | 7 | 2 | 5 | ❌ |
| [4] | 4 | 4 | 0 | ✅ |
| [4,7] | 7 | 4 | 3 | ✅ |
| [7] | 7 | 7 | 0 | ✅ |

```text
Longest Valid Subarrays = [2,4] and [4,7]

Output = 2
```

### Example 2

```text
Input: nums = [10,1,2,4,7,2]

limit = 5

Output = 4
```

```text
Longest Valid Window = [2,4,7,2]

Maximum = 7

Minimum = 2

Difference = 7 - 2 = 5

5 <= 5 → Valid
```

### How to Identify

| Keyword | Observation |
|---|---|
| Longest continuous subarray | Variable Sliding Window |
| Absolute difference between any two elements | Maximum − Minimum |
| Maintain maximum | Decreasing Deque |
| Maintain minimum | Increasing Deque |
| Remove expired elements | Remove from front |
| Remove dominated candidates | Remove from rear |

---

### Important Mathematical Observation

The maximum absolute difference between any two elements in a window is always equal to:

```text
Maximum Absolute Difference = max(window) - min(window)
```

### Example

```text
Window = [2,4,7,2]

|2 - 4| = 2
|2 - 7| = 5
|4 - 7| = 3
|7 - 2| = 5

Maximum Absolute Difference = 5
```

```text
Maximum = 7

Minimum = 2

Maximum - Minimum = 5
```

Every other pair of elements has an absolute difference less than or equal to this value.

---

### Approach 1 – Brute Force

#### Intuition

Generate every possible subarray while maintaining its running maximum and minimum.

### Algorithm

1. Initialize the maximum length to zero.
2. Traverse every possible starting index.
3. Expand the subarray using an inner loop.
4. Maintain the running maximum and minimum.
5. Update the maximum length whenever the difference is valid.

### Implementation

```python
class Solution:
    def longestSubarray(self, nums: list[int], limit: int) -> int:
        n = len(nums)
        maxLength = 0

        for i in range(n):
            currentMin = nums[i]
            currentMax = nums[i]

            for j in range(i, n):
                currentMin = min(currentMin, nums[j])
                currentMax = max(currentMax, nums[j])

                if currentMax - currentMin > limit:
                    break

                maxLength = max(maxLength, j - i + 1)

        return maxLength
```

### Why Can We Break Early?

Expanding a subarray can only increase or preserve its range.

Once a subarray becomes invalid, adding more elements cannot restore validity for that starting index.

**Time Complexity:** O(n²)

**Auxiliary Space:** O(1)

---

### Approach 2 – Sliding Window Using a Single Normal Deque

Maintain all elements of the current window inside a deque.

Calculate the maximum and minimum whenever the window needs to be validated.

### Implementation

```python
from collections import deque


class Solution:
    def longestSubarray(self, nums: list[int], limit: int) -> int:
        window = deque()
        maxLength = 0

        for num in nums:
            window.append(num)

            while max(window) - min(window) > limit:
                window.popleft()

            maxLength = max(maxLength, len(window))

        return maxLength
```

### Bottleneck

Both `max(window)` and `min(window)` require traversing the current window.

When the window is large, these repeated calculations can produce quadratic time complexity.

**Time Complexity:** O(n²)

**Auxiliary Space:** O(n)

---

### Approach 3 – Variable Sliding Window + Two Monotonic Deques

#### Intuition

Maintain the current window's maximum and minimum using two independent monotonic deques.

This allows both extreme values to be retrieved in O(1) time.

### Required Data Structures

| Deque | Order of Values | Purpose |
|---|---|---|
| `maxDeque` | Non-increasing | Maintain maximum |
| `minDeque` | Non-decreasing | Maintain minimum |

Both deques store indices.

### Important Formulas

```text
Current Maximum = nums[maxDeque[0]]

Current Minimum = nums[minDeque[0]]

Valid Window:
Current Maximum - Current Minimum <= limit

Invalid Window:
Current Maximum - Current Minimum > limit

Window Length = right - left + 1
```

---

### Step 1 – Expand the Window

Traverse the array using the right pointer.

#### Maintain the Maximum Deque

Remove smaller elements from the rear.

```python
while maxDeque and nums[maxDeque[-1]] < nums[right]:
    maxDeque.pop()

maxDeque.append(right)
```

#### Maintain the Minimum Deque

Remove greater elements from the rear.

```python
while minDeque and nums[minDeque[-1]] > nums[right]:
    minDeque.pop()

minDeque.append(right)
```

---

### Step 2 – Shrink the Window

While the maximum difference exceeds the given limit:

1. Remove the front of the maximum deque if its index equals `left`.
2. Remove the front of the minimum deque if its index equals `left`.
3. Increment the left pointer.
4. Repeat until the window becomes valid.

```python
while nums[maxDeque[0]] - nums[minDeque[0]] > limit:

    if maxDeque[0] == left:
        maxDeque.popleft()

    if minDeque[0] == left:
        minDeque.popleft()

    left += 1
```

---

### Step 3 – Update Maximum Length

```python
maxLength = max(maxLength, right - left + 1)
```

Only valid windows contribute to the answer.

---

### Optimal Implementation

```python
from collections import deque


class Solution:
    def longestSubarray(self, nums: list[int], limit: int) -> int:
        maxDeque = deque()
        minDeque = deque()

        left = 0
        maxLength = 0

        for right in range(len(nums)):

            # Maintain decreasing order for window maximum.
            while maxDeque and nums[maxDeque[-1]] < nums[right]:
                maxDeque.pop()

            maxDeque.append(right)

            # Maintain increasing order for window minimum.
            while minDeque and nums[minDeque[-1]] > nums[right]:
                minDeque.pop()

            minDeque.append(right)

            # Shrink until the window becomes valid.
            while nums[maxDeque[0]] - nums[minDeque[0]] > limit:

                if maxDeque[0] == left:
                    maxDeque.popleft()

                if minDeque[0] == left:
                    minDeque.popleft()

                left += 1

            maxLength = max(maxLength, right - left + 1)

        return maxLength
```

---

### Dry Run 1

```text
nums  = [8, 2, 4, 7]
index = [0, 1, 2, 3]

limit = 4

left = 0
maxLength = 0

maxDeque = []
minDeque = []
```

The following table displays deque indices after restoring window validity.

| Right | Value | Left | Max Deque | Min Deque | Valid Window | Max Length |
|---:|---:|---:|---|---|---|---:|
| 0 | 8 | 0 | [0] | [0] | [8] | 1 |
| 1 | 2 | 1 | [1] | [1] | [2] | 1 |
| 2 | 4 | 1 | [2] | [1,2] | [2,4] | 2 |
| 3 | 7 | 2 | [3] | [2,3] | [4,7] | 2 |

### Detailed Explanation

#### Iteration 1 – Insert 8

```text
right = 0

maxDeque = [0] → Values = [8]
minDeque = [0] → Values = [8]

Maximum = 8
Minimum = 8

Difference = 8 - 8 = 0

0 <= 4 → Valid

Window = [8]

maxLength = 1
```

#### Iteration 2 – Insert 2

```text
right = 1

maxDeque = [0,1] → Values = [8,2]
minDeque = [1]   → Values = [2]

Difference = 8 - 2 = 6

6 > 4 → Invalid
```

Shrink the window.

```text
maxDeque[0] == left

Remove index 0 from maxDeque.

left = 1

maxDeque = [1] → Values = [2]
minDeque = [1] → Values = [2]

Difference = 2 - 2 = 0

Window = [2]

maxLength = 1
```

#### Iteration 3 – Insert 4

```text
right = 2
```

Remove `2` from the maximum deque because `4` is greater and appears later.

```text
maxDeque = [2]   → Values = [4]
minDeque = [1,2] → Values = [2,4]

Difference = 4 - 2 = 2

2 <= 4 → Valid

Window = [2,4]

maxLength = 2
```

#### Iteration 4 – Insert 7

```text
right = 3

maxDeque = [3]     → Values = [7]
minDeque = [1,2,3] → Values = [2,4,7]

Difference = 7 - 2 = 5

5 > 4 → Invalid
```

Shrink the window.

```text
minDeque[0] == left

Remove index 1 from minDeque.

left = 2

maxDeque = [3]   → Values = [7]
minDeque = [2,3] → Values = [4,7]

Difference = 7 - 4 = 3

3 <= 4 → Valid

Window = [4,7]

maxLength = 2
```

```text
Final Output = 2
```

---

### Dry Run 2

```text
nums  = [10, 1, 2, 4, 7, 2]
index = [ 0, 1, 2, 3, 4, 5]

limit = 5
```

The following table displays deque values after restoring window validity.

| Right | Value | Left | Max Deque | Min Deque | Difference | Max Length |
|---:|---:|---:|---|---|---:|---:|
| 0 | 10 | 0 | [10] | [10] | 0 | 1 |
| 1 | 1 | 1 | [1] | [1] | 0 | 1 |
| 2 | 2 | 1 | [2] | [1,2] | 1 | 2 |
| 3 | 4 | 1 | [4] | [1,2,4] | 3 | 3 |
| 4 | 7 | 2 | [7] | [2,4,7] | 5 | 3 |
| 5 | 2 | 2 | [7,2] | [2,2] | 5 | 4 |

```text
Longest Valid Window = [2,4,7,2]

Maximum = 7
Minimum = 2

Difference = 5

Final Output = 4
```

---

### Why Do We Need Two Deques?

Consider:

```text
nums = [8,2,4]
```

#### Maximum Deque

```text
Insert 8 → [8]

Insert 2 → [8,2]

Insert 4 → [8,4]
```

The maximum deque removes `2` because the newer value `4` dominates it as a maximum candidate.

However, `2` is still required as the minimum.

#### Minimum Deque

```text
Insert 8 → [8]

Insert 2 → [2]

Insert 4 → [2,4]
```

The minimum deque removes `8` because `2` dominates it as a minimum candidate.

However, `8` is still required as the maximum.

Maintaining both properties independently allows constant-time access to both extreme values.

---

### Why Is It Safe to Remove Smaller Elements from the Maximum Deque?

Consider:

```text
nums = [8,2,4]
```

Before inserting `4`:

```text
Maximum Deque Values = [8,2]
```

After inserting `4`:

```text
Maximum Deque Values = [8,4]
```

The element `4` is greater than `2` and appears later.

Every future window that still contains `2` will also contain `4`.

Therefore, `2` cannot become the maximum of such a window.

The same reasoning applies in reverse to the minimum deque.

---

### Why Use `while` Instead of `if` When Shrinking?

Consider:

```text
nums = [1,2,3,10]

limit = 4
```

| Window | Maximum | Minimum | Difference | Valid |
|---|---:|---:|---:|---|
| [1,2,3,10] | 10 | 1 | 9 | ❌ |
| [2,3,10] | 10 | 2 | 8 | ❌ |
| [3,10] | 10 | 3 | 7 | ❌ |
| [10] | 10 | 10 | 0 | ✅ |

Removing one element does not necessarily restore validity.

Continue shrinking until the condition is satisfied.

---

### Why Remove the Front Only When Its Index Equals Left?

The outgoing element may already have been removed from the rear because another element dominated it.

If it remains inside the deque, it must be at the front because indices are stored in increasing order.

---

### Why Update Maximum Length After Shrinking?

The window must satisfy the given limit before its length can contribute to the answer.

---

### Why Use `>` Instead of `>=`?

The problem allows the maximum absolute difference to equal the limit.

```text
Window = [2,4,7,2]

Limit = 5

Difference = 7 - 2 = 5

5 <= 5 → Valid
```

---

### How Are Duplicate Elements Handled?

Strict comparisons preserve equal values at different indices.

```python
nums[maxDeque[-1]] < nums[right]

nums[minDeque[-1]] > nums[right]
```

Non-strict comparisons also work when storing indices.

A newer equal element can replace an older equal candidate because it remains in the window longer.

---

### Complexity Analysis

Every index enters each deque once and leaves each deque at most once.

```text
Maximum Deque Insertions ≤ n

Maximum Deque Removals ≤ n

Minimum Deque Insertions ≤ n

Minimum Deque Removals ≤ n

Left Pointer Movements ≤ n

Right Pointer Movements = n
```

```text
Total Time Complexity = O(n)

Auxiliary Space = O(n)
```

### Edge Cases

| Input | Limit | Output |
|---|---:|---:|
| `[5]` | 0 | 1 |
| `[4,4,4,4]` | 0 | 4 |
| `[1,2,3,4,5]` | 2 | 3 |
| `[5,4,3,2,1]` | 2 | 3 |
| `[4,2,2,2,4,4,2,2]` | 0 | 3 |
| `[1,2,3,4,5]` | 10 | 5 |
| `[1,10,20,30]` | 2 | 1 |
| `[2,4,7,2]` | 5 | 4 |
| `[1,2,3,10]` | 4 | 3 |
| `[2,2,5,5,2]` | 3 | 5 |

### Complexity Comparison

| Approach | Time | Auxiliary Space |
|---|---|---|
| Brute Force | O(n²) | O(1) |
| Normal Deque + max/min | O(n²) | O(n) |
| Balanced BST / Multiset | O(n log n) | O(n) |
| Two Monotonic Deques | O(n) | O(n) |

### Key Takeaway

```text
Longest Continuous Subarray → Variable Sliding Window

Maximum Absolute Difference → Maximum - Minimum

Maintain Maximum → Decreasing Deque

Maintain Minimum → Increasing Deque

Invalid Window → Shrink Until Valid

Valid Window → Update Maximum Length
```

---

## 6.4 [239. Sliding Window Maximum](https://leetcode.com/problems/sliding-window-maximum/)

**Difficulty:** Hard

**Pattern:** Fixed Sliding Window | Monotonic Decreasing Deque

### Problem Statement

Given an integer array `nums` and a sliding window of size `k`, return the maximum element in every possible window as it moves from left to right.

### Example

```text
nums = [1,3,-1,-3,5,3,6,7]

k = 3

Output = [3,3,5,5,6,7]
```

### Example Explanation

| Window Indices | Window Elements | Maximum |
|---|---|---:|
| 0–2 | [1,3,-1] | 3 |
| 1–3 | [3,-1,-3] | 3 |
| 2–4 | [-1,-3,5] | 5 |
| 3–5 | [-3,5,3] | 5 |
| 4–6 | [5,3,6] | 6 |
| 5–7 | [3,6,7] | 7 |

### How to Identify

| Keyword | Observation |
|---|---|
| Window of size k | Fixed Sliding Window |
| Maximum in every window | Monotonic Decreasing Deque |
| Remove expired elements | Remove from front |
| Remove smaller elements | Remove from rear |
| Track window boundaries | Store indices |

---

### Approach 1 – Brute Force

#### Intuition

Generate every possible window of size `k` and calculate its maximum element.

### Algorithm

1. Initialize an empty answer array.
2. Traverse every starting index from `0` to `n - k`.
3. Traverse the next `k` elements.
4. Calculate and append the maximum.
5. Return the answer array.

### Implementation

```python
class Solution:
    def maxSlidingWindow(self, nums: list[int], k: int) -> list[int]:
        n = len(nums)
        ans = []

        for i in range(n - k + 1):
            currentMax = nums[i]

            for j in range(i, i + k):
                currentMax = max(currentMax, nums[j])

            ans.append(currentMax)

        return ans
```

### Alternative Using Array Slicing

```python
class Solution:
    def maxSlidingWindow(self, nums: list[int], k: int) -> list[int]:
        ans = []

        for i in range(len(nums) - k + 1):
            ans.append(max(nums[i:i + k]))

        return ans
```

### Complexity

```text
Total Windows = n - k + 1

Elements Per Window = k

Time Complexity = O((n - k + 1) × k)

Upper Bound = O(n × k)
```

| Implementation | Auxiliary Space |
|---|---|
| Inner loop | O(1) |
| Array slicing | O(k) |

**Output Space:** O(n − k + 1)

### Bottleneck

Adjacent windows contain many overlapping elements.

Recalculating the maximum for every window repeats unnecessary work.

---

### Approach 2 – Max Heap with Lazy Deletion

#### Intuition

Use a max heap to retrieve the largest element.

Store values together with indices to identify expired candidates.

Python's standard min heap can simulate a max heap using negative values.

### Algorithm

1. Initialize an empty heap.
2. Insert the negative value and corresponding index.
3. Remove expired elements whenever they reach the heap root.
4. Retrieve the current maximum.
5. Append it once the first complete window is formed.

### Implementation

```python
import heapq


class Solution:
    def maxSlidingWindow(self, nums: list[int], k: int) -> list[int]:
        heap = []
        ans = []

        for i, num in enumerate(nums):
            heapq.heappush(heap, (-num, i))

            # Remove expired maximum candidates.
            while heap[0][1] <= i - k:
                heapq.heappop(heap)

            if i >= k - 1:
                ans.append(-heap[0][0])

        return ans
```

### Why Can the Heap Grow Beyond k?

Expired elements are removed only when they reach the root.

Smaller expired elements may remain inside the heap for many iterations.

### Complexity

**Time Complexity:** O(n log n) worst case

**Auxiliary Space:** O(n) worst case

---

### Approach 3 – Monotonic Decreasing Deque

#### Intuition

Whenever a greater element arrives, smaller elements appearing before it cannot become future maximum candidates while both remain in the window.

The newer element is greater and expires later.

Maintain a deque containing only potentially useful maximum candidates.

### Important Formulas

```text
Window Start = i - k + 1

Window End = i

Expired Index = i - k

First Complete Window = i >= k - 1

Total Windows = n - k + 1

Current Maximum = nums[maxDeque[0]]
```

---

### Step 1 – Remove Dominated Elements

Remove smaller values from the rear.

```python
while maxDeque and nums[maxDeque[-1]] < num:
    maxDeque.pop()
```

### Step 2 – Insert the Current Index

```python
maxDeque.append(i)
```

### Step 3 – Remove Expired Indices

The current window contains:

```text
[i - k + 1, i]
```

Any index smaller than the current window's starting index must be removed.

```python
if maxDeque[0] <= i - k:
    maxDeque.popleft()
```

### Equivalent Expiration Conditions

```text
maxDeque[0] < i - k + 1

maxDeque[0] <= i - k

i - maxDeque[0] >= k
```

### Step 4 – Record the Maximum

```python
if i >= k - 1:
    ans.append(nums[maxDeque[0]])
```

---

### Optimal Implementation

```python
from collections import deque


class Solution:
    def maxSlidingWindow(self, nums: list[int], k: int) -> list[int]:
        ans = []
        maxDeque = deque()

        for i, num in enumerate(nums):

            # Maintain decreasing order of maximum candidates.
            while maxDeque and nums[maxDeque[-1]] < num:
                maxDeque.pop()

            maxDeque.append(i)

            # Remove the index outside the current window.
            if i - maxDeque[0] >= k:
                maxDeque.popleft()

            # Store the maximum once the window is complete.
            if i >= k - 1:
                ans.append(nums[maxDeque[0]])

        return ans
```

---

### Dry Run 1

```text
nums  = [1, 3, -1, -3, 5, 3, 6, 7]
index = [0, 1,  2,  3, 4, 5, 6, 7]

k = 3

maxDeque = []
ans = []
```

| Index | Value | Rear Pops | Front Pops | Deque Indices | Deque Values | Answer |
|---:|---:|---|---|---|---|---|
| 0 | 1 | None | None | [0] | [1] | [] |
| 1 | 3 | 0 | None | [1] | [3] | [] |
| 2 | -1 | None | None | [1,2] | [3,-1] | [3] |
| 3 | -3 | None | None | [1,2,3] | [3,-1,-3] | [3,3] |
| 4 | 5 | 3,2,1 | None | [4] | [5] | [3,3,5] |
| 5 | 3 | None | None | [4,5] | [5,3] | [3,3,5,5] |
| 6 | 6 | 5,4 | None | [6] | [6] | [3,3,5,5,6] |
| 7 | 7 | 6 | None | [7] | [7] | [3,3,5,5,6,7] |

### Detailed Explanation

#### Iteration 1 – Insert 1

```text
i = 0

Deque Indices = [0]

Deque Values = [1]

Window Size = 1

Window is incomplete.

Answer = []
```

#### Iteration 2 – Insert 3

```text
i = 1

1 < 3 → Remove index 0.

Append index 1.

Deque Indices = [1]

Deque Values = [3]

Window Size = 2

Answer = []
```

#### Iteration 3 – Insert -1

```text
i = 2

3 < -1 → False

Append index 2.

Deque Indices = [1,2]

Deque Values = [3,-1]

Current Window = [1,3,-1]

Maximum = 3

Answer = [3]
```

#### Iteration 4 – Insert -3

```text
i = 3

-1 < -3 → False

Append index 3.

Deque Indices = [1,2,3]

Deque Values = [3,-1,-3]

Current Window = [3,-1,-3]

Maximum = 3

Answer = [3,3]
```

#### Iteration 5 – Insert 5

```text
i = 4

Current Deque Values = [3,-1,-3]

-3 < 5 → Remove index 3
-1 < 5 → Remove index 2
 3 < 5 → Remove index 1

Append index 4.

Deque Indices = [4]

Deque Values = [5]

Current Window = [-1,-3,5]

Maximum = 5

Answer = [3,3,5]
```

Index 1 is outside the new window, but it has already been removed during the rear removal operation.

#### Iteration 6 – Insert 3

```text
i = 5

5 < 3 → False

Append index 5.

Deque Indices = [4,5]

Deque Values = [5,3]

Current Window = [-3,5,3]

Maximum = 5

Answer = [3,3,5,5]
```

#### Iteration 7 – Insert 6

```text
i = 6

3 < 6 → Remove index 5
5 < 6 → Remove index 4

Append index 6.

Deque Indices = [6]

Deque Values = [6]

Current Window = [5,3,6]

Maximum = 6

Answer = [3,3,5,5,6]
```

#### Iteration 8 – Insert 7

```text
i = 7

6 < 7 → Remove index 6.

Append index 7.

Deque Indices = [7]

Deque Values = [7]

Current Window = [3,6,7]

Maximum = 7

Answer = [3,3,5,5,6,7]
```

```text
Final Output = [3,3,5,5,6,7]
```

---

### Dry Run 2 – Understanding Expired Indices

```text
nums  = [9,7,5,3,1]
index = [0,1,2,3,4]

k = 3
```

| Index | Value | Expired Index | Deque Indices | Deque Values | Answer |
|---:|---:|---|---|---|---|
| 0 | 9 | None | [0] | [9] | [] |
| 1 | 7 | None | [0,1] | [9,7] | [] |
| 2 | 5 | None | [0,1,2] | [9,7,5] | [9] |
| 3 | 3 | 0 | [1,2,3] | [7,5,3] | [9,7] |
| 4 | 1 | 1 | [2,3,4] | [5,3,1] | [9,7,5] |

### Detailed Explanation at Index 3

Before inserting `3`:

```text
Deque Indices = [0,1,2]

Deque Values = [9,7,5]
```

After inserting `3`:

```text
Deque Indices = [0,1,2,3]

Deque Values = [9,7,5,3]
```

Check expiration:

```text
i - maxDeque[0] >= k

3 - 0 >= 3

True
```

Remove index 0 from the front.

```text
Deque Indices = [1,2,3]

Deque Values = [7,5,3]

Current Window = [7,5,3]

Maximum = 7
```

```text
Final Output = [9,7,5]
```

---

### Why Use a Decreasing Deque?

The maximum candidate remains at the front.

Retrieving the maximum takes O(1) time.

### Why Remove Smaller Elements Permanently?

Consider:

```text
Current Deque Values = [8,6,4,2]

Incoming Value = 10
```

The incoming value is greater than every existing candidate and appears later.

```text
Remove 2
Remove 4
Remove 6
Remove 8

Updated Deque Values = [10]
```

None of those previous values can become a future window maximum before they expire.

### Why Use `while` for Rear Removal?

One incoming value can dominate multiple existing candidates.

All dominated candidates must be removed to preserve monotonic order.

### Why Is `if` Sufficient for Front Removal?

The fixed-size window moves exactly one position during each iteration.

Therefore, at most one new index expires.

The deque was already cleaned during the previous iteration.

### Why Use `i >= k - 1`?

Array indexing starts at zero.

```text
k = 3

i = 0 → Window Size = 1

i = 1 → Window Size = 2

i = 2 → Window Size = 3
```

The first complete window ends at index `k - 1`.

### Why Initialize `ans = []`?

Each complete window contributes one answer.

```text
Total Answers = n - k + 1
```

Initializing an array with `n` zeros and subsequently using `append()` would introduce unnecessary elements.

### How Are Duplicate Maximums Handled?

Consider:

```text
nums = [5,5,5]

k = 2
```

Using a strict comparison:

```python
while dq and nums[dq[-1]] < num:
    dq.pop()
```

Equal candidates are preserved.

Using a non-strict comparison:

```python
while dq and nums[dq[-1]] <= num:
    dq.pop()
```

Older equal candidates are removed.

Both approaches are correct when storing indices.

```text
Output = [5,5]
```

---

### Complexity Analysis

```text
Each index is inserted exactly once.

Each index is removed at most once.

Total Insertions ≤ n

Total Removals ≤ n

Time Complexity = O(n)
```

### Why is Auxiliary Space O(k)?

Consider a strictly decreasing array.

```text
nums = [9,8,7,6,5]

k = 3
```

All elements in the current window may remain useful maximum candidates.

```text
Deque Values = [9,8,7]
```

The deque contains at most `k` active indices after removing expired elements.

When insertion happens first, it may temporarily contain `k + 1` indices.

```text
Auxiliary Space = O(k)

Output Space = O(n - k + 1)
```

### Edge Cases

| Input | k | Output |
|---|---:|---|
| `[1]` | 1 | `[1]` |
| `[4,2,7,1]` | 1 | `[4,2,7,1]` |
| `[4,2,7,1]` | 4 | `[7]` |
| `[1,2,3,4,5]` | 3 | `[3,4,5]` |
| `[9,7,5,3,1]` | 3 | `[9,7,5]` |
| `[5,5,5,5]` | 2 | `[5,5,5]` |
| `[-4,-2,-5,-1]` | 2 | `[-2,-2,-1]` |
| `[4,4,2,4,1]` | 3 | `[4,4,4]` |
| `[10,2,3,4]` | 3 | `[10,4]` |
| `[8,6,4,2,10]` | 4 | `[8,10]` |

### Complexity Comparison

| Approach | Time | Auxiliary Space |
|---|---|---|
| Brute Force | O(n × k) | O(1) |
| Array Slicing | O(n × k) | O(k) |
| Balanced BST / Multiset | O(n log(k + 1)) | O(k) |
| Max Heap with Lazy Deletion | O(n log n) | O(n) |
| Monotonic Deque | O(n) | O(k) |

### Key Takeaway

```text
Fixed Window Maximum → Decreasing Deque

Remove Smaller Candidates → Rear

Remove Expired Indices → Front

Retrieve Maximum → Front

First Complete Window → k - 1

Total Answers → n - k + 1
```

---

# 7. Important Python Tricks

## 7.1 Use Deque Instead of List for FIFO Processing

### Avoid

```python
queue = []

queue.append(10)
queue.pop(0)
```

### Preferred

```python
from collections import deque

queue = deque()

queue.append(10)
queue.popleft()
```

`pop(0)` takes O(n), while `popleft()` takes O(1).

---

## 7.2 Initialize Multiple Deques

```python
from collections import deque

maxDeque, minDeque = deque(), deque()
```

```python
radiant, dire = deque(), deque()
```

Each variable must reference a separate deque.

### Incorrect

```python
maxDeque = minDeque = deque()
```

Both variables would reference the same object.

---

## 7.3 Initialize a Deque with Indices

```python
dq = deque(range(len(nums)))
```

---

## 7.4 Use Enumerate for Index and Value

```python
for i, num in enumerate(nums):
    print(i, num)
```

Useful when both the index and value are required.

---

## 7.5 Retrieve Front and Rear Values Using Indices

```python
frontValue = nums[dq[0]]
rearValue = nums[dq[-1]]
```

---

## 7.6 Remove Dominated Elements

### Maintain Maximum

```python
while dq and nums[dq[-1]] < num:
    dq.pop()
```

### Maintain Minimum

```python
while dq and nums[dq[-1]] > num:
    dq.pop()
```

---

## 7.7 Remove Expired Elements

### Fixed Window

```python
if dq and dq[0] <= i - k:
    dq.popleft()
```

### Variable Window

```python
while dq and dq[0] < left:
    dq.popleft()
```

---

## 7.8 Circular Indexing

```python
nextIndex = (index + 1) % capacity
```

```python
previousIndex = (index - 1) % capacity
```

For languages where negative remainders are possible:

```python
previousIndex = (index - 1 + capacity) % capacity
```

---

## 7.9 Calculate Tail Without Maintaining a Tail Variable

```python
tail = (head + size) % capacity
```

```python
rear = (head + size - 1) % capacity
```

---

## 7.10 Access the ith Logical Queue Element

```python
value = arr[(head + i) % capacity]
```

Valid when:

```text
0 <= i < size
```

---

## 7.11 Return Boolean Expressions Directly

### Unnecessary

```python
if self.size == 0:
    return True

return False
```

### Preferred

```python
return self.size == 0
```

---

## 7.12 Convert Deque to List for Debugging

```python
print(list(dq))
```

To view the corresponding values when storing indices:

```python
print([nums[i] for i in dq])
```

Use these only for debugging because converting a deque into a list requires linear time.

---

## 7.13 Rotate a Deque

```python
dq = deque([1, 2, 3, 4])

dq.rotate(1)
```

```text
deque([4,1,2,3])
```

```python
dq.rotate(-1)
```

```text
deque([1,2,3,4])
```

A one-position rotation is useful in certain queue simulation problems.

---

## 7.14 Short-Circuit Evaluation

```python
while dq and nums[dq[-1]] < num:
    dq.pop()
```

Python evaluates the first condition before accessing the rear element.

If the deque is empty, the second condition is skipped.

---

# 8. Common Mistakes

## Mistake 1 – Using `pop(0)` for Frequent Queue Operations

### Incorrect for Efficient FIFO Processing

```python
queue.pop(0)
```

### Correct

```python
queue.popleft()
```

Python lists require shifting remaining elements when removing from the beginning.

---

## Mistake 2 – Confusing FIFO and LIFO

```python
dq.pop()
```

Removes the most recently inserted rear element.

```python
dq.popleft()
```

Removes the earliest element inserted at the rear.

---

## Mistake 3 – Forgetting Modulo in Circular Queues

### Incorrect

```python
self.tail += 1
```

### Correct

```python
self.tail = (self.tail + 1) % self.capacity
```

---

## Mistake 4 – Confusing Tail with Rear

When tail represents the next insertion position:

### Incorrect

```python
return self.arr[self.tail]
```

### Correct

```python
return self.arr[(self.tail - 1) % self.capacity]
```

---

## Mistake 5 – Using Head Equals Tail to Identify an Empty Queue

```text
head == tail
```

This can represent both an empty queue and a full queue.

Use a separate size variable.

```python
return self.size == 0
```

```python
return self.size == self.capacity
```

---

## Mistake 6 – Using the Physical Array Length as the Active Queue Size

A fixed-size array always has the same allocated length.

```python
len(self.arr)
```

This returns the capacity.

Use:

```python
self.size
```

To retrieve the current number of active elements.

---

## Mistake 7 – Physically Shifting Elements During Dequeue

### Incorrect

```python
self.arr.pop(0)
```

### Correct

```python
self.head = (self.head + 1) % self.capacity
self.size -= 1
```

---

## Mistake 8 – Using Modulo for Future Voting Turns

### Incorrect for Dota2 Senate

```python
radiant.append((r + 1) % n)
```

### Correct

```python
radiant.append(r + n)
```

Future scheduled turns must preserve chronological voting order.

---

## Mistake 9 – Counting Senators Without Considering Voting Order

```text
"RD" → Radiant

"DR" → Dire
```

Both examples contain equal numbers of senators.

The earliest voting opportunity changes the outcome.

---

## Mistake 10 – Reinserting Both Senators

During each Dota2 Senate interaction, exactly one senator is permanently eliminated.

Only the surviving senator should be reinserted.

---

## Mistake 11 – Using OR Instead of AND in Two-Queue Simulation

### Incorrect

```python
while radiant or dire:
```

### Correct

```python
while radiant and dire:
```

The simulation finishes as soon as either party has no remaining senators.

---

## Mistake 12 – Using `max()` and `min()` Repeatedly

```python
while max(window) - min(window) > limit:
    window.popleft()
```

This can require O(n²) total time.

Maintain two monotonic deques for efficient extreme-value queries.

---

## Mistake 13 – Confusing Increasing and Decreasing Deques

| Requirement | Correct Deque |
|---|---|
| Window maximum | Decreasing |
| Window minimum | Increasing |

### Maximum Deque

```python
while dq and nums[dq[-1]] < num:
    dq.pop()
```

### Minimum Deque

```python
while dq and nums[dq[-1]] > num:
    dq.pop()
```

---

## Mistake 14 – Using `if` Instead of `while` for Dominated Elements

### Incorrect

```python
if dq and nums[dq[-1]] < num:
    dq.pop()
```

### Correct

```python
while dq and nums[dq[-1]] < num:
    dq.pop()
```

An incoming element may eliminate multiple previous candidates.

---

## Mistake 15 – Removing Expired Elements from the Wrong End

### Incorrect

```python
dq.pop()
```

### Correct

```python
dq.popleft()
```

Indices are maintained in increasing order.

The oldest remaining index is always at the front.

---

## Mistake 16 – Incorrect Expiration Condition

### Incorrect

```python
if i - dq[0] > k:
    dq.popleft()
```

### Correct

```python
if i - dq[0] >= k:
    dq.popleft()
```

When the distance equals `k`, the older index is already outside the current window.

---

## Mistake 17 – Recording Maximum Before the Window is Complete

### Incorrect

```python
ans.append(nums[dq[0]])
```

When performed unconditionally, this records incomplete windows.

### Correct

```python
if i >= k - 1:
    ans.append(nums[dq[0]])
```

---

## Mistake 18 – Incorrect Answer Array Initialization

### Incorrect

```python
ans = [0] * n

ans.append(currentMax)
```

### Correct

```python
ans = []

ans.append(currentMax)
```

Alternatively, preallocate the exact result size and assign by index.

```python
ans = [0] * (n - k + 1)

ans[i - k + 1] = currentMax
```

---

## Mistake 19 – Appending the Index Instead of the Value

### Incorrect

```python
ans.append(dq[0])
```

### Correct

```python
ans.append(nums[dq[0]])
```

---

## Mistake 20 – Comparing Only Adjacent Elements in LC 1438

Consider:

```text
nums = [1,3,5]

limit = 2
```

```text
|1 - 3| = 2

|3 - 5| = 2
```

Both adjacent differences satisfy the limit.

However:

```text
Maximum - Minimum = 5 - 1 = 4
```

The entire window is invalid.

Always compare the maximum and minimum elements.

---

## Mistake 21 – Updating the Answer Before Restoring Window Validity

### Incorrect

```python
maxLength = max(maxLength, right - left + 1)

while maximum - minimum > limit:
    # Shrink the window.
    pass
```

### Correct

```python
while nums[maxDeque[0]] - nums[minDeque[0]] > limit:

    if maxDeque[0] == left:
        maxDeque.popleft()

    if minDeque[0] == left:
        minDeque.popleft()

    left += 1

maxLength = max(maxLength, right - left + 1)
```

---

## Mistake 22 – Using `>= limit` Instead of `> limit`

### Incorrect

```python
while maximum - minimum >= limit:
```

### Correct

```python
while maximum - minimum > limit:
```

LC 1438 permits the difference to equal the limit.

---

## Mistake 23 – Assuming Nested Loops Always Mean O(n²)

```python
for i, num in enumerate(nums):
    while dq and nums[dq[-1]] < num:
        dq.pop()

    dq.append(i)
```

Every index is inserted once and removed at most once.

The total running time is O(n).

---

# 9. Important Edge Cases

| Edge Case | What to Verify |
|---|---|
| Empty queue | Safe front and rear retrieval |
| Dequeue from empty queue | Operation fails without changing state |
| Enqueue into full queue | Existing elements remain unchanged |
| Capacity equals one | Correct empty and full conditions |
| Zero as an input value | Avoid treating zero as an empty position |
| Duplicate values | Preserve correct insertion order |
| Head reaches final index | Circular wraparound |
| Tail reaches final index | Circular wraparound |
| Queue becomes empty again | Correct size tracking |
| Only one party exists | Immediate simulation winner |
| Equal numbers of senators | Voting order determines winner |
| Multiple simulation rounds | Preserve future voting order |
| Single-element array | Correct window initialization |
| Window size equals one | Every element becomes an answer |
| Window size equals array length | Exactly one answer |
| Strictly increasing array | Multiple rear removals |
| Strictly decreasing array | Maximum deque size and front expiration |
| All elements equal | Duplicate handling |
| All negative values | Correct maximum retrieval |
| Expired maximum | New maximum becomes available |
| Multiple dominated elements | Repeated rear removal |
| Limit equals zero | Only equal-value windows remain valid |
| Difference equals limit | Window is valid |
| Multiple left-pointer movements | Shrink until valid |
| Entire array satisfies condition | Return complete array length |
| Repeated maximum values | Expire the correct candidate |

---

# 10. Time and Space Complexity Cheat Sheet

## Queue Operations

| Operation | List | Deque | Circular Array |
|---|---|---|---|
| Insert rear | O(1) amortized | O(1) | O(1) |
| Remove front | O(n) | O(1) | O(1) |
| Remove rear | O(1) amortized | O(1) | O(1) with rear update |
| Access front | O(1) | O(1) | O(1) |
| Access rear | O(1) | O(1) | O(1) |
| Retrieve size | O(1) | O(1) | O(1) |
| Search | O(n) | O(n) | O(n) |
| Access arbitrary index | O(1) | O(n) worst case | O(1) with modular indexing |

## Problems Comparison

| Problem | Brute Force Time | Optimal Time | Optimal Auxiliary Space |
|---|---|---|---|
| 622. Design Circular Queue | O(k) dequeue | O(1) per operation | O(k) total storage |
| 649. Dota2 Senate | O(n²) | O(n) | O(n) |
| 1438. Longest Continuous Subarray | O(n²) | O(n) | O(n) |
| 239. Sliding Window Maximum | O(n × k) | O(n) | O(k) |

## Sliding Window Maximum Approaches

| Approach | Time Complexity | Auxiliary Space |
|---|---|---|
| Brute Force | O(n × k) | O(1) |
| Repeated Array Slicing | O(n × k) | O(k) |
| Balanced BST | O(n log(k + 1)) | O(k) |
| Lazy Max Heap | O(n log n) | O(n) |
| Monotonic Deque | O(n) | O(k) |

## Amortized Complexity

### Single Monotonic Deque

```text
Total Insertions ≤ n

Total Removals ≤ n

Total Operations ≤ 2n

Time Complexity = O(n)
```

### Two Monotonic Deques

```text
Maximum Deque Insertions ≤ n

Maximum Deque Removals ≤ n

Minimum Deque Insertions ≤ n

Minimum Deque Removals ≤ n

Total Deque Operations ≤ 4n

Time Complexity = O(n)
```

### Queue Simulation

```text
Initial Participants = n

Permanent Eliminations Per Iteration = 1

Maximum Iterations = n - 1

Operations Per Iteration = O(1)

Time Complexity = O(n)
```

---

# 11. Important Formulas and Templates

## 11.1 Circular Queue Formulas

```text
Next Index = (index + 1) % capacity

Previous Index = (index - 1 + capacity) % capacity

Move Head = (head + 1) % capacity

Move Tail = (tail + 1) % capacity

Front Index = head

Rear Index = (tail - 1 + capacity) % capacity

Empty = size == 0

Full = size == capacity

Available Positions = capacity - size
```

---

## 11.2 Circular Queue Without Tail Pointer

```text
Tail = (head + size) % capacity

Rear = (head + size - 1) % capacity

Logical Element Index = (head + i) % capacity
```

---

## 11.3 Queue Simulation Formula

```text
Next Voting Position = Current Index + n
```

```python
while first and second:
    a = first.popleft()
    b = second.popleft()

    if a < b:
        first.append(a + n)
    else:
        second.append(b + n)
```

---

## 11.4 Monotonic Deque Master Table

| Requirement | Maximum Deque | Minimum Deque |
|---|---|---|
| Ordering | Non-increasing | Non-decreasing |
| Store | Indices | Indices |
| Remove from rear | Smaller values | Greater values |
| Rear removal condition | `nums[dq[-1]] < num` | `nums[dq[-1]] > num` |
| Remove from front | Expired indices | Expired indices |
| Current answer | `nums[dq[0]]` | `nums[dq[0]]` |
| Insertion | `append()` | `append()` |
| Rear removal | `pop()` | `pop()` |
| Front removal | `popleft()` | `popleft()` |

---

## 11.5 Maintain Window Maximum

```python
while maxDeque and nums[maxDeque[-1]] < nums[right]:
    maxDeque.pop()

maxDeque.append(right)
```

---

## 11.6 Maintain Window Minimum

```python
while minDeque and nums[minDeque[-1]] > nums[right]:
    minDeque.pop()

minDeque.append(right)
```

---

## 11.7 Fixed Window Formulas

```text
Window Start = right - k + 1

Window End = right

Window Size = right - left + 1

Expired Index = right - k

First Complete Window = right >= k - 1

Total Windows = n - k + 1
```

---

## 11.8 Fixed Window Expiration Conditions

All three conditions are equivalent.

```python
dq[0] < right - k + 1
```

```python
dq[0] <= right - k
```

```python
right - dq[0] >= k
```

---

## 11.9 Variable Window Formulas

```text
Maximum = nums[maxDeque[0]]

Minimum = nums[minDeque[0]]

Maximum Absolute Difference = Maximum - Minimum

Valid Window = Maximum - Minimum <= limit

Invalid Window = Maximum - Minimum > limit

Window Length = right - left + 1

Maximum Length = max(maxLength, right - left + 1)
```

---

## 11.10 Fixed Sliding Window Maximum Template ⭐

```python
from collections import deque

def slidingWindowMaximum(nums, k):
    dq = deque()
    ans = []

    for i, num in enumerate(nums):

        # Remove dominated candidates.
        while dq and nums[dq[-1]] < num:
            dq.pop()

        dq.append(i)

        # Remove expired indices.
        if dq[0] <= i - k:
            dq.popleft()

        if i >= k - 1:
            ans.append(nums[dq[0]])

    return ans
```

---

## 11.11 Fixed Sliding Window Minimum Template ⭐

```python
from collections import deque

def slidingWindowMinimum(nums, k):
    dq = deque()
    ans = []

    for i, num in enumerate(nums):

        while dq and nums[dq[-1]] > num:
            dq.pop()

        dq.append(i)

        if dq[0] <= i - k:
            dq.popleft()

        if i >= k - 1:
            ans.append(nums[dq[0]])

    return ans
```

---

## 11.12 Variable Sliding Window with Maximum and Minimum ⭐

```python
from collections import deque

def longestSubarray(nums, limit):
    maxDeque = deque()
    minDeque = deque()

    left = 0
    maxLength = 0

    for right, num in enumerate(nums):

        while maxDeque and nums[maxDeque[-1]] < num:
            maxDeque.pop()

        maxDeque.append(right)

        while minDeque and nums[minDeque[-1]] > num:
            minDeque.pop()

        minDeque.append(right)

        while nums[maxDeque[0]] - nums[minDeque[0]] > limit:

            if maxDeque[0] == left:
                maxDeque.popleft()

            if minDeque[0] == left:
                minDeque.popleft()

            left += 1

        maxLength = max(maxLength, right - left + 1)

    return maxLength
```

---

## 11.13 Fixed Window Maximum and Minimum Together

```python
from collections import deque

def windowMaximumMinimum(nums, k):
    maxDeque = deque()
    minDeque = deque()

    ans = []

    for i, num in enumerate(nums):

        while maxDeque and nums[maxDeque[-1]] < num:
            maxDeque.pop()

        while minDeque and nums[minDeque[-1]] > num:
            minDeque.pop()

        maxDeque.append(i)
        minDeque.append(i)

        if maxDeque[0] <= i - k:
            maxDeque.popleft()

        if minDeque[0] <= i - k:
            minDeque.popleft()

        if i >= k - 1:
            maximum = nums[maxDeque[0]]
            minimum = nums[minDeque[0]]

            ans.append((maximum, minimum))

    return ans
```

### Example

```text
nums = [1,3,-1,-3,5]

k = 3

Window [1,3,-1]   → (3,-1)

Window [3,-1,-3]  → (3,-3)

Window [-1,-3,5]  → (5,-3)

Output = [(3,-1),(3,-3),(5,-3)]
```

**Time Complexity:** O(n)

**Auxiliary Space:** O(k)

---

## 11.14 BFS Queue Template – Upcoming Tree and Graph Patterns

### Tree Level-Order Traversal

```python
from collections import deque

def levelOrder(root):
    if not root:
        return []

    queue = deque([root])
    ans = []

    while queue:
        level = []

        # Process only the nodes belonging to this level.
        for _ in range(len(queue)):
            node = queue.popleft()

            level.append(node.val)

            if node.left:
                queue.append(node.left)

            if node.right:
                queue.append(node.right)

        ans.append(level)

    return ans
```

### Graph BFS

```python
from collections import deque

def bfs(graph, start):
    queue = deque([start])
    visited = {start}
    order = []

    while queue:
        node = queue.popleft()
        order.append(node)

        for neighbor in graph.get(node, []):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)

    return order
```

### Multi-Source BFS

```python
from collections import deque

def multiSourceBFS(graph, sources):
    distance = {source: 0 for source in sources}
    queue = deque(distance)

    while queue:
        node = queue.popleft()

        for neighbor in graph.get(node, []):
            if neighbor not in distance:
                distance[neighbor] = distance[node] + 1
                queue.append(neighbor)

    return distance
```

### Important BFS Observation

Mark a node as visited when adding it to the queue.

This prevents the same node from being unnecessarily enqueued multiple times.

---

# 12. Interview Follow-up Questions

## Q1. What is the difference between Stack and Queue?

A stack follows Last In, First Out ordering.

A queue follows First In, First Out ordering.

| Feature | Stack | Queue |
|---|---|---|
| Insertion | Rear | Rear |
| Removal | Rear | Front |
| Processing | Most recent | Earliest |
| Common application | DFS | BFS |

---

## Q2. Why Should We Use `collections.deque` Instead of a Python List?

Removing the first element of a Python list requires shifting remaining elements.

A deque supports efficient removal from both ends.

```text
list.pop(0) → O(n)

deque.popleft() → O(1)
```

---

## Q3. Can We Implement a Circular Queue Without a Tail Pointer?

Yes.

The next insertion position can be calculated using:

```text
tail = (head + size) % capacity
```

The last active element can be accessed using:

```text
rear = (head + size - 1) % capacity
```

---

## Q4. Can We Implement a Circular Queue Without a Size Variable?

Yes.

Allocate an array of size `k + 1` and reserve one empty position to distinguish full and empty states.

```text
Array Length = k + 1

Empty Condition:

head == tail

Full Condition:

(tail + 1) % (k + 1) == head
```

The usable capacity remains `k`.

---

## Q5. Why Don't We Physically Remove Elements from a Circular Queue?

The logical queue is determined by its active boundaries.

Moving the head pointer removes the previous front element from the logical queue in O(1) time.

Its physical position can be reused later.

---

## Q6. Why Does `head == tail` Represent Both Empty and Full States?

After inserting exactly `k` elements into an empty circular queue, the tail wraps around to the head position.

After removing all elements, the head may also meet the tail.

A size variable distinguishes these states.

---

## Q7. How Do We Identify Queue Simulation Problems?

Look for:

- Ordered processing.
- Participants waiting for their turns.
- Repeated rounds.
- Re-entering the processing sequence.
- Eliminating or modifying participants.
- Preserving chronological order.

---

## Q8. Why Use Two Queues in Dota2 Senate?

Each queue maintains the earliest available senator from one party.

Comparing the two front indices determines which senator acts first.

This eliminates repeated searches for an opposing senator.

---

## Q9. Why Add `n` Instead of Using Modulo?

Adding `n` schedules the next turn after all remaining turns in the current round.

Modulo reuses physical positions and does not preserve future voting priority by itself.

---

## Q10. Why Is Dota2 Senate O(n) Despite Reinserting Senators?

Every interaction removes two senators and reinserts one.

The active population decreases by one per iteration.

There can be at most `n - 1` eliminations.

---

## Q11. What is a Monotonic Deque?

A Monotonic Deque maintains candidate elements in increasing or decreasing order.

It supports efficient removal of:

- Candidates dominated by newer elements.
- Candidates that have expired from the current window.

This makes it suitable for sliding window maximum and minimum queries.

---

## Q12. Why Use a Decreasing Deque for Maximum?

A decreasing deque keeps the largest candidate at the front.

Whenever a larger element enters, smaller previous candidates can be removed from the rear.

The front provides the current maximum in O(1) time.

---

## Q13. Why Use an Increasing Deque for Minimum?

An increasing deque keeps the smallest candidate at the front.

Whenever a smaller element enters, larger previous candidates can be removed from the rear.

---

## Q14. Why Store Indices Instead of Values?

Indices allow us to:

- Identify expired elements.
- Retrieve corresponding values.
- Distinguish duplicates.
- Calculate distances.
- Track window boundaries.

---

## Q15. Why Is It Safe to Remove Dominated Elements?

Suppose an earlier element is smaller than a newly arriving element.

The newer element:

- Has a greater value.
- Appears later.
- Expires later.

The earlier element cannot become the maximum of any future window that still contains it.

---

## Q16. Why Remove Dominated Elements from the Rear?

The rear contains the most recently inserted candidates.

For a decreasing deque, the smallest remaining candidates are at the rear.

Removing them restores monotonic ordering efficiently.

---

## Q17. Why Remove Expired Elements from the Front?

Indices are inserted in increasing order.

The oldest remaining index always appears at the front.

Therefore, expired indices can be removed efficiently from that end.

---

## Q18. Why Is a Monotonic Deque O(n)?

Every index is inserted once and removed at most once.

Even though an individual iteration can remove several elements, the total number of removals across the entire traversal cannot exceed the total number of insertions.

---

## Q19. Why Do We Need Two Deques for LC 1438?

The problem requires simultaneous access to:

- The current maximum.
- The current minimum.

A candidate that is unnecessary for the maximum may still be required for the minimum.

Two independent monotonic deques preserve both properties.

---

## Q20. Can LC 1438 Be Solved Using One Queue?

A normal queue can store all window elements.

However, repeatedly calculating `max()` and `min()` can take O(n²) total time.

A single logical min-max queue can also be implemented using two augmented stacks with amortized O(1) operations.

Two monotonic deques provide a straightforward O(n) solution.

---

## Q21. Why Does LC 1438 Use Maximum Minus Minimum?

The largest possible absolute difference between any two elements in a collection occurs between its maximum and minimum values.

```text
Maximum Absolute Difference = Maximum - Minimum
```

Checking every possible pair is unnecessary.

---

## Q22. Why Does LC 1438 Use `while` for Shrinking?

A variable-size window may require multiple removals before it satisfies the given limit.

The standard valid-window template continues shrinking until the window becomes valid.

---

## Q23. Why Does LC 239 Use `if` for Expiration?

A fixed-size window advances one position at a time.

At most one new index expires during each iteration.

A single front-removal check is sufficient when expired elements were already removed in the previous iteration.

---

## Q24. Can We Use `<=` Instead of `<` When Maintaining a Maximum Deque?

Yes, when storing indices.

### Strict Comparison

```python
while dq and nums[dq[-1]] < num:
    dq.pop()
```

Preserves equal-value candidates.

### Non-Strict Comparison

```python
while dq and nums[dq[-1]] <= num:
    dq.pop()
```

Preserves the newest equal-value candidate.

Both approaches correctly maintain a window maximum.

---

## Q25. Why is Sliding Window Maximum Considered a Hard Problem?

The main challenge is identifying that a monotonic deque can maintain useful maximum candidates while supporting expiration.

The implementation becomes straightforward once these properties are understood:

- Remove dominated candidates from the rear.
- Remove expired candidates from the front.
- Retrieve the maximum from the front.
- Process each index at most twice.

---

## Q26. Why Can't We Use a Single Maximum Variable?

Consider:

```text
nums = [10,2,3,4]

k = 3
```

First window:

```text
[10,2,3]

Maximum = 10
```

Next window:

```text
[2,3,4]
```

When `10` expires, a single maximum variable cannot determine the next maximum without additional information.

A monotonic deque already maintains the remaining candidates.

---

## Q27. What Is the Difference Between a Heap and a Monotonic Deque?

| Feature | Heap | Monotonic Deque |
|---|---|---|
| Ordering | Priority | Monotonic candidate ordering |
| Insertion | O(log n) | O(1) amortized |
| Access maximum/minimum | O(1) | O(1) |
| Expiration | May require lazy deletion | Direct front removal |
| Sliding window maximum | O(n log n) with basic lazy deletion | O(n) |
| General priority processing | Suitable | Limited |
| Sequential sliding windows | Suitable | Especially efficient |

---

# 13. Practice Tracker

## Part 1 – Circular Queue

| Problem | Difficulty | Pattern | Status |
|---|---|---|---|
| [622. Design Circular Queue](https://leetcode.com/problems/design-circular-queue/) | Medium | Circular Array and Modulo | ✅ Completed |

## Part 2 – Queue Simulation

| Problem | Difficulty | Pattern | Status |
|---|---|---|---|
| [649. Dota2 Senate](https://leetcode.com/problems/dota2-senate/) | Medium | Two Queues and Greedy | ✅ Completed |

## Part 3 – Monotonic Deque

| Problem | Difficulty | Pattern | Status |
|---|---|---|---|
| [1438. Longest Continuous Subarray With Absolute Diff Less Than or Equal to Limit](https://leetcode.com/problems/longest-continuous-subarray-with-absolute-diff-less-than-or-equal-to-limit/) | Medium | Variable Sliding Window + Two Deques | ✅ Covered |
| [239. Sliding Window Maximum](https://leetcode.com/problems/sliding-window-maximum/) | Hard | Fixed Sliding Window + Monotonic Deque | ✅ Completed |

## Phase 2 – Advanced Revision

| Problem | Difficulty | Pattern | Priority | Status |
|---|---|---|---|---|
| [641. Design Circular Deque](https://leetcode.com/problems/design-circular-deque/) | Medium | Circular Array + Both-End Operations | Medium | ⬜ Pending |
| [1696. Jump Game VI](https://leetcode.com/problems/jump-game-vi/) | Medium | Dynamic Programming + Monotonic Deque | High | ⬜ Pending |
| [862. Shortest Subarray with Sum at Least K](https://leetcode.com/problems/shortest-subarray-with-sum-at-least-k/) | Hard | Prefix Sum + Monotonic Deque | High | ⬜ Pending |

## Additional Practice Problems

| Problem | Difficulty | Pattern |
|---|---|---|
| [1823. Find the Winner of the Circular Game](https://leetcode.com/problems/find-the-winner-of-the-circular-game/) | Medium | Circular Queue Simulation |
| [950. Reveal Cards In Increasing Order](https://leetcode.com/problems/reveal-cards-in-increasing-order/) | Medium | Queue Simulation |
| [1670. Design Front Middle Back Queue](https://leetcode.com/problems/design-front-middle-back-queue/) | Medium | Two Deques |
| [2398. Maximum Number of Robots Within Budget](https://leetcode.com/problems/maximum-number-of-robots-within-budget/) | Hard | Sliding Window + Monotonic Deque |
| [1425. Constrained Subsequence Sum](https://leetcode.com/problems/constrained-subsequence-sum/) | Hard | Dynamic Programming + Monotonic Deque |
| [918. Maximum Sum Circular Subarray](https://leetcode.com/problems/maximum-sum-circular-subarray/) | Medium | Circular Array + Prefix Sum / Kadane |

## Related Upcoming Problems

| Problem | Difficulty | Pattern |
|---|---|---|
| [102. Binary Tree Level Order Traversal](https://leetcode.com/problems/binary-tree-level-order-traversal/) | Medium | BFS + Queue |
| [103. Binary Tree Zigzag Level Order Traversal](https://leetcode.com/problems/binary-tree-zigzag-level-order-traversal/) | Medium | BFS + Level Processing |
| [199. Binary Tree Right Side View](https://leetcode.com/problems/binary-tree-right-side-view/) | Medium | BFS |
| [994. Rotting Oranges](https://leetcode.com/problems/rotting-oranges/) | Medium | Multi-Source BFS |
| [542. 01 Matrix](https://leetcode.com/problems/01-matrix/) | Medium | Multi-Source BFS |
| [207. Course Schedule](https://leetcode.com/problems/course-schedule/) | Medium | Topological Sort + Queue |

## Progress Summary

| Category | Coverage |
|---|---:|
| Circular Queue | 1/1 |
| Queue Simulation | 1/1 |
| Monotonic Deque | 2/2 |
| Phase 1 Total | 4/4 |
| Advanced Revision | 0/3 |

---

# 14. Final Revision Cheat Sheet

## Pattern Identification

| When You See | Think Of |
|---|---|
| First In, First Out | Queue |
| Most recently inserted | Stack |
| Earliest waiting participant | Queue |
| Fixed-size buffer | Circular Queue |
| Reuse empty positions | Modulo |
| Repeated rounds | Queue Simulation |
| Two competing groups | Two Queues |
| Highest-priority element | Heap |
| Insert and remove from both ends | Deque |
| Nearest greater or smaller | Monotonic Stack |
| Sliding window maximum | Decreasing Deque |
| Sliding window minimum | Increasing Deque |
| Both maximum and minimum | Two Deques |
| Longest valid continuous subarray | Variable Sliding Window |
| Maximum difference inside window | Maximum − Minimum |
| Level-by-level traversal | BFS + Queue |
| Simultaneous spreading | Multi-Source BFS |
| Shortest path in unweighted graph | BFS + Queue |
| Limited-range DP maximum | DP + Monotonic Deque |

---

## Problem-Specific Cheat Sheet

| Problem | Data Structure | Important Condition | Answer |
|---|---|---|---|
| 622. Design Circular Queue | Fixed-size array | Circular pointer movement | Queue operations |
| 649. Dota2 Senate | Two queues | Smaller index acts first | Remaining party |
| 1438. Longest Continuous Subarray | Two monotonic deques | Maximum − Minimum ≤ limit | Maximum valid length |
| 239. Sliding Window Maximum | Decreasing deque | Remove expired indices | Maximum of every window |

---

## Monotonic Stack vs Monotonic Deque Comparison

| Problem | Data Structure | Removal Condition | Objective |
|---|---|---|---|
| 739. Daily Temperatures | Decreasing Stack | Smaller temperature | Next greater distance |
| 503. Next Greater Element II | Decreasing Stack | Smaller value | Circular next greater |
| 901. Online Stock Span | Decreasing Stack | Smaller or equal price | Consecutive span |
| 962. Maximum Width Ramp | Candidate Stack | Valid starting value | Maximum width |
| 1438. Longest Continuous Subarray | Two Deques | Dominated and expired candidates | Maximum valid length |
| 239. Sliding Window Maximum | Decreasing Deque | Smaller and expired candidates | Window maximum |

---

## LC 1438 vs LC 239

| Feature | LC 1438 | LC 239 |
|---|---|---|
| Window type | Variable | Fixed |
| Number of deques | Two | One |
| Maintain | Maximum and minimum | Maximum |
| Store | Indices | Indices |
| Left boundary | Explicit left pointer | `i - k + 1` |
| Shrink condition | Maximum − Minimum > limit | Index expires |
| Shrinking | While loop | Single expiration check |
| Return | Maximum length | Maximum values |
| Time | O(n) | O(n) |
| Auxiliary space | O(n) | O(k) |

---

## Important Formulas in One Place

```text
NORMAL QUEUE
------------

Insert Rear = append()

Remove Front = popleft()

Front = queue[0]

Rear = queue[-1]


CIRCULAR QUEUE
--------------

Next Index = (index + 1) % capacity

Previous Index = (index - 1 + capacity) % capacity

Head = (head + 1) % capacity

Tail = (tail + 1) % capacity

Front Element = arr[head]

Rear Element = arr[(tail - 1) % capacity]

Empty = size == 0

Full = size == capacity

Available Space = capacity - size

Tail Without Pointer = (head + size) % capacity

Rear Without Tail = (head + size - 1) % capacity


QUEUE SIMULATION
----------------

Earlier Participant = Smaller Index

Next Turn = Current Index + n

Winner = Remaining Non-Empty Queue


MONOTONIC DEQUE
---------------

Maximum Deque → Decreasing Order

Minimum Deque → Increasing Order

Remove Dominated Candidates → Rear

Remove Expired Candidates → Front

Maximum = nums[maxDeque[0]]

Minimum = nums[minDeque[0]]


MAXIMUM DEQUE
-------------

Remove Smaller Elements:

nums[maxDeque[-1]] < current


MINIMUM DEQUE
-------------

Remove Greater Elements:

nums[minDeque[-1]] > current


FIXED SLIDING WINDOW
--------------------

Window Start = right - k + 1

Window End = right

First Complete Window = right >= k - 1

Total Windows = n - k + 1

Expired Index = right - k

Expiration Condition:

deque[0] <= right - k

Equivalent Condition:

right - deque[0] >= k


VARIABLE SLIDING WINDOW
-----------------------

Window Length = right - left + 1

Maximum Difference = Maximum - Minimum

Valid Window:

Maximum - Minimum <= limit

Invalid Window:

Maximum - Minimum > limit

Maximum Length:

maxLength = max(maxLength, right - left + 1)


AMORTIZED ANALYSIS
------------------

Each Index Enters Once

Each Index Leaves At Most Once

Total Deque Operations = O(n)
```

---

## How to Explain the Approach in an Interview

### Normal Queue

> The problem requires processing elements in their original arrival order. A queue naturally supports FIFO behavior. I can insert new elements at the rear and remove the earliest available element from the front in constant time.

### Circular Queue

> My initial approach would be to use a normal list and remove elements from the beginning. That requires shifting the remaining elements. Since the capacity is fixed, I can use a preallocated array with head and tail pointers. Modulo arithmetic allows both pointers to wrap around and reuse available positions, giving constant-time queue operations.

### Queue Simulation

> The participants act in their original order and may receive another turn after completing their current action. I can maintain that order using a queue. Whenever a participant survives, I insert them at the rear so that the remaining participants get their turns first.

### Dota2 Senate

> I can maintain separate queues for Radiant and Dire senators, storing their original voting indices. The senator with the smaller index acts first and eliminates the opposing senator. I then reinsert the surviving senator with their index increased by the original string length. Each interaction permanently eliminates one senator, giving O(n) total time.

### Monotonic Deque

> My initial observation is that repeatedly calculating the maximum or minimum of every window would involve unnecessary comparisons. I can maintain a monotonic deque containing useful candidates. I remove dominated candidates from the rear and expired candidates from the front. Since every index enters once and leaves at most once, the overall complexity is linear.

### Longest Continuous Subarray

> The maximum absolute difference inside any subarray equals its maximum element minus its minimum element. I can maintain these values using two monotonic deques. One maintains maximum candidates and the other maintains minimum candidates. Whenever the difference exceeds the limit, I shrink the window until it becomes valid again and update the maximum length.

### Sliding Window Maximum

> I can maintain a decreasing deque containing indices of potential maximum elements. Whenever a new element arrives, I remove smaller elements from the rear because the newer element is greater and expires later. I also remove expired indices from the front. Once the window reaches size k, the front of the deque gives the current maximum in constant time.

---

# 15. Memory Tricks

## Golden Rule 1 – Data Structure Identification

```text
Most Recent Element → Stack

Earliest Waiting Element → Queue

Highest Priority Element → Heap

Both Ends Required → Deque
```

## Golden Rule 2 – Queue Identification

```text
Ordered Processing → FIFO

Repeated Turns → Queue Simulation

Competing Ordered Participants → Two Queues

Surviving Participant → Re-enqueue
```

## Golden Rule 3 – Circular Queue

```text
Head → Current Front

Tail → Next Insertion Position

Size → Active Elements

Capacity → Maximum Elements
```

## Golden Rule 4 – Circular Movement

```text
Move Forward → (index + 1) % capacity

Move Backward → (index - 1 + capacity) % capacity

Empty → Size Equals Zero

Full → Size Equals Capacity
```

## Golden Rule 5 – Circular Array vs Circular Simulation

```text
Reuse Physical Position → Modulo

Preserve Future Turn Order → Index + n
```

## Golden Rule 6 – Monotonic Deque Identification

```text
Maximum in Window → Decreasing Deque

Minimum in Window → Increasing Deque

Maximum and Minimum → Two Deques
```

## Golden Rule 7 – Deque Removal

```text
Rear → Remove Dominated Elements

Front → Remove Expired Elements
```

## Golden Rule 8 – Comparison Conditions

```text
Maintain Maximum:

Remove Smaller Values From Rear

Maintain Minimum:

Remove Greater Values From Rear
```

## Golden Rule 9 – Fixed Sliding Window

```text
Step 1 → Remove Dominated Candidates

Step 2 → Append Current Index

Step 3 → Remove Expired Indices

Step 4 → Record Answer for Complete Windows
```

## Golden Rule 10 – Variable Sliding Window

```text
Step 1 → Expand Right

Step 2 → Maintain Maximum and Minimum

Step 3 → Check Window Validity

Step 4 → Shrink Until Valid

Step 5 → Update Maximum Length
```

## Golden Rule 11 – Fixed vs Variable Shrinking

```text
Fixed Window:

At Most One New Expiration
→ Single If Condition Is Sufficient

Variable Window:

Multiple Removals May Be Required
→ While Condition
```

## Golden Rule 12 – Window Formulas

```text
Window Length = Right - Left + 1

Window Start = Right - k + 1

Expired Index = Right - k

First Answer = k - 1

Total Answers = n - k + 1
```

## Golden Rule 13 – Maximum Absolute Difference

```text
Maximum Absolute Difference = Maximum - Minimum
```

## Golden Rule 14 – Stack vs Deque

```text
Nearest Greater or Smaller → Monotonic Stack

Window Maximum or Minimum → Monotonic Deque
```

## Golden Rule 15 – Amortized Complexity

```text
Insert Once + Remove At Most Once = O(n)
```

## Golden Rule 16 – BFS Recognition

```text
Level by Level → Queue

Minimum Steps in Unweighted Graph → BFS

Multiple Starting Positions → Multi-Source BFS

Simultaneous Spreading → BFS
```

---

## Final Revision Checklist

### Queue Fundamentals

- [x] Understand FIFO behavior.
- [x] Understand enqueue and dequeue operations.
- [x] Understand the difference between Stack and Queue.
- [x] Understand Python list vs deque complexities.
- [x] Understand front and rear operations.
- [x] Understand when to store values and indices.

### Circular Queue

- [x] Implement a fixed-size circular queue.
- [x] Understand head and tail pointers.
- [x] Understand circular indexing using modulo.
- [x] Distinguish empty and full conditions.
- [x] Reuse previously occupied positions.
- [x] Understand logical removal without shifting elements.
- [x] Calculate the rear index.
- [x] Understand how to calculate tail using head and size.

### Queue Simulation

- [x] Identify FIFO processing.
- [x] Recognize round-robin simulations.
- [x] Maintain two independent queues.
- [x] Preserve chronological voting order.
- [x] Understand greedy elimination.
- [x] Understand why index + n represents a future turn.
- [x] Analyze simulation time complexity.

### Monotonic Deque

- [x] Understand increasing and decreasing deques.
- [x] Maintain maximum candidates.
- [x] Maintain minimum candidates.
- [x] Remove dominated candidates from the rear.
- [x] Remove expired indices from the front.
- [x] Understand why indices are useful.
- [x] Handle duplicate values.
- [x] Understand amortized O(n) complexity.

### Sliding Window + Deque

- [x] Understand fixed-size sliding windows.
- [x] Understand variable-size sliding windows.
- [x] Calculate the first complete window.
- [x] Calculate the number of windows.
- [x] Identify expired indices.
- [x] Maintain both maximum and minimum simultaneously.
- [x] Understand maximum absolute difference.
- [x] Understand when to use `if` and `while`.
- [x] Solve Sliding Window Maximum using a monotonic deque.
- [x] Review Longest Continuous Subarray using two deques.

### Advanced Revision

- [ ] Implement Design Circular Deque.
- [ ] Solve LC 1438 independently without referring to notes.
- [ ] Practice Dynamic Programming with Monotonic Deque.
- [ ] Practice Prefix Sum with Monotonic Deque.
- [ ] Implement Jump Game VI.
- [ ] Implement Shortest Subarray with Sum at Least K.
- [ ] Practice BFS using Queue.
- [ ] Practice Multi-Source BFS.

---

**Pattern 09 – Queue & Monotonic Deque | Phase 1 Completed ✅**

**Problems Covered – 4/4**

**Next Pattern → Pattern 10 – Binary Trees**
