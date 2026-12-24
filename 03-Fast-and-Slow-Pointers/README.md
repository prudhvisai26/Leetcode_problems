# Pattern 03 — Fast & Slow Pointers

## 1. What is the Fast & Slow Pointers Pattern?

The Fast & Slow Pointers pattern, also known as the Tortoise and Hare technique, uses two pointers moving at different speeds to solve traversal problems efficiently.

- Slow pointer moves one step at a time.
- Fast pointer moves two steps at a time.

This pattern is particularly useful for detecting cycles, finding middle elements and identifying repeating sequences without additional memory.

---

## 2. How to Identify This Pattern?

Whenever you encounter the following keywords, consider Fast & Slow Pointers.

| Problem Statement / Keyword | Technique |
|----------------------------|-----------|
| Detect a cycle | Floyd's Cycle Detection |
| Find the beginning of a cycle | Reset one pointer to the head |
| Find the length of a cycle | Traverse one complete cycle |
| Find the middle of a linked list | Fast moves twice as fast |
| Find duplicate without extra space | Treat array as a linked list |
| Detect repeating sequences | Floyd's Cycle Detection |
| Reorder linked list | Middle + Reverse + Merge |
| Circular array traversal | Modulo + Cycle Detection |
| Palindrome linked list | Middle + Reverse + Compare |

### Questions to ask yourself

- Can I represent the input as a sequence of connected nodes?
- Does every position have a deterministic next position?
- Is there a possibility of revisiting the same position?
- Do I need to find the midpoint?
- Can I avoid using a HashSet or HashMap?
- Does the problem require O(1) auxiliary space?

---

## 3. Fast & Slow Pointers vs Two Pointers

| Two Pointers | Fast & Slow Pointers |
|--------------|----------------------|
| Pointers move based on conditions | Pointers usually move at different fixed speeds |
| Can move in opposite directions | Usually move in the same direction |
| Used for searching and rearranging | Used for cycles and midpoints |
| Often used with arrays and strings | Often used with linked lists and sequences |
| LC 15, 75, 125, 167 | LC 141, 142, 287, 457 |

---

# 4. Important Templates

## Template 1 — Detect a Cycle

### LC 141 — Linked List Cycle

```python
slow = head
fast = head

while fast and fast.next:
    slow = slow.next
    fast = fast.next.next

    if slow is fast:
        return True

return False
```

### Key Takeaways

- Both pointers start at the head.
- Slow moves one step.
- Fast moves two steps.
- If both pointers meet after moving, a cycle exists.
- If fast reaches None, there is no cycle.

**Time Complexity:** O(N)

**Space Complexity:** O(1)

---

## Template 2 — Find the Beginning of a Cycle

### LC 142 — Linked List Cycle II

```python
slow = head
fast = head
entry = head

# Phase 1: Detect the cycle
while fast and fast.next:
    slow = slow.next
    fast = fast.next.next

    if slow is fast:

        # Phase 2: Find the cycle entry
        while slow is not entry:
            slow = slow.next
            entry = entry.next

        return entry

return None
```

### Key Takeaways

- The meeting point is not necessarily the cycle entry.
- Keep one pointer at the meeting point.
- Reset another pointer to the head.
- Move both pointers one step at a time.
- Their next meeting point is the cycle entry.

**Time Complexity:** O(N)

**Space Complexity:** O(1)

---

## Template 3 — Find the Length of a Cycle

```python
def cycleLength(meeting):
    count = 1
    curr = meeting.next

    while curr is not meeting:
        curr = curr.next
        count += 1

    return count
```

### Key Takeaways

- First detect the cycle.
- Keep one pointer stationary at the meeting point.
- Move another pointer until it returns to the same node.
- Initialize count = 1 because we already moved one step.
- Cycle length can be calculated from any node inside the cycle.

**Time Complexity:** O(K), where K is the cycle length.

**Space Complexity:** O(1)

---

## Template 4 — Find the Middle of a Linked List

### Second Middle for Even-Length Lists

```python
slow = head
fast = head

while fast and fast.next:
    slow = slow.next
    fast = fast.next.next

return slow
```

### First Middle for Even-Length Lists

```python
if not head:
    return None

slow = head
fast = head.next

while fast and fast.next:
    slow = slow.next
    fast = fast.next.next

return slow
```

### Difference

| Input | fast = head | fast = head.next |
|-------|-------------|------------------|
| [1,2,3,4,5] | 3 | 3 |
| [1,2,3,4] | 3 | 2 |
| [1,2] | 2 | 1 |

### Remember

- fast = head → Second middle.
- fast = head.next → First middle.
- Use the first middle when splitting a list for reordering.

**Time Complexity:** O(N)

**Space Complexity:** O(1)

---

## Template 5 — Cycle Detection in Arrays

### LC 287 — Find the Duplicate Number

```python
slow = nums[0]
fast = nums[0]

# Phase 1: Detect cycle
while True:
    slow = nums[slow]
    fast = nums[nums[fast]]

    if slow == fast:
        break

# Phase 2: Find cycle entry
slow = nums[0]

while slow != fast:
    slow = nums[slow]
    fast = nums[fast]

return slow
```

### Array vs Linked List

| Linked List | Array |
|-------------|-------|
| head | nums[0] |
| slow.next | nums[slow] |
| fast.next.next | nums[nums[fast]] |
| Node reference | Array index |
| Cycle entry | Duplicate number under LC 287 constraints |

**Time Complexity:** O(N)

**Space Complexity:** O(1)

---

## Template 6 — Reverse a Linked List

```python
def reverseList(head):
    prev = None
    curr = head

    while curr:
        nextNode = curr.next
        curr.next = prev

        prev = curr
        curr = nextNode

    return prev
```

### Remember

1. Save the next node.
2. Reverse the current connection.
3. Move previous forward.
4. Move current forward.
5. Return previous.

**Time Complexity:** O(N)

**Space Complexity:** O(1)

---

# 5. Mathematical Proof of Floyd's Algorithm

## Why Do Fast and Slow Pointers Meet?

Once both pointers enter the cycle:

- Slow moves one step.
- Fast moves two steps.
- Fast gains one position relative to slow in every iteration.

Therefore, within at most one cycle length of additional iterations, both pointers must meet.

---

## Why Does Resetting One Pointer to Head Work?

### Example

```python
head = [3, 2, 0, -4]
pos = 1
```

```mermaid
flowchart LR
    A((3)) -->|"a = 1"| B((2))
    B --> C((0))
    C --> D(("-4"))
    D -->|"c = 1"| B

    style A fill:#64748b,color:#fff
    style B fill:#16a34a,color:#fff
    style D fill:#dc2626,color:#fff
```

| Variable | Meaning | Value |
|----------|---------|-------|
| a | Head to cycle entry | 1 |
| b | Cycle entry to meeting point | 2 |
| c | Meeting point back to cycle entry | 1 |
| L | Cycle length = b + c | 3 |

### Phase 1 — Detect Cycle

| Iteration | Slow | Fast |
|-----------|------|------|
| Initial | 3 | 3 |
| 1 | 2 | 0 |
| 2 | 0 | 2 |
| 3 | -4 | -4 |

Meeting point = -4

### Mathematical Derivation

For this example:

Distance travelled by slow:

```text
Slow = a + b
```

Distance travelled by fast:

```text
Fast = a + b + c + b
```

Since fast travels twice as far:

```text
Fast = 2 × Slow

a + b + c + b = 2(a + b)

a + 2b + c = 2a + 2b

a + c = 2a

a = c
```

### General Formula

When fast completes multiple additional cycles:

```text
Fast = Slow + kL

2(a + b) = a + b + kL

a + b = kL

a = k(b + c) - b

a = c + (k - 1)(b + c)
```

Where k is the number of complete extra cycles travelled by fast relative to slow at their first meeting.

### Final Intuition

> Distance from head to cycle entry equals the remaining distance from the meeting point to cycle entry plus zero or more complete cycles.

Equivalently:

```text
a ≡ c (mod L)
```

### Phase 2 — Find Entry

| Iteration | Entry Pointer | Slow Pointer |
|-----------|---------------|--------------|
| Initial | 3 | -4 |
| 1 | 2 | 2 |

Both pointers meet at Node 2.

### Interview Explanation

Since the fast pointer moves twice as fast as the slow pointer,
the difference between their travelled distances at the meeting
point must be a multiple of the cycle length.

This means the distance from the head to the cycle entry is
equivalent to the remaining distance from the meeting point to
the cycle entry, modulo the cycle length.

Therefore, moving both pointers at the same speed from these
two positions guarantees that they meet at the cycle entry.

---

# 6. Problems Practiced

## Problem 1 — LC 141: Linked List Cycle

**Difficulty:** Easy

[LeetCode Link](https://leetcode.com/problems/linked-list-cycle/)

### Brute Force

- Maintain a set of visited nodes.
- If a node is already present, return True.
- Otherwise, continue until reaching None.

TC: O(N)  
SC: O(N)

### Optimal Approach

- Initialize slow and fast at head.
- Move slow one step and fast two steps.
- Return True if they meet.
- Otherwise, return False.

```python
class Solution:
    def hasCycle(self, head):
        slow = head
        fast = head

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

            if slow is fast:
                return True

        return False
```

### Dry Run

```python
head = [3, 2, 0, -4]
pos = 1
```

| Iteration | Slow | Fast |
|-----------|------|------|
| Initial | 3 | 3 |
| 1 | 2 | 0 |
| 2 | 0 | 2 |
| 3 | -4 | -4 |

Output: True

TC: O(N)  
SC: O(1)

---

## Problem 2 — LC 142: Linked List Cycle II

**Difficulty:** Medium

[LeetCode Link](https://leetcode.com/problems/linked-list-cycle-ii/)

### Brute Force

- Store visited nodes in a HashSet.
- Return the first node encountered twice.

TC: O(N)  
SC: O(N)

### Optimal Approach

- Detect the cycle using Floyd's algorithm.
- Initialize another pointer at head.
- Move both pointers one step at a time.
- Return their meeting node.

```python
class Solution:
    def detectCycle(self, head):
        slow = head
        fast = head
        entry = head

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

            if slow is fast:
                while slow is not entry:
                    slow = slow.next
                    entry = entry.next

                return entry

        return None
```

### Dry Run

```python
head = [3, 2, 0, -4]
pos = 1

Meeting Point = -4

Entry Pointer = 3
Slow Pointer = -4

After one step:
Entry Pointer = 2
Slow Pointer = 2

Output = Node 2
```

TC: O(N)  
SC: O(1)

---

## Problem 3 — LC 287: Find the Duplicate Number

**Difficulty:** Medium

[LeetCode Link](https://leetcode.com/problems/find-the-duplicate-number/)

### Brute Force

- Compare every element with every other element.

TC: O(N²)  
SC: O(1)

### Other Approaches

| Approach | Time | Space | Limitation |
|----------|------|-------|------------|
| Nested loops | O(N²) | O(1) | Slow |
| HashSet | O(N) | O(N) | Extra memory |
| In-place heapsort | O(N log N) | O(1) | Modifies input |
| Floyd's Algorithm | O(N) | O(1) | Requires suitable array constraints |

### Optimal Approach

- Treat every array value as the next index.
- Detect the cycle.
- Find the cycle entry.
- The cycle entry represents the duplicate number.

```python
class Solution:
    def findDuplicate(self, nums):
        slow = nums[0]
        fast = nums[0]

        while True:
            slow = nums[slow]
            fast = nums[nums[fast]]

            if slow == fast:
                break

        slow = nums[0]

        while slow != fast:
            slow = nums[slow]
            fast = nums[fast]

        return slow
```

### Dry Run

```python
nums = [1, 3, 4, 2, 2]
```

```mermaid
flowchart LR
    A((0)) --> B((1))
    B --> C((3))
    C --> D((2))
    D --> E((4))
    E --> D

    style D fill:#16a34a,color:#fff
```

| Iteration | Slow | Fast |
|-----------|------|------|
| Initial | 1 | 1 |
| 1 | 3 | 2 |
| 2 | 2 | 2 |

Reset slow = nums[0].

| Iteration | Slow | Fast |
|-----------|------|------|
| Initial | 1 | 2 |
| 1 | 3 | 4 |
| 2 | 2 | 2 |

Output: 2

### Key Takeaways

- Array values behave like pointers.
- The duplicate can occur more than twice.
- The mathematical sum approach is not always valid.
- Do not modify the input array.
- Reset slow to the original starting position.

TC: O(N)  
SC: O(1)

---

## Problem 4 — LC 143: Reorder List

**Difficulty:** Medium

[LeetCode Link](https://leetcode.com/problems/reorder-list/)

### Brute Force

- Store all nodes in an array.
- Use left and right pointers to reconnect nodes.

TC: O(N)  
SC: O(N)

### Optimal Approach

1. Find the middle.
2. Split the linked list.
3. Reverse the second half.
4. Merge both halves alternatively.

```python
class Solution:
    def reverseList(self, head):
        curr = head
        prev = None

        while curr:
            nextNode = curr.next
            curr.next = prev
            prev = curr
            curr = nextNode

        return prev

    def reorderList(self, head):
        if not head or not head.next:
            return

        # Phase 1: Find middle
        slow = head
        fast = head.next

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        # Phase 2: Split and reverse
        temp = slow.next
        slow.next = None
        fast = self.reverseList(temp)

        # Phase 3: Merge alternatively
        while fast:
            temp1 = head.next
            temp2 = fast.next

            head.next = fast
            fast.next = temp1

            head = temp1
            fast = temp2
```

### Dry Run

```text
Input:
[1, 2, 3, 4, 5]

Find Middle:
3

Split:
[1, 2, 3]
[4, 5]

Reverse Second Half:
[5, 4]

Merge:
[1, 5, 2, 4, 3]
```

### Key Takeaways

- Initialize fast = head.next to find the first middle.
- Disconnect both halves using slow.next = None.
- Save both next pointers before changing connections.
- Continue merging while the second half exists.
- Modify the list in-place.

TC: O(N)  
SC: O(1)

---

## Problem 5 — LC 457: Circular Array Loop

**Difficulty:** Medium

[LeetCode Link](https://leetcode.com/problems/circular-array-loop/)

### Valid Cycle Conditions

- All movements must have the same direction.
- Cycle length must be greater than one.
- Circular traversal must remain within array boundaries.

### Brute Force

- Start traversal from each index.
- Maintain a visited set for each traversal.
- Check direction and repeated indices.

TC: O(N²)  
SC: O(N)

### Optimal Approach

- Start from every unvisited index.
- Use Floyd's algorithm.
- Validate the direction of every jump.
- Reject single-element cycles.
- Mark unsuccessful paths as visited using zero.

```python
class Solution:
    def circularArrayLoop(self, nums):
        n = len(nums)

        def nextIndex(i):
            return (i + nums[i]) % n

        for i in range(n):
            if nums[i] == 0:
                continue

            slow = i
            fast = i
            d = nums[i]

            while True:

                # Validate direction and visited elements
                if d * nums[slow] <= 0:
                    break

                if d * nums[fast] <= 0:
                    break

                if d * nums[nextIndex(fast)] <= 0:
                    break

                slow = nextIndex(slow)
                fast = nextIndex(nextIndex(fast))

                if slow == fast:

                    # Reject self-loops
                    if slow == nextIndex(slow):
                        break

                    return True

            # Mark unsuccessful path as visited
            curr = i

            while d * nums[curr] > 0:
                nxt = nextIndex(curr)
                nums[curr] = 0
                curr = nxt

        return False
```

### Dry Run

```python
nums = [2, -1, 1, 2, 2]
```

| Index | Value | Next Index |
|-------|-------|------------|
| 0 | 2 | 2 |
| 1 | -1 | 0 |
| 2 | 1 | 3 |
| 3 | 2 | 0 |
| 4 | 2 | 1 |

```mermaid
flowchart LR
    A((0)) --> B((2))
    B --> C((3))
    C --> A
    D((4)) --> E((1))
    E --> A

    style A fill:#16a34a,color:#fff
    style B fill:#16a34a,color:#fff
    style C fill:#16a34a,color:#fff
```

| Iteration | Slow | Fast |
|-----------|------|------|
| Initial | 0 | 0 |
| 1 | 2 | 3 |
| 2 | 3 | 2 |
| 3 | 0 | 0 |

Cycle indices: 0, 2, 3

Cycle length: 3

Output: True

### Important Formulas

| Condition | Formula |
|-----------|---------|
| Next circular index | `(i + nums[i]) % n` |
| Same direction | `d * nums[i] > 0` |
| Opposite direction | `d * nums[i] < 0` |
| Already visited | `nums[i] == 0` |
| Invalid direction or visited | `d * nums[i] <= 0` |
| Self-loop | `i == nextIndex(i)` |

### Why Multiply Directions?

| Direction | Current Value | Product | Valid |
|-----------|---------------|---------|-------|
| Positive | Positive | Positive | Yes |
| Negative | Negative | Positive | Yes |
| Positive | Negative | Negative | No |
| Negative | Positive | Negative | No |
| Any | Zero | Zero | No |

### Key Takeaways

- Python modulo handles negative circular indices.
- Validate both jumps of the fast pointer.
- Compare direction using array values, not indices.
- Save the next index before marking an element as zero.
- Marking visited elements prevents repeated traversal.
- This approach modifies the input array.

TC: O(N)  
SC: O(1)

---

# 7. Google Interview Practice

## Question 1 — Find Cycle Entry and Cycle Length

**Related Problem:** LC 142

**Role:** Google SWE III — L4

[Candidate Interview Experience](https://leetcode.com/discuss/post/6492044/google-l4-swe-3-bangalore-india-3-yoe-by-jox8/)

The candidate reported a variation of LC 142 with a mathematical
proof follow-up. Finding the cycle length is an additional
practice extension.

### Problem

Given a linked list, return:

- Cycle entry node.
- Length of the cycle.
- Return (None, 0) if no cycle exists.

### Example

```python
head = [3, 2, 0, -4]
pos = 1

Output = (Node 2, 3)
```

### Optimal Approach

```python
def detectCycleAndLength(head):
    slow = head
    fast = head
    entry = head

    # Phase 1: Detect cycle
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next

        if slow is fast:

            # Phase 2: Find entry
            while slow is not entry:
                slow = slow.next
                entry = entry.next

            # Phase 3: Calculate cycle length
            count = 1
            slow = entry.next

            while slow is not entry:
                slow = slow.next
                count += 1

            return entry, count

    return None, 0
```

### Dry Run

| Phase | Result |
|-------|--------|
| Detect cycle | Meeting at -4 |
| Find entry | Node 2 |
| Calculate length | 3 |

### Key Takeaways

- Detecting the cycle and finding the entry are separate phases.
- Do not calculate cycle length while finding the entry.
- Calculate length by traversing one complete cycle.
- Be prepared to mathematically prove Floyd's algorithm.

TC: O(N)  
SC: O(1)

---

## Question 2 — Rearrange Positive and Negative Numbers

**Company:** Google

**Location:** Mountain View, California, USA

**Pattern:** Two Pointers — Read and Write

[Candidate Interview Experience](https://leetcode.com/discuss/post/535312/google-engineering-productivity-mtv-feb-2020-reject/)

[Related LeetCode Problem — Move Zeroes](https://leetcode.com/problems/move-zeroes/)

This is a related two-pointer variation rather than Floyd's
cycle detection algorithm.

### Problem

- Move positive numbers before negative numbers.
- Preserve the relative order of positive numbers.
- Negative numbers can appear in any order.
- Perform the operation in-place and in one pass.
- Assume no zeroes are present.

### Example

```python
Input:  [8, -2, -1, 9, 5, -3, 6]
Output: [8, 9, 5, 6, -1, -3, -2]
```

### Brute Force

- Store positive elements separately.
- Store negative elements separately.
- Combine both arrays.

TC: O(N)  
SC: O(N)

### My Approach — While Loop

```python
def rearrange(a):
    i, j = 0, 0

    while i < len(a) and j < len(a):

        if a[i] > 0 and a[j] > 0:
            i += 1
            j += 1

        elif a[i] < 0 and a[j] < 0:
            i += 1

        elif a[i] > 0 and a[j] < 0:
            a[i], a[j] = a[j], a[i]
            j += 1
            i += 1

    return a
```

### Simplified Approach

```python
def rearrange(a):
    j = 0

    for i in range(len(a)):
        if a[i] > 0:
            a[i], a[j] = a[j], a[i]
            j += 1

    return a
```

### Dry Run

| i | j Before | Action | Array |
|---|----------|--------|-------|
| 0 | 0 | Self-swap | [8,-2,-1,9,5,-3,6] |
| 1 | 1 | Skip | [8,-2,-1,9,5,-3,6] |
| 2 | 1 | Skip | [8,-2,-1,9,5,-3,6] |
| 3 | 1 | Swap | [8,9,-1,-2,5,-3,6] |
| 4 | 2 | Swap | [8,9,5,-2,-1,-3,6] |
| 5 | 3 | Skip | [8,9,5,-2,-1,-3,6] |
| 6 | 3 | Swap | [8,9,5,6,-1,-3,-2] |

### Key Takeaways

- Read pointer examines every element.
- Write pointer represents the next available position.
- Increment the write pointer only for qualifying elements.
- Swapping an element with itself is harmless.
- The relative order of positive elements is preserved.
- The relative order of negative elements is not guaranteed.

TC: O(N)  
SC: O(1)

---

# 8. Important Python Tricks

## Safe Linked List Traversal

```python
while fast and fast.next:
```

Python uses short-circuit evaluation.

If fast is None, Python does not evaluate fast.next.

This prevents an AttributeError.

---

## Comparing Nodes

```python
if slow is fast:
```

Compare node identity when detecting linked-list cycles.

Avoid comparing node values.

```python
# Incorrect
if slow.val == fast.val:
```

Different nodes can contain identical values.

---

## Comparing Array Indices

```python
if slow == fast:
```

Use equality when comparing integer indices.

---

## Circular Index Calculation

```python
next_index = (i + nums[i]) % n
```

Examples:

```python
(4 + 2) % 5     # 1
(0 - 1) % 5     # 4
(2 - 4) % 5     # 3
```

---

## Multiple Assignment

```python
a[i], a[j] = a[j], a[i]
```

Useful for swapping elements without declaring a separate
temporary variable.

---

## Save Next Pointer Before Modification

```python
nextNode = curr.next
curr.next = prev
```

Always preserve the original connection before modifying it.

---

# 9. Common Mistakes

| Mistake | Correct Approach |
|---------|------------------|
| Checking slow == fast before moving | Compare after moving |
| Using only while fast | Use while fast and fast.next |
| Comparing node values | Compare node identities |
| Assuming meeting point is entry | Reset one pointer to head |
| Moving fast twice during Phase 2 | Move both one step |
| Counting length during entry detection | Traverse one complete cycle separately |
| Forgetting to disconnect linked list halves | Set slow.next = None |
| Losing next node during reversal | Save nextNode first |
| Using fast index for slow movement | Use slow's own current position |
| Forgetting intermediate fast jump | Validate both jumps |
| Accepting self-loops in LC 457 | Reject cycles of length one |
| Marking visited before saving next index | Calculate next index first |
| Using array indices for direction checks | Use array values |
| Assuming a = c in every cycle | Account for complete laps |

---

# 10. Edge Cases Checklist

- [ ] Empty linked list
- [ ] Single node without cycle
- [ ] Single node with self-loop
- [ ] Two-node linked list
- [ ] Cycle starting at head
- [ ] Cycle starting in the middle
- [ ] Linked list without cycle
- [ ] Duplicate node values
- [ ] Odd-length linked list
- [ ] Even-length linked list
- [ ] Duplicate number appearing multiple times
- [ ] Circular array with all positive numbers
- [ ] Circular array with all negative numbers
- [ ] Circular array with mixed directions
- [ ] Circular array with self-loops

---

# 11. Complexity Cheat Sheet

| Problem | Time | Auxiliary Space |
|---------|------|-----------------|
| Detect Cycle | O(N) | O(1) |
| Find Cycle Entry | O(N) | O(1) |
| Find Cycle Length | O(N) | O(1) |
| Find Middle | O(N) | O(1) |
| Find Duplicate Number | O(N) | O(1) |
| Reverse Linked List Iteratively | O(N) | O(1) |
| Reorder List | O(N) | O(1) |
| Circular Array Loop | O(N) | O(1) |
| Rearrange Positive and Negative Numbers | O(N) | O(1) |

### Why O(N) Even with Multiple Loops?

```text
Cycle Detection:       O(N)
Finding Entry:         O(N)
Finding Cycle Length:  O(N)

Total = O(3N) = O(N)
```

Sequential linear traversals remain linear in overall complexity.

For LC 457, marking unsuccessful paths as visited ensures that
the total traversal work remains O(N).

---

# 12. Interview Follow-up Questions

1. Why do fast and slow pointers eventually meet?
2. Why does resetting one pointer to head find the cycle entry?
3. Can you mathematically prove Floyd's algorithm?
4. Can you calculate the cycle length?
5. Can you remove a cycle without losing nodes?
6. What happens if fast moves three steps instead of two?
7. Why do we check fast and fast.next?
8. How can we find the first middle instead of the second middle?
9. Can we detect cycles without modifying the input?
10. How can an array be represented as a linked list?
11. Why does the mathematical sum approach fail for LC 287?
12. How can we avoid revisiting unsuccessful paths?
13. Can we preserve the relative order of both positive and negative elements?

---

# 13. Quick Revision Before Interview

| Requirement | Remember |
|-------------|----------|
| Detect cycle | Slow 1 step, Fast 2 steps |
| Find entry | Reset one pointer to head |
| Find length | Count one complete lap |
| Find first middle | fast = head.next |
| Find second middle | fast = head |
| Array cycle | nums[nums[fast]] |
| Circular traversal | (i + nums[i]) % n |
| Same direction | d * nums[i] > 0 |
| Reverse list | Save, Reverse, Move |
| Reorder list | Middle + Reverse + Merge |
| Rearrange elements | Read and Write pointers |

---

# 14. Practice Tracker

| # | Problem | Difficulty | Status |
|---|---------|------------|--------|
| 1 | [LC 141 — Linked List Cycle](https://leetcode.com/problems/linked-list-cycle/) | Easy | ✅ |
| 2 | [LC 142 — Linked List Cycle II](https://leetcode.com/problems/linked-list-cycle-ii/) | Medium | ✅ |
| 3 | [LC 287 — Find the Duplicate Number](https://leetcode.com/problems/find-the-duplicate-number/) | Medium | ✅ |
| 4 | [LC 143 — Reorder List](https://leetcode.com/problems/reorder-list/) | Medium | ✅ |
| 5 | [LC 457 — Circular Array Loop](https://leetcode.com/problems/circular-array-loop/) | Medium | ✅ |
| 6 | Google — Cycle Entry, Mathematical Proof and Length Extension | Practice | ✅ |
| 7 | Google US — Rearrange Positive and Negative Numbers | Two Pointers Variation | ✅ |

---

# 15. Additional Problems for Revision

| Problem | Difficulty | Concept |
|---------|------------|---------|
| [LC 876 — Middle of the Linked List](https://leetcode.com/problems/middle-of-the-linked-list/) | Easy | Midpoint |
| [LC 202 — Happy Number](https://leetcode.com/problems/happy-number/) | Easy | Repeating Sequence |
| [LC 234 — Palindrome Linked List](https://leetcode.com/problems/palindrome-linked-list/) | Easy | Middle + Reverse |
| [LC 2095 — Delete the Middle Node](https://leetcode.com/problems/delete-the-middle-node-of-a-linked-list/) | Medium | Midpoint |
| [LC 2130 — Maximum Twin Sum](https://leetcode.com/problems/maximum-twin-sum-of-a-linked-list/) | Medium | Middle + Reverse |
| [LC 148 — Sort List](https://leetcode.com/problems/sort-list/) | Medium | Midpoint + Merge Sort |

---

## Final Memory Trick

> Cycle exists? Move at different speeds.
>
> Cycle entry? Reset one pointer.
>
> Cycle length? Complete one lap.
>
> Middle element? Let fast reach the end.
>
> Duplicate in a constrained array? Treat values as pointers.
>
> Reorder list? Find middle, reverse and merge.
>
> Circular movement? Use modulo.
>
> Rearrange elements? Use read and write pointers.
