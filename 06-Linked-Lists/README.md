# Pattern 06 — Linked Lists

## 📚 Table of Contents

- [Part 1 — Linked List Fundamentals](#part-1--linked-list-fundamentals)
- [Part 2 — In-Place Linked List Reversal](#part-2--in-place-linked-list-reversal)
- [Part 3 — Fixed Gap Two Pointers](#part-3--fixed-gap-two-pointers)
- [Important Python Concepts](#5-important-python-concepts)
- [Problems Practiced](#6-problems-practiced)
  - [LC 92 — Reverse Linked List II](#problem-1--lc-92-reverse-linked-list-ii)
  - [LC 19 — Remove Nth Node From End of List](#problem-2--lc-19-remove-nth-node-from-end-of-list)
- [Important Python Tricks](#7-important-python-tricks)
- [Common Mistakes](#8-common-mistakes)
- [Edge Cases Checklist](#9-edge-cases-checklist)
- [Complexity Cheat Sheet](#10-complexity-cheat-sheet)
- [Formula Revision Cheat Sheet](#11-formula-revision-cheat-sheet)
- [Interview Follow-Up Questions](#12-interview-follow-up-questions)
- [Practice Tracker](#13-practice-tracker)
- [Final Revision Before Interview](#14-final-revision-before-interview)
- [Final Memory Tricks](#15-final-memory-tricks)

---

# Part 1 — Linked List Fundamentals

## 🎯 Concepts Covered

- [x] Linked List Fundamentals
- [x] Singly Linked List
- [x] Doubly Linked List
- [x] Circular Linked List
- [x] Node Structure
- [x] Head and Tail Pointers
- [x] Node References
- [x] Linked List Traversal
- [x] Finding Linked List Length
- [x] Node Insertion
- [x] Node Deletion
- [x] Dummy Node Technique
- [x] Previous and Current Pointers
- [x] Preserving Next Node References
- [x] In-Place Linked List Reversal
- [x] Partial Linked List Reversal
- [x] Head Insertion Technique
- [x] Three-Pointer Reversal Technique
- [x] Reconnecting Reversed Linked Lists
- [x] Two-Pointer Technique
- [x] Fixed Gap Technique
- [x] Single-Pass Traversal
- [x] Two-Pass Traversal
- [x] Removing Nodes from the End
- [x] Head Removal Handling
- [x] Null Pointer Checks
- [x] Pointer Manipulation
- [x] Constant Auxiliary Space Optimization

---

## 1. What is a Linked List?

A linked list is a linear data structure consisting of
individual nodes connected through references.

Each node stores a value and a reference to the next node
in the sequence.

Unlike arrays, linked list nodes do not need to occupy
consecutive memory locations.

### Example

```text
1 → 2 → 3 → 4 → 5 → None
```

Each number represents a node containing:

- A value.
- A reference to the next node.

### Node Structure

```python
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
```

### Important Properties

| Property | Purpose |
|----------|---------|
| `node.val` | Stores the value of the node |
| `node.next` | References the next node |
| `head` | References the first node |
| `tail` | References the last node |
| `None` | Represents the absence of a node |

### Creating Individual Nodes

```python
first = ListNode(10)

second = ListNode(20)

third = ListNode(30)
```

Initially:

```text
10 → None

20 → None

30 → None
```

### Connecting Nodes

```python
first.next = second

second.next = third

head = first
```

Result:

```text
10 → 20 → 30 → None
```

### Accessing Node Values

```python
head.val

# 10
```

```python
head.next.val

# 20
```

```python
head.next.next.val

# 30
```

```python
head.next.next.next

# None
```

### Important Observation

A linked list variable stores a reference to a node.

Changing a variable's reference and modifying a node's
connection are different operations.

```python
curr = head
```

Both variables reference the same node.

```python
curr = curr.next
```

This moves the current pointer without modifying the
original linked list.

```python
curr.next = None
```

This modifies the actual connection stored inside the node.

---

## Types of Linked Lists

### Singly Linked List

Each node contains a value and a reference to the next node.

```text
1 → 2 → 3 → 4 → None
```

### Implementation

```python
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
```

### Properties

- Traversal is forward.
- Each node stores one next reference.
- Removing a node generally requires its predecessor.
- Reversal requires modifying next references.

---

### Doubly Linked List

Each node contains references to both the previous and
next nodes.

```text
None ← 1 ⇄ 2 ⇄ 3 ⇄ 4 → None
```

### Implementation

```python
class DoublyListNode:
    def __init__(self, val=0, prev=None, next=None):
        self.val = val
        self.prev = prev
        self.next = next
```

### Properties

- Supports forward and backward traversal.
- Each node stores two references.
- A known node can be removed in O(1) time.
- Frequently used in cache implementations.

### Related Problem

- LC 146 — LRU Cache

---

### Circular Linked List

The last node references the first node instead of None.

```python
first = ListNode(1)

second = ListNode(2)

third = ListNode(3)

first.next = second
second.next = third
third.next = first
```

### Properties

- There is no terminating None reference.
- Traversal can continue indefinitely.
- Explicit termination conditions are required.
- Fast and slow pointers can detect cycles.

### Important Warning

The following traversal does not terminate for a circular
linked list.

```python
while curr:
    curr = curr.next
```

For a known circular linked list, stop when the traversal
returns to the starting node.

### Related Problems

- LC 141 — Linked List Cycle
- LC 142 — Linked List Cycle II

---

## 2. Array vs Linked List

Arrays and linked lists are both linear data structures,
but they organize and access elements differently.

### Array

```python
nums = [10, 20, 30, 40, 50]
```

Accessing an element by index:

```python
nums[3]

# 40
```

Time Complexity: O(1)

### Linked List

```text
10 → 20 → 30 → 40 → 50
```

To access the fourth node:

```python
curr = head

for _ in range(3):
    curr = curr.next

print(curr.val)

# 40
```

Time Complexity: O(n) in the worst case.

### Comparison

| Feature | Array / Python List | Singly Linked List |
|---------|---------------------|--------------------|
| Memory Organization | Contiguous array of entries | Individually linked nodes |
| Random Access | O(1) | O(n) |
| Search | O(n) | O(n) |
| Insert at Beginning | O(n) | O(1) |
| Insert at End | O(1) amortized | O(1) with tail pointer |
| Insert After Known Node | O(n) worst case | O(1) |
| Delete First Element | O(n) | O(1) |
| Delete After Known Node | O(n) worst case | O(1) |
| Delete Last Element | O(1) amortized | O(n) |
| Find Length | O(1) | O(n) without stored length |
| Reverse | O(n) | O(n) |
| Additional Node References | No per-element next pointer | One next pointer per node |
| Backward Traversal | Supported by indexing | Not directly supported |

### Important Interview Observation

Linked list insertion and deletion are O(1) only when
the required node or predecessor is already available.

Searching for that position can still require O(n) time.

### Example — Delete an Element

Array:

```python
nums = [1, 2, 3, 4, 5]

nums.pop(2)
```

Elements after index two must shift.

Linked List:

```text
1 → 2 → 3 → 4 → 5
```

If we already have a reference to node 2:

```python
prev.next = prev.next.next
```

Result:

```text
1 → 2 → 4 → 5
```

Only one connection needs to change.

---

## 3. How to Identify Linked List Patterns

Look for the following keywords in a problem.

| Problem Statement | Possible Technique |
|-------------------|--------------------|
| Traverse linked list | Current Pointer |
| Find linked list length | Traversal + Counter |
| Remove a node | Previous Pointer |
| Remove first node | Update Head |
| Head might change | Dummy Node |
| Reverse entire linked list | Three Pointers |
| Reverse a portion of linked list | Head Insertion / Partial Reversal |
| Reverse every K nodes | Group Reversal |
| Find middle node | Fast and Slow Pointers |
| Detect a cycle | Floyd's Cycle Detection |
| Find cycle starting point | Fast and Slow Pointers |
| Find Nth node from end | Fixed Gap Two Pointers |
| Remove Nth node from end | Fixed Gap + Predecessor |
| Merge sorted linked lists | Dummy Node + Two Pointers |
| Find intersection | Pointer Switching |
| Check palindrome | Middle + Reverse + Compare |
| Reorder linked list | Middle + Reverse + Merge |
| Add two numbers | Dummy Node + Carry |
| Partition linked list | Multiple Dummy Nodes |
| Remove duplicates from sorted list | Adjacent Node Comparison |
| Sort linked list | Merge Sort |
| Copy random pointer list | HashMap / Interleaving |
| Rotate linked list | Length + Circular Connection |
| Implement LRU Cache | HashMap + Doubly Linked List |

### Important Identification Questions

Before solving a linked list problem, ask yourself:

1. Can the original head change?
2. Do I need a dummy node?
3. Do I need to preserve the previous node?
4. Will changing a pointer disconnect the remaining list?
5. Should I save the next node before modifying a connection?
6. Do I need to find the middle of the list?
7. Do I need to find a node relative to the end?
8. Can I maintain a fixed distance between two pointers?
9. Should the pointers move at different speeds?
10. Am I reversing the entire list or only a portion?
11. Do I need to reconnect multiple linked list segments?
12. Can I solve the problem in a single traversal?
13. Can I avoid allocating additional nodes?
14. Am I modifying node values or actual connections?
15. What happens when the list contains only one node?

### Core Question to Ask Yourself

> Which node references must I preserve before modifying
> the current connection?

This question prevents many common linked list mistakes.

---

# 4. Important Linked List Variations

## Variation 1 — Standard Linked List Traversal

### When to Use

- Visit every node.
- Print node values.
- Find a specific value.
- Calculate the length of a linked list.
- Find the last node.

### Core Intuition

Start at the head and repeatedly follow the next reference
until reaching None.

### Template

```python
curr = head

while curr:
    print(curr.val)

    curr = curr.next
```

### Example

```text
10 → 20 → 30 → 40 → None
```

### Dry Run

| Iteration | Current Node | Next Node |
|-----------|--------------|-----------|
| 1 | 10 | 20 |
| 2 | 20 | 30 |
| 3 | 30 | 40 |
| 4 | 40 | None |

Output:

```python
[10, 20, 30, 40]
```

### Why Use a Separate Current Pointer?

```python
curr = head
```

This preserves the reference to the beginning of the list.

If we directly move `head`:

```python
while head:
    head = head.next
```

The local head variable eventually becomes None.

The nodes themselves are not modified, but we lose our
local reference to the original starting node.

Time Complexity: O(n)

Space Complexity: O(1)

---

## Variation 2 — Finding Linked List Length

### When to Use

- Calculate the total number of nodes.
- Convert a position from the end into a position from the beginning.
- Find a midpoint using length.
- Rotate a linked list.
- Divide a linked list into two portions.

### Template

```python
curr = head

length = 0

while curr:
    length += 1

    curr = curr.next
```

### Example

```text
1 → 2 → 3 → 4 → 5 → None
```

### Dry Run

| Iteration | Current Node | Length |
|-----------|--------------|--------|
| Initial | 1 | 0 |
| 1 | 1 | 1 |
| 2 | 2 | 2 |
| 3 | 3 | 3 |
| 4 | 4 | 4 |
| 5 | 5 | 5 |

Final result:

```python
length = 5
```

### Common Mistake

Incorrect when calculating the number of nodes:

```python
curr = head
count = 0

while curr.next:
    count += 1

    curr = curr.next
```

This stops when the current pointer reaches the last node.

The last node is never counted.

### Example

```text
1 → 2 → 3 → 4 → 5
```

| Condition | Count |
|-----------|-------|
| `while curr` | 5 |
| `while curr.next` | 4 |

### Important Difference

```python
while curr:
```

Processes every node, including the last node.

```python
while curr.next:
```

Stops at the last node and requires `curr` to be non-null.

### Edge Case

```python
head = ListNode(1)
```

Using:

```python
while curr.next:
```

Produces:

```python
count = 0
```

Using:

```python
while curr:
```

Produces:

```python
count = 1
```

Time Complexity: O(n)

Space Complexity: O(1)

---

## Variation 3 — Dummy Node Technique

### When to Use

- The original head might change.
- Removing the first node.
- Inserting before the head.
- Reversing from the beginning.
- Merging linked lists.
- Building a new linked list.
- Partitioning a linked list.

### Core Intuition

A dummy node is an additional temporary node placed
before the original head.

It provides a predecessor for the first real node.

### Original Linked List

```text
1 → 2 → 3 → 4 → 5 → None
```

### Create Dummy Node

```python
dummy = ListNode(0, head)
```

Updated structure:

```text
Dummy → 1 → 2 → 3 → 4 → 5 → None
```

### Alternative Initialization

```python
dummy = ListNode(0)

dummy.next = head
```

Both implementations are equivalent.

### Why Use a Dummy Node?

Consider removing node 3.

```text
1 → 2 → 3 → 4 → 5
```

We can update node 2's next reference.

```python
prev.next = prev.next.next
```

However, removing node 1 requires changing the head because
there is no predecessor before node 1.

A dummy node creates that missing predecessor.

```text
Dummy → 1 → 2 → 3 → 4 → 5
```

Now the same deletion operation works.

```python
dummy.next = dummy.next.next
```

Result:

```text
Dummy → 2 → 3 → 4 → 5
```

### Return the Updated Head

```python
return dummy.next
```

### Why Don't We Return Dummy?

The dummy node is a temporary helper.

Returning it would introduce an additional unwanted node
into the result.

### Why Don't We Always Return Head?

The original head might have been removed or moved during
the operation.

`dummy.next` maintains the correct starting position
when its connection is updated appropriately.

### Dummy Node vs Explicit Head Handling

| Feature | Dummy Node | Without Dummy Node |
|---------|------------|--------------------|
| Additional Node | Yes | No |
| Space Complexity | O(1) | O(1) |
| Head Removal | Same general deletion logic | Explicit condition |
| Head Reversal | Simplified | Additional handling |
| Return Value | `dummy.next` | Updated head |
| Readability | Uniform pointer logic | Depends on problem |

### Important Observation

A dummy node is optional in many linked list problems.

Its main purpose is to simplify boundary cases and make
pointer manipulation more consistent.

### Related Problems

- LC 92 — Reverse Linked List II
- LC 19 — Remove Nth Node From End of List
- LC 21 — Merge Two Sorted Lists
- LC 2 — Add Two Numbers
- LC 86 — Partition List

---

## Variation 4 — Inserting a Node

### When to Use

- Insert a node at the beginning.
- Insert a node after an existing node.
- Build a linked list.
- Move a node to the front.
- Reconnect linked list segments.

### Insert at Beginning

Original list:

```text
2 → 3 → 4 → None
```

Create a new node:

```python
new_node = ListNode(1)
```

Connect it to the current head:

```python
new_node.next = head

head = new_node
```

Result:

```text
1 → 2 → 3 → 4 → None
```

### Shorter Implementation

```python
head = ListNode(1, head)
```

Time Complexity: O(1)

Space Complexity: O(1) for one new node

---

### Insert After a Known Node

Original list:

```text
1 → 2 → 4 → 5 → None
```

Suppose `prev` points to node 2.

Insert node 3.

```python
new_node = ListNode(3)

new_node.next = prev.next

prev.next = new_node
```

Result:

```text
1 → 2 → 3 → 4 → 5 → None
```

### Why Does Assignment Order Matter?

Incorrect:

```python
prev.next = new_node

new_node.next = prev.next
```

After the first operation, `prev.next` already references
the new node.

The second operation makes the new node point to itself.

This creates a cycle and disconnects the remaining list.

### Correct Order

```python
new_node.next = prev.next

prev.next = new_node
```

### Memory Trick

```text
Connect New Node to Remaining List

Then Connect Previous Node to New Node
```

---

## Variation 5 — Removing a Node

### When to Use

- Delete a node from a linked list.
- Remove duplicate nodes.
- Remove nodes satisfying a condition.
- Remove the Nth node from the end.
- Detach a node before inserting it elsewhere.

### Core Intuition

To delete a node from a singly linked list, connect its
predecessor directly to its successor.

### Example

```text
1 → 2 → 3 → 4 → 5 → None
```

Remove node 3.

```python
prev = head.next

target = prev.next
```

Current pointers:

```text
prev = 2

target = 3

target.next = 4
```

### Standard Deletion Formula

```python
prev.next = prev.next.next
```

Result:

```text
1 → 2 → 4 → 5 → None
```

### Expanded Implementation

```python
target = prev.next

prev.next = target.next
```

### Optional Explicit Detachment

```python
target = prev.next

prev.next = target.next

target.next = None
```

Explicitly detaching the removed node is generally unnecessary
for standard LeetCode deletion problems.

It can be useful if another reference to the removed node
is retained and its connection must also be cleared.

### Remove Head

```python
head = head.next
```

### Remove Tail

If `prev` references the second-last node:

```python
prev.next = None
```

### General Deletion Rules

| Requirement | Operation |
|-------------|-----------|
| Remove head | `head = head.next` |
| Remove node after prev | `prev.next = prev.next.next` |
| Remove tail using predecessor | `prev.next = None` |
| Preserve removed node | `target = prev.next` |
| Explicitly detach removed node | `target.next = None` |

### Complexity

Deleting a known node through its predecessor:

```text
Time Complexity = O(1)
```

Finding the predecessor:

```text
Time Complexity = O(n) worst case
```

---

## Variation 6 — Preserving the Next Node

### When to Use

- Reverse linked list connections.
- Move a node from one position to another.
- Split a linked list.
- Reorder nodes.
- Merge linked list segments.

### Core Intuition

Before modifying a node's next reference, preserve the
original next node whenever it is needed later.

### Example

```text
1 → 2 → 3 → 4 → None
```

Suppose:

```python
curr = head

prev = None
```

Incorrect:

```python
curr.next = prev

curr = curr.next
```

After the first statement:

```text
1 → None
```

The original reference to node 2 is lost from the
current traversal path.

The second statement moves `curr` to None.

### Correct Implementation

```python
next_node = curr.next

curr.next = prev

prev = curr

curr = next_node
```

### Step-by-Step

```text
Save Node 2

Reverse Node 1 Connection

Move Previous Pointer to Node 1

Move Current Pointer to Node 2
```

### Important Rule

> Before overwriting a pointer, determine whether its
> original reference will be needed later.

### Memory Trick

```text
SAVE → MODIFY → MOVE
```

---

# Part 2 — In-Place Linked List Reversal

## 🎯 Concepts Covered

- [x] Complete Linked List Reversal
- [x] Three-Pointer Technique
- [x] Partial Linked List Reversal
- [x] Head Insertion Technique
- [x] Dummy Node Initialization
- [x] Reversal Boundary Identification
- [x] Reversed Segment Head
- [x] Reversed Segment Tail
- [x] Reconnecting List Segments
- [x] Preserving Node References
- [x] Reversal from Head
- [x] Reversal Until Tail
- [x] Single-Node Reversal
- [x] Constant Space Reversal

---

## Variation 7 — Reverse Entire Linked List

### When to Use

- Reverse an entire linked list.
- Reverse a linked list segment.
- Check whether a linked list is a palindrome.
- Reverse nodes in groups.
- Reorder a linked list.

### Core Intuition

Reverse the direction of each next reference while
preserving access to the remaining unprocessed nodes.

### Original List

```text
1 → 2 → 3 → 4 → 5 → None
```

### Reversed List

```text
5 → 4 → 3 → 2 → 1 → None
```

### Three Important Pointers

| Pointer | Responsibility |
|---------|----------------|
| `prev` | Head of the already reversed portion |
| `curr` | Node currently being processed |
| `next_node` | Beginning of the remaining unprocessed portion |

### Initialization

```python
prev = None

curr = head
```

### Golden Reversal Formula

```python
next_node = curr.next

curr.next = prev

prev = curr

curr = next_node
```

### Complete Template

```python
def reverseList(head):
    prev = None
    curr = head

    while curr:
        next_node = curr.next

        curr.next = prev

        prev = curr

        curr = next_node

    return prev
```

---

### Dry Run

```python
head = [1, 2, 3, 4]
```

Initially:

```text
Reversed: None

Remaining: 1 → 2 → 3 → 4 → None
```

```python
prev = None

curr = 1
```

### Iteration 1

Save the next node:

```python
next_node = curr.next

# Node 2
```

Reverse the current connection:

```python
curr.next = prev
```

Move both pointers:

```python
prev = curr

curr = next_node
```

Updated state:

```text
Reversed: 1 → None

Remaining: 2 → 3 → 4 → None
```

---

### Iteration 2

```python
next_node = curr.next

# Node 3

curr.next = prev

prev = curr

curr = next_node
```

Updated state:

```text
Reversed: 2 → 1 → None

Remaining: 3 → 4 → None
```

---

### Iteration 3

Updated state:

```text
Reversed: 3 → 2 → 1 → None

Remaining: 4 → None
```

---

### Iteration 4

Updated state:

```text
Reversed: 4 → 3 → 2 → 1 → None

Remaining: None
```

### Dry Run Summary

| Iteration | Node Processed | Saved Next | Previous After Update | Current After Update |
|-----------|----------------|------------|-----------------------|----------------------|
| Initial | — | — | None | 1 |
| 1 | 1 | 2 | 1 | 2 |
| 2 | 2 | 3 | 2 | 3 |
| 3 | 3 | 4 | 3 | 4 |
| 4 | 4 | None | 4 | None |

### Why Return Previous?

At the end of traversal:

```python
curr = None
```

The previous pointer references the first node of the
completely reversed linked list.

```python
return prev
```

### Output

```python
[4, 3, 2, 1]
```

Time Complexity: O(n)

Space Complexity: O(1)

### Related Problem

- LC 206 — Reverse Linked List

### Memory Trick

```text
SAVE NEXT → REVERSE CONNECTION → MOVE PREV → MOVE CURR
```

---

## Variation 8 — Partial Linked List Reversal

### When to Use

- Reverse nodes between two positions.
- Reverse a specific segment.
- Reverse a fixed number of nodes.
- Reverse nodes in groups.

### Core Intuition

Divide the linked list into three logical portions.

1. Nodes before the reversal.
2. Nodes that need to be reversed.
3. Nodes after the reversal.

### Example

```python
head = [1, 2, 3, 4, 5]

left = 2
right = 4
```

| Portion | Nodes |
|---------|-------|
| Before reversal | `[1]` |
| Reversal portion | `[2, 3, 4]` |
| After reversal | `[5]` |

Original list:

```text
1 → 2 → 3 → 4 → 5
```

Reversed middle portion:

```text
4 → 3 → 2
```

Final list:

```text
1 → 4 → 3 → 2 → 5
```

### Important Pointers

| Pointer | Responsibility |
|---------|----------------|
| `dummy` | Handles changes to the original head |
| `before` | Node immediately before reversal |
| `tail` | Original first node of the reversal segment |
| `prev` | Head of the reversed segment |
| `curr` | First unprocessed node |
| `next_node` | Preserved next reference |

### Position Formulas

```python
steps_to_before = left - 1

nodes_to_reverse = right - left + 1
```

### Why `left - 1`?

The dummy node represents position zero.

To reach the node immediately before the left position,
move `left - 1` times.

| Left Position | Required Predecessor Position | Steps from Dummy |
|---------------|-------------------------------|------------------|
| 1 | 0 | 0 |
| 2 | 1 | 1 |
| 3 | 2 | 2 |
| 4 | 3 | 3 |

### Why `right - left + 1`?

Both endpoints are included in the reversal.

Example:

```python
left = 2
right = 4
```

```text
Positions = 2, 3, 4

Number of Nodes = 4 - 2 + 1

                = 3
```

### Reconnection Formula

```python
before.next = prev

tail.next = curr
```

### Template

```python
dummy = ListNode(0, head)

before = dummy

for _ in range(left - 1):
    before = before.next

curr = before.next

tail = curr

prev = None

for _ in range(right - left + 1):
    next_node = curr.next

    curr.next = prev

    prev = curr

    curr = next_node

before.next = prev

tail.next = curr

return dummy.next
```

Time Complexity: O(n)

Space Complexity: O(1)

### Related Problem

- LC 92 — Reverse Linked List II

---

## Variation 9 — Head Insertion Technique

### When to Use

- Reverse part of a linked list.
- Move successive nodes to the beginning of a segment.
- Reverse and reconnect a segment simultaneously.
- Perform in-place partial reversal.

### Core Intuition

Keep the node before the reversal fixed.

Keep the original first node of the reversal segment fixed
as the eventual tail.

Repeatedly remove the node immediately after the current
node and insert it at the beginning of the reversal segment.

### Example

```python
head = [1, 2, 3, 4, 5]

left = 2
right = 4
```

Initial list:

```text
1 → 2 → 3 → 4 → 5
```

First insertion:

```text
1 → 3 → 2 → 4 → 5
```

Second insertion:

```text
1 → 4 → 3 → 2 → 5
```

### Important Pointers

| Pointer | Responsibility |
|---------|----------------|
| `prev` | Fixed predecessor of the reversal portion |
| `curr` | Fixed original first node of reversal |
| `temp` | Node being moved to the front |

### Golden Formula

```python
temp = curr.next

curr.next = temp.next

temp.next = prev.next

prev.next = temp
```

### Step 1 — Save

```python
temp = curr.next
```

Save the node that needs to be moved.

### Step 2 — Detach

```python
curr.next = temp.next
```

Remove the saved node from its current position.

### Step 3 — Connect

```python
temp.next = prev.next
```

Connect the saved node to the current beginning of the
reversed segment.

### Step 4 — Insert

```python
prev.next = temp
```

Make the saved node the new beginning of the reversed
segment.

### Template

```python
dummy = ListNode(0, head)

prev = dummy

for _ in range(left - 1):
    prev = prev.next

curr = prev.next

for _ in range(right - left):
    temp = curr.next

    curr.next = temp.next

    temp.next = prev.next

    prev.next = temp

return dummy.next
```

### Why `right - left`?

The original first node is already part of the reversal
segment.

Only the remaining nodes must be moved to the front.

```text
Total Nodes = right - left + 1

Nodes to Move = Total Nodes - 1

              = right - left
```

### Why Do Previous and Current Remain Fixed?

The previous pointer always represents the node immediately
before the reversed segment.

The current pointer always represents the original starting
node, which becomes the tail.

Only the node being moved changes during each iteration.

### Memory Trick

```text
SAVE → DETACH → CONNECT → INSERT
```

Time Complexity: O(n)

Space Complexity: O(1)

---

## Variation 10 — Group Reversal Fundamentals

### When to Use

- Reverse every K nodes.
- Reverse alternating groups.
- Swap consecutive pairs.
- Process a linked list in fixed-size segments.

### Core Intuition

Repeat partial linked list reversal for every complete group
of K nodes.

### Example

```python
head = [1, 2, 3, 4, 5, 6, 7]

k = 3
```

Original groups:

```python
[1, 2, 3]

[4, 5, 6]

[7]
```

Reverse complete groups:

```python
[3, 2, 1]

[6, 5, 4]

[7]
```

Output:

```python
[3, 2, 1, 6, 5, 4, 7]
```

### Important Steps

1. Preserve the node before the current group.
2. Verify that K nodes remain.
3. Preserve the node after the group.
4. Reverse exactly K nodes.
5. Reconnect the reversed group.
6. Move to the next group.
7. Leave incomplete groups unchanged when required.

### Finding the Kth Node

```python
def getKth(curr, k):
    while curr and k > 0:
        curr = curr.next

        k -= 1

    return curr
```

When `curr` starts at the predecessor of a group,
the function returns the Kth node in that group or None
when insufficient nodes remain.

### Related Problems

- LC 24 — Swap Nodes in Pairs
- LC 25 — Reverse Nodes in k-Group

---

# Part 3 — Fixed Gap Two Pointers

## 🎯 Concepts Covered

- [x] Two-Pointer Fundamentals
- [x] Fixed Distance Between Pointers
- [x] Finding Nth Node From End
- [x] Removing Nth Node From End
- [x] Single-Pass Traversal
- [x] Two-Pass Traversal
- [x] Position Conversion
- [x] Predecessor Identification
- [x] Dummy Node Approach
- [x] Without Dummy Node Approach
- [x] Removing the Head
- [x] Removing the Tail
- [x] Single-Node Handling
- [x] Loop Termination Conditions
- [x] Fixed Gap vs Different Speeds

---

## Variation 11 — Fixed Gap Two Pointers

### When to Use

- Find the Nth node from the end.
- Remove the Nth node from the end.
- Maintain a fixed distance between nodes.
- Avoid calculating the linked list length.
- Solve a problem in one forward pass.

### Core Intuition

Initialize two pointers at the same position.

Move the fast pointer forward by a fixed number of steps.

Then move both pointers simultaneously at the same speed.

The distance between the two pointers remains constant.

### Example

```python
head = [1, 2, 3, 4, 5]

n = 2
```

Initially:

```python
slow = head

fast = head
```

| Pointer | Current Node |
|---------|--------------|
| Slow | 1 |
| Fast | 1 |

### Create a Gap of Two Steps

```python
for _ in range(n):
    fast = fast.next
```

| Movement | Slow | Fast |
|----------|------|------|
| Initial | 1 | 1 |
| First | 1 | 2 |
| Second | 1 | 3 |

The distance between the pointers is now two edges.

### Move Both Pointers

```python
while fast:
    slow = slow.next

    fast = fast.next
```

| Movement | Slow | Fast |
|----------|------|------|
| Initial | 1 | 3 |
| First | 2 | 4 |
| Second | 3 | 5 |
| Third | 4 | None |

The slow pointer now references node 4.

Node 4 is the second node from the end.

### Template — Find Nth Node From End

```python
def findNthFromEnd(head, n):
    slow = fast = head

    for _ in range(n):
        fast = fast.next

    while fast:
        slow = slow.next

        fast = fast.next

    return slow
```

This template assumes `1 <= n <= length`.

Time Complexity: O(L)

Space Complexity: O(1)

Where L is the number of nodes.

---

## Variation 12 — Finding vs Removing Nth Node From End

Finding a node and removing a node require different
termination conditions.

### Finding the Target Node

When finding a node, the slow pointer should stop
directly at the target.

```python
while fast:
    slow = slow.next

    fast = fast.next
```

### Removing the Target Node

When removing a node, the slow pointer should stop
immediately before the target.

```python
while fast.next:
    slow = slow.next

    fast = fast.next
```

This assumes fast is non-null before entering the loop.

### Example

```python
head = [1, 2, 3, 4, 5]

n = 2
```

After creating the gap:

```text
Slow = Node 1

Fast = Node 3
```

### Using `while fast`

| Iteration | Slow | Fast |
|-----------|------|------|
| Initial | 1 | 3 |
| 1 | 2 | 4 |
| 2 | 3 | 5 |
| 3 | 4 | None |

Final position:

```text
Slow = Target Node 4
```

### Using `while fast.next`

| Iteration | Slow | Fast |
|-----------|------|------|
| Initial | 1 | 3 |
| 1 | 2 | 4 |
| 2 | 3 | 5 |

Final position:

```text
Slow = Predecessor Node 3
```

Now we can delete node 4.

```python
slow.next = slow.next.next
```

### Comparison

| Requirement | Fast Pointer Stops At | Slow Pointer Stops At | Condition |
|-------------|-----------------------|-----------------------|-----------|
| Find Nth node | None | Target | `while fast` |
| Remove Nth node | Last node | Predecessor | `while fast.next` |

This comparison assumes both pointers initially start
at the head and the fast pointer moves n steps ahead,
with explicit head-removal handling when needed.

### Memory Trick

```text
FIND → Stop AT the target.

DELETE → Stop BEFORE the target.
```

---

## Variation 13 — Fixed Gap vs Fast and Slow Pointers

Both techniques use two pointers, but their movement
strategies are different.

### Fixed Gap Technique

```python
slow = fast = head

for _ in range(n):
    fast = fast.next

while fast:
    slow = slow.next

    fast = fast.next
```

The fast pointer moves ahead initially.

After initialization, both pointers move one step
during each iteration.

### Different Speed Technique

```python
slow = fast = head

while fast and fast.next:
    slow = slow.next

    fast = fast.next.next
```

The slow pointer moves one step.

The fast pointer moves two steps.

### Comparison

| Feature | Fixed Gap | Different Speeds |
|---------|-----------|------------------|
| Initial Gap | n steps | Usually zero |
| Slow Movement | One step | One step |
| Fast Movement | One step after initial gap | Two steps |
| Distance | Constant after initialization | Changes during traversal |
| Find Middle | Not the usual approach | Yes |
| Find Nth From End | Yes | No |
| Detect Cycle | No | Yes |
| Remove Nth From End | Yes | No |
| Time Complexity | O(L) | O(L) |
| Space Complexity | O(1) | O(1) |

### Pattern Recognition

```text
Middle Node → Different Speeds

Cycle Detection → Different Speeds

Nth Node From End → Fixed Gap

Remove Nth Node From End → Fixed Gap + Predecessor
```

---

# 5. Important Python Concepts

## ListNode Class

LeetCode generally provides the linked list node definition.

```python
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
```

### Create a Node

```python
node = ListNode(5)
```

```python
node.val

# 5

node.next

# None
```

### Create Connected Nodes

```python
head = ListNode(1, ListNode(2, ListNode(3)))
```

Equivalent to:

```text
1 → 2 → 3 → None
```

### Create a Dummy Node

```python
dummy = ListNode(0, head)
```

Equivalent to:

```text
Dummy → 1 → 2 → 3 → None
```

---

## Optional[ListNode] vs ListNode | None

### Using Optional

```python
from typing import Optional

def reverseList(head: Optional[ListNode]) -> Optional[ListNode]:
    pass
```

### Using Union Syntax

```python
def reverseList(head: ListNode | None) -> ListNode | None:
    pass
```

Both indicate that the variable may contain a ListNode
object or None.

The union operator syntax is supported directly in
Python 3.10 and later.

### Why Use Optional?

A linked list may be empty.

A deletion operation may also produce an empty linked list.

Example:

```python
head = [1]

n = 1
```

After removing the only node:

```python
head = None
```

---

## Node Reference vs Node Value

Consider:

```python
head = ListNode(10)

head.next = ListNode(20)
```

### Node Reference

```python
curr = head
```

`curr` references the same node as head.

### Node Value

```python
value = head.val
```

`value` contains the integer 10.

### Next Node Reference

```python
next_node = head.next
```

`next_node` references the node containing 20.

### Comparison

| Expression | Represents |
|------------|------------|
| `head` | First node object |
| `head.val` | Value stored in first node |
| `head.next` | Second node object |
| `head.next.val` | Value stored in second node |
| `head.next.next` | Third node or None |

### Important Interview Mistake

Incorrect when a node reference is required:

```python
curr = head.val
```

Now `curr` is an integer.

```python
curr.next
```

This raises an AttributeError.

Correct:

```python
curr = head
```

---

## Moving a Pointer vs Changing a Connection

This is one of the most important linked list concepts.

### Moving a Pointer

```python
curr = curr.next
```

This changes which node the local variable references.

The linked list structure remains unchanged.

### Changing a Connection

```python
curr.next = curr.next.next
```

This modifies the linked list structure by skipping
the next node.

### Example

```text
1 → 2 → 3 → 4
```

Initially:

```python
curr = head
```

After:

```python
curr = curr.next
```

```text
curr = Node 2

Original List = 1 → 2 → 3 → 4
```

After:

```python
curr.next = curr.next.next
```

```text
Original List = 1 → 2 → 4
```

### Important Difference

| Operation | Effect |
|-----------|--------|
| `curr = curr.next` | Move pointer |
| `curr.next = prev` | Reverse or redirect connection |
| `curr.next = None` | Disconnect following nodes |
| `curr.next = curr.next.next` | Skip next node |
| `curr.val = 10` | Modify stored value |

---

## Multiple Pointer Initialization

Instead of writing:

```python
slow = head

fast = head
```

We can write:

```python
slow = fast = head
```

Both variables initially reference the same node.

Moving one pointer does not automatically move the other.

### Example

```python
slow = fast = head

fast = fast.next
```

Now:

```text
slow = First Node

fast = Second Node
```

However, changing a node object through either reference
is visible through all references to that same node.

---

## None Checks

### Check Whether a Node Exists

```python
if curr is not None:
    print(curr.val)
```

Common shorthand for standard ListNode objects:

```python
if curr:
    print(curr.val)
```

### Check Whether the Next Node Exists

```python
if curr and curr.next:
    print(curr.next.val)
```

### Check Whether Two Forward Steps Are Safe

```python
if fast and fast.next:
    fast = fast.next.next
```

The result may be None, which is valid.

### Why Check `fast` Before `fast.next`?

If:

```python
fast = None
```

Then:

```python
fast.next
```

Raises:

```text
AttributeError: 'NoneType' object has no attribute 'next'
```

Correct:

```python
while fast and fast.next:
    fast = fast.next.next
```

Python evaluates conditions from left to right.

If the first condition is false, the second condition
is not evaluated.

This is called short-circuit evaluation.

---

## while curr vs while curr.next

### Using `while curr`

```python
curr = head

while curr:
    print(curr.val)

    curr = curr.next
```

For:

```text
1 → 2 → 3 → 4
```

Output:

```python
[1, 2, 3, 4]
```

Processes every node.

### Using `while curr.next`

```python
curr = head

while curr.next:
    print(curr.val)

    curr = curr.next
```

Output:

```python
[1, 2, 3]
```

Stops with `curr` pointing to node 4.

### Comparison

| Condition | Final Pointer | Common Purpose |
|-----------|---------------|----------------|
| `while curr` | None | Process every node |
| `while curr.next` | Last node | Locate tail |
| `while fast` | None | Find Nth node from end |
| `while fast.next` | Last node | Find predecessor with fixed gap |
| `while fast and fast.next` | None or last node | Middle / Cycle Detection |
| `while curr and curr.next` | None or last node | Compare adjacent nodes |

`while curr.next` requires `curr` to be non-null.

---

## Using range() for Fixed Pointer Movements

### Move K Steps

```python
for _ in range(k):
    curr = curr.next
```

### Move to Position K from Head

When head represents position one:

```python
for _ in range(k - 1):
    curr = curr.next
```

### Move to Position K from Dummy

When dummy represents position zero:

```python
for _ in range(k):
    curr = curr.next
```

### Move to the Predecessor of Position K from Dummy

```python
for _ in range(k - 1):
    curr = curr.next
```

### Important Observation

```python
range(0)
```

Produces no iterations.

This naturally handles cases where no movement is required.

Example:

```python
left = 1
```

```python
for _ in range(left - 1):
    prev = prev.next
```

The loop does not execute.

The previous pointer remains at the dummy node.

---

## Python Tuple Assignment for Pointer Manipulation

Python evaluates the right-hand side expressions before
performing assignments.

### Standard Reversal

```python
next_node = curr.next

curr.next = prev

prev = curr

curr = next_node
```

### Compact Alternative

```python
curr.next, prev, curr = prev, curr, curr.next
```

Both implementations perform the same reversal step
for a non-null current node.

### Which Should We Use in Interviews?

The expanded version is generally easier to explain,
debug and dry-run.

```python
next_node = curr.next
curr.next = prev
prev = curr
curr = next_node
```

Prefer clear pointer operations when learning a new pattern.

---

## Node Identity vs Node Value

### Compare Node Values

```python
if first.val == second.val:
    print("Same value")
```

### Compare Node Identity

```python
if first is second:
    print("Same node")
```

### Example

```python
first = ListNode(5)

second = ListNode(5)
```

```python
first.val == second.val

# True
```

```python
first is second

# False
```

The nodes contain the same value but are different objects.

### When Is Node Identity Important?

- Detecting linked list cycles.
- Finding linked list intersections.
- Identifying the beginning of a cycle.
- Verifying that actual nodes were preserved during reversal.

### Important Rule

Duplicate values do not necessarily indicate that two
pointers reference the same node.

---

## Converting a Python List into a Linked List

Useful when testing LeetCode solutions locally.

```python
def build_linked_list(values):
    dummy = ListNode(0)

    tail = dummy

    for value in values:
        tail.next = ListNode(value)

        tail = tail.next

    return dummy.next
```

### Example

```python
head = build_linked_list([1, 2, 3, 4, 5])
```

Result:

```text
1 → 2 → 3 → 4 → 5 → None
```

Time Complexity: O(n)

Space Complexity: O(n) for the constructed nodes

---

## Converting a Linked List into a Python List

```python
def linked_list_to_list(head):
    result = []

    curr = head

    while curr:
        result.append(curr.val)

        curr = curr.next

    return result
```

### Example

```python
head = build_linked_list([1, 2, 3, 4, 5])

print(linked_list_to_list(head))
```

Output:

```python
[1, 2, 3, 4, 5]
```

Time Complexity: O(n)

Output Space Complexity: O(n)

This helper assumes the linked list does not contain a cycle.

---

# 6. Problems Practiced

## Problem 1 — LC 92: Reverse Linked List II

[LeetCode Problem](https://leetcode.com/problems/reverse-linked-list-ii/)

**Difficulty:** Medium

**Pattern:** In-Place Linked List Reversal + Head Insertion

### Problem

Given the head of a singly linked list and two integers
`left` and `right`, reverse the nodes from position
`left` to position `right`, inclusive.

Return the updated head of the linked list.

Positions are 1-indexed.

### Constraints

- The number of nodes is between 1 and 500.
- `-500 <= Node.val <= 500`
- `1 <= left <= right <= length`

### Follow-Up

Can you solve the problem using a single traversal?

---

### Example 1 — Reverse Middle Portion

```python
head = [1, 2, 3, 4, 5]

left = 2
right = 4
```

Original:

```text
1 → 2 → 3 → 4 → 5
```

Reversed segment:

```text
4 → 3 → 2
```

Output:

```python
[1, 4, 3, 2, 5]
```

---

### Example 2 — Single Node

```python
head = [5]

left = 1
right = 1
```

Output:

```python
[5]
```

---

### Example 3 — Reverse from Head

```python
head = [1, 2, 3, 4, 5]

left = 1
right = 3
```

Output:

```python
[3, 2, 1, 4, 5]
```

---

### Example 4 — Reverse Until Tail

```python
head = [1, 2, 3, 4, 5]

left = 3
right = 5
```

Output:

```python
[1, 2, 5, 4, 3]
```

---

### Example 5 — Reverse Entire Linked List

```python
head = [1, 2, 3, 4, 5]

left = 1
right = 5
```

Output:

```python
[5, 4, 3, 2, 1]
```

---

### Brute Force — Stack

### Core Intuition

A stack follows the Last In First Out property.

If we store all nodes within the reversal segment and
pop them one by one, they naturally appear in reverse order.

### Approach

1. Create a dummy node pointing to the head.
2. Reach the node immediately before the reversal portion.
3. Store every node from left to right inside a stack.
4. Preserve the node immediately after the reversal portion.
5. Pop each node and reconnect it in reverse order.
6. Connect the final reversed node to the remaining list.
7. Return the updated head.

### Implementation

```python
class Solution:
    def reverseBetween(
        self, head: ListNode | None, left: int, right: int
    ) -> ListNode | None:

        dummy = ListNode(0, head)

        before = dummy

        for _ in range(left - 1):
            before = before.next

        curr = before.next

        stack = []

        # Store nodes within the reversal portion
        for _ in range(right - left + 1):
            stack.append(curr)

            curr = curr.next

        # Reconnect nodes in reverse order
        while stack:
            before.next = stack.pop()

            before = before.next

        # Connect the remaining linked list
        before.next = curr

        return dummy.next
```

### Brute Force Dry Run

```python
head = [1, 2, 3, 4, 5]

left = 2
right = 4
```

Initially:

```text
Dummy → 1 → 2 → 3 → 4 → 5
```

Move to the predecessor:

```python
before = 1
```

Store nodes in stack:

| Iteration | Node Added | Stack |
|-----------|------------|-------|
| 1 | 2 | `[2]` |
| 2 | 3 | `[2, 3]` |
| 3 | 4 | `[2, 3, 4]` |

The first remaining node is:

```python
curr = 5
```

Pop nodes:

| Iteration | Node Removed | Reconnected Prefix |
|-----------|--------------|--------------------|
| 1 | 4 | `1 → 4` |
| 2 | 3 | `1 → 4 → 3` |
| 3 | 2 | `1 → 4 → 3 → 2` |

Connect the remaining list:

```text
1 → 4 → 3 → 2 → 5
```

Output:

```python
[1, 4, 3, 2, 5]
```

**Time Complexity:** O(n)

**Space Complexity:** O(k)

Where:

```python
k = right - left + 1
```

### Bottleneck

We allocate additional memory to store nodes that
already exist in the linked list.

We can eliminate the stack by modifying the next
references directly.

---

### Optimal Approach 1 — Head Insertion Technique

This is the original submitted solution.

### Core Intuition

Keep the predecessor of the reversal portion fixed.

Keep the original starting node fixed as the eventual
tail of the reversed segment.

Repeatedly remove the node immediately following the
current node and insert it at the beginning of the
reversal portion.

Each operation increases the size of the reversed
segment by one.

### Important Variables

| Variable | Purpose |
|----------|---------|
| `dummy` | Handles changes to the original head |
| `prev` | Fixed node immediately before reversal |
| `curr` | Original starting node and eventual tail |
| `temp` | Node being moved to the front |

### Approach

1. Create a dummy node pointing to the original head.
2. Move the previous pointer forward `left - 1` times.
3. Initialize the current pointer at the first node to reverse.
4. Remove the node immediately after the current pointer.
5. Insert the removed node immediately after the previous pointer.
6. Repeat the insertion operation `right - left` times.
7. Return the node following the dummy node.

### Important Formula

```python
temp = curr.next

curr.next = temp.next

temp.next = prev.next

prev.next = temp
```

---

### Step 1 — Create Dummy Node

```python
dummy = ListNode(0, head)

prev = dummy
```

Original list:

```text
1 → 2 → 3 → 4 → 5
```

After creating dummy:

```text
Dummy → 1 → 2 → 3 → 4 → 5
```

### Why Use a Dummy Node?

If `left` equals one, the first node of the linked list
will change after reversal.

The dummy node provides a common predecessor regardless
of where the reversal starts.

---

### Step 2 — Reach the Predecessor

```python
for _ in range(left - 1):
    prev = prev.next
```

Consider:

```python
left = 2
```

```text
Required movements = 2 - 1

                   = 1
```

After moving once:

```python
prev = 1
```

### Step 3 — Initialize Current Pointer

```python
curr = prev.next
```

```python
curr = 2
```

The current node is the first node in the reversal portion.

This node will eventually become the last node of the
reversed portion.

---

### Complete Dry Run 1 — Reverse Middle Portion

```python
head = [1, 2, 3, 4, 5]

left = 2
right = 4
```

Initially:

```text
Dummy → 1 → 2 → 3 → 4 → 5 → None
```

After reaching the predecessor:

```python
prev = 1

curr = 2
```

Number of reversal operations:

```python
right - left

# 4 - 2 = 2
```

---

### Iteration 1

Current list:

```text
Dummy → 1 → 2 → 3 → 4 → 5
```

#### Step 1 — Save the Next Node

```python
temp = curr.next
```

Current pointers:

```text
prev = 1

curr = 2

temp = 3
```

Node 3 needs to move to the beginning of the reversal portion.

---

#### Step 2 — Detach the Temporary Node

```python
curr.next = temp.next
```

Node 2 now points to node 4.

Main list:

```text
Dummy → 1 → 2 → 4 → 5
```

Saved node:

```text
3 → 4 → 5
```

The temporary reference ensures node 3 remains accessible.

---

#### Step 3 — Connect Temporary Node to Current Front

```python
temp.next = prev.next
```

Since `prev.next` points to node 2:

```text
3 → 2 → 4 → 5
```

---

#### Step 4 — Insert Temporary Node at Front

```python
prev.next = temp
```

Node 1 now points to node 3.

Updated list:

```text
Dummy → 1 → 3 → 2 → 4 → 5
```

Current pointers:

```text
prev = 1

curr = 2
```

The previous and current pointers remain fixed.

---

### Iteration 2

Current list:

```text
Dummy → 1 → 3 → 2 → 4 → 5
```

#### Step 1 — Save the Next Node

```python
temp = curr.next
```

```text
temp = 4
```

---

#### Step 2 — Detach Temporary Node

```python
curr.next = temp.next
```

Node 2 now points to node 5.

Main list:

```text
Dummy → 1 → 3 → 2 → 5
```

Saved node:

```text
4 → 5
```

---

#### Step 3 — Connect Temporary Node to Current Front

```python
temp.next = prev.next
```

Since `prev.next` points to node 3:

```text
4 → 3 → 2 → 5
```

---

#### Step 4 — Insert Temporary Node at Front

```python
prev.next = temp
```

Node 1 now points to node 4.

Updated list:

```text
Dummy → 1 → 4 → 3 → 2 → 5
```

Return:

```python
dummy.next
```

### Final Output

```python
[1, 4, 3, 2, 5]
```

---

### Complete Dry Run Summary

| Iteration | Prev | Curr | Temp | Linked List |
|-----------|------|------|------|-------------|
| Initial | 1 | 2 | — | `[1, 2, 3, 4, 5]` |
| 1 | 1 | 2 | 3 | `[1, 3, 2, 4, 5]` |
| 2 | 1 | 2 | 4 | `[1, 4, 3, 2, 5]` |

### Pointer Changes

| Operation | Iteration 1 | Iteration 2 |
|-----------|-------------|-------------|
| `temp = curr.next` | 3 | 4 |
| `curr.next = temp.next` | 2 → 4 | 2 → 5 |
| `temp.next = prev.next` | 3 → 2 | 4 → 3 |
| `prev.next = temp` | 1 → 3 | 1 → 4 |

---

### Dry Run 2 — Reverse From Head

```python
head = [1, 2, 3, 4, 5]

left = 1
right = 3
```

Initially:

```text
Dummy → 1 → 2 → 3 → 4 → 5
```

Move previous pointer:

```python
left - 1

# 0
```

Therefore:

```text
prev = Dummy

curr = 1
```

Number of reversal operations:

```python
right - left

# 2
```

### Iteration 1

Move node 2 to the beginning.

```text
Dummy → 2 → 1 → 3 → 4 → 5
```

### Iteration 2

Move node 3 to the beginning.

```text
Dummy → 3 → 2 → 1 → 4 → 5
```

Return:

```python
dummy.next
```

Output:

```python
[3, 2, 1, 4, 5]
```

### Important Observation

The original head still references node 1.

Returning the original head would produce:

```python
[1, 4, 5]
```

Returning `dummy.next` provides the correct updated head.

---

### Dry Run 3 — Reverse Entire Linked List

```python
head = [1, 2, 3, 4, 5]

left = 1
right = 5
```

Initially:

```text
prev = Dummy

curr = 1
```

| Iteration | Temp | Linked List |
|-----------|------|-------------|
| Initial | — | `[1, 2, 3, 4, 5]` |
| 1 | 2 | `[2, 1, 3, 4, 5]` |
| 2 | 3 | `[3, 2, 1, 4, 5]` |
| 3 | 4 | `[4, 3, 2, 1, 5]` |
| 4 | 5 | `[5, 4, 3, 2, 1]` |

Output:

```python
[5, 4, 3, 2, 1]
```

---

### Dry Run 4 — Reverse Until Tail

```python
head = [1, 2, 3, 4, 5]

left = 3
right = 5
```

Initially:

```text
prev = 2

curr = 3
```

| Iteration | Temp | Linked List |
|-----------|------|-------------|
| Initial | — | `[1, 2, 3, 4, 5]` |
| 1 | 4 | `[1, 2, 4, 3, 5]` |
| 2 | 5 | `[1, 2, 5, 4, 3]` |

Output:

```python
[1, 2, 5, 4, 3]
```

The original starting node 3 becomes the new tail.

```python
curr.next = None
```

This happens naturally during the final detachment.

---

### Dry Run 5 — Left Equals Right

```python
head = [1, 2, 3, 4, 5]

left = 3
right = 3
```

Number of operations:

```python
right - left

# 0
```

The reversal loop does not execute.

Output:

```python
[1, 2, 3, 4, 5]
```

No special condition is necessary.

An optional early return can avoid unnecessary traversal.

```python
if left == right:
    return head
```

---

### Dry Run 6 — Single Node

```python
head = [5]

left = 1
right = 1
```

```python
left - 1

# 0
```

```python
right - left

# 0
```

Neither loop executes.

Output:

```python
[5]
```

---

### Why Does Pointer Assignment Order Matter?

Correct order:

```python
temp = curr.next

curr.next = temp.next

temp.next = prev.next

prev.next = temp
```

Suppose we update the previous pointer too early.

Incorrect:

```python
temp = curr.next

curr.next = temp.next

prev.next = temp

temp.next = prev.next
```

After:

```python
prev.next = temp
```

Both `prev.next` and `temp` reference the same node.

Therefore:

```python
temp.next = prev.next
```

Makes the temporary node point to itself.

This creates a cycle.

### Important Rule

Always connect the moved node to the previous front
before updating the predecessor's next reference.

---

### Why Don't We Move Curr During Reversal?

The current pointer represents the original first node
of the reversal segment.

That node becomes the tail of the reversed segment.

Every time we remove the next node and insert it at
the front, a new unprocessed node automatically becomes
`curr.next`.

Consider:

```text
1 → 2 → 3 → 4 → 5
```

Initially:

```text
curr = 2

curr.next = 3
```

After moving node 3:

```text
1 → 3 → 2 → 4 → 5

curr = 2

curr.next = 4
```

After moving node 4:

```text
1 → 4 → 3 → 2 → 5

curr = 2

curr.next = 5
```

Therefore, manually advancing curr would skip required
nodes and break the reversal logic.

---

### Code — Approach 1

```python
class Solution:
    def reverseBetween(
        self, head: ListNode | None, left: int, right: int
    ) -> ListNode | None:

        dummy = ListNode(0, head)
        prev = dummy

        # Reach the node immediately before reversal
        for _ in range(left - 1):
            prev = prev.next

        curr = prev.next

        for _ in range(right - left):
            # Save the next node
            temp = curr.next

            # Detach temp from its current position
            curr.next = temp.next

            # Insert temp at the beginning of reversed portion
            temp.next = prev.next
            prev.next = temp

        return dummy.next
```

### Complexity Analysis

#### First Loop

```python
for _ in range(left - 1):
    prev = prev.next
```

Number of iterations:

```text
left - 1
```

#### Second Loop

```python
for _ in range(right - left):
```

Number of iterations:

```text
right - left
```

#### Total

```text
(left - 1) + (right - left)

= right - 1
```

Since right cannot exceed the length of the list:

```text
Time Complexity = O(n)
```

Only a constant number of pointers and one dummy node
are maintained.

```text
Space Complexity = O(1)
```

### Key Takeaways — Approach 1

- Create a dummy node when the head might change.
- Move `left - 1` steps to reach the predecessor.
- Perform `right - left` head insertion operations.
- Keep `prev` and `curr` fixed during reversal.
- Move each successive unprocessed node to the front.
- Reconnection happens automatically.
- Preserve the temporary node before modifying connections.
- Return `dummy.next`.

---

### Optimal Approach 2 — Standard Three-Pointer Reversal

### Core Intuition

Reuse the standard complete linked list reversal technique.

Instead of reversing until the end of the linked list,
reverse exactly the number of nodes within the requested segment.

After reversal, reconnect both boundaries.

### Original List

```text
1 → 2 → 3 → 4 → 5
```

Reversal portion:

```text
2 → 3 → 4
```

After reversal:

```text
4 → 3 → 2
```

Required connections:

```text
1 → 4

2 → 5
```

Final list:

```text
1 → 4 → 3 → 2 → 5
```

### Important Variables

| Variable | Purpose |
|----------|---------|
| `dummy` | Handles original head modification |
| `before` | Node immediately before reversal |
| `tail` | Original first node of reversed segment |
| `prev` | Head of reversed portion |
| `curr` | Current node being processed |
| `next_node` | Preserves remaining linked list |

### Approach

1. Create a dummy node pointing to the head.
2. Move the before pointer `left - 1` steps.
3. Save the original first node of the reversal segment as tail.
4. Initialize the previous pointer to None.
5. Reverse exactly `right - left + 1` nodes.
6. Connect the predecessor to the new reversed head.
7. Connect the reversed tail to the remaining list.
8. Return `dummy.next`.

### Important Formulas

Number of nodes to reverse:

```python
right - left + 1
```

Reversal:

```python
next_node = curr.next

curr.next = prev

prev = curr

curr = next_node
```

Reconnection:

```python
before.next = prev

tail.next = curr
```

---

### Complete Dry Run

```python
head = [1, 2, 3, 4, 5]

left = 2
right = 4
```

Initially:

```text
Dummy → 1 → 2 → 3 → 4 → 5
```

### Step 1 — Reach the Predecessor

```python
before = dummy

for _ in range(left - 1):
    before = before.next
```

Result:

```text
before = Node 1
```

### Step 2 — Initialize Reversal Pointers

```python
curr = before.next

tail = curr

prev = None
```

Current state:

```text
before = 1

tail = 2

curr = 2

prev = None
```

Number of nodes to reverse:

```python
right - left + 1

# 3
```

---

### Iteration 1

Current node:

```text
curr = 2
```

Save next:

```python
next_node = curr.next

# Node 3
```

Reverse connection:

```python
curr.next = prev
```

Updated connection:

```text
2 → None
```

Move pointers:

```python
prev = curr

curr = next_node
```

Updated state:

```text
Reversed Portion: 2 → None

Remaining Portion: 3 → 4 → 5 → None
```

```text
prev = 2

curr = 3
```

---

### Iteration 2

Current node:

```text
curr = 3
```

Save next:

```python
next_node = curr.next

# Node 4
```

Reverse connection:

```python
curr.next = prev
```

Updated connection:

```text
3 → 2 → None
```

Move pointers:

```python
prev = curr

curr = next_node
```

Updated state:

```text
Reversed Portion: 3 → 2 → None

Remaining Portion: 4 → 5 → None
```

```text
prev = 3

curr = 4
```

---

### Iteration 3

Current node:

```text
curr = 4
```

Save next:

```python
next_node = curr.next

# Node 5
```

Reverse connection:

```python
curr.next = prev
```

Updated connection:

```text
4 → 3 → 2 → None
```

Move pointers:

```python
prev = curr

curr = next_node
```

Updated state:

```text
Reversed Portion: 4 → 3 → 2 → None

Remaining Portion: 5 → None
```

### Reversal Summary

| Iteration | Node Reversed | Saved Next | Prev After Update | Curr After Update |
|-----------|---------------|------------|-------------------|-------------------|
| Initial | — | — | None | 2 |
| 1 | 2 | 3 | 2 | 3 |
| 2 | 3 | 4 | 3 | 4 |
| 3 | 4 | 5 | 4 | 5 |

---

### Step 3 — Reconnect Both Boundaries

After reversal:

```text
before = 1

tail = 2

prev = 4

curr = 5
```

### First Connection

```python
before.next = prev
```

Node 1 now points to node 4.

```text
1 → 4 → 3 → 2 → None
```

### Second Connection

```python
tail.next = curr
```

Node 2 now points to node 5.

```text
1 → 4 → 3 → 2 → 5 → None
```

### Final Output

```python
[1, 4, 3, 2, 5]
```

---

### Why Do We Save Tail Before Reversal?

Initially:

```text
2 → 3 → 4
```

After reversal:

```text
4 → 3 → 2
```

The original starting node becomes the ending node.

We need a reference to this node to reconnect it with
the remaining linked list.

```python
tail = curr
```

Without this saved reference, we may need an additional
traversal to locate the reversed tail.

---

### Code — Approach 2

```python
class Solution:
    def reverseBetween(
        self, head: ListNode | None, left: int, right: int
    ) -> ListNode | None:

        dummy = ListNode(0, head)
        before = dummy

        # Reach the node before reversal
        for _ in range(left - 1):
            before = before.next

        curr = before.next

        # Original starting node becomes the reversed tail
        tail = curr

        prev = None

        # Reverse the required number of nodes
        for _ in range(right - left + 1):
            next_node = curr.next

            curr.next = prev

            prev = curr
            curr = next_node

        # Reconnect both boundaries
        before.next = prev
        tail.next = curr

        return dummy.next
```

**Time Complexity:** O(n)

**Space Complexity:** O(1)

### Key Takeaways — Approach 2

- Reuse the standard three-pointer reversal.
- Reverse exactly `right - left + 1` nodes.
- Save the original starting node as the eventual tail.
- Preserve the next node before reversing a connection.
- After reversal, `prev` is the new segment head.
- After reversal, `curr` is the first remaining node.
- Reconnect both boundaries explicitly.
- Return `dummy.next`.

---

### Comparison of All Approaches

| Feature | Stack | Head Insertion | Three-Pointer Reversal |
|---------|-------|----------------|------------------------|
| Time Complexity | O(n) | O(n) | O(n) |
| Auxiliary Space | O(k) | O(1) | O(1) |
| Additional Stack | Required | No | No |
| Dummy Node | Used | Used | Used |
| Reversal Iterations | k pops | k - 1 movements | k reversals |
| Previous Pointer | Moves during reconstruction | Fixed during reversal | Moves during reversal |
| Current Pointer | Moves during collection | Fixed during reversal | Moves during reversal |
| Reconnection | Explicit | Automatic | Explicit |
| Single Forward Pass | Collects before rebuilding | Yes | Yes |
| Reusable for Full Reversal | Less convenient | Supported | Highly reusable |
| Reusable for K-Group Reversal | Supported | Supported | Highly reusable |

Where:

```python
k = right - left + 1
```

### Which Approach Should We Use?

#### Head Insertion

Useful when:

- Reversing a specific portion of a linked list.
- We want to reconnect nodes during reversal.
- The predecessor is already available.
- We want to avoid a separate reconnection phase.

#### Three-Pointer Reversal

Useful when:

- Reusing standard linked list reversal logic.
- Reversing an entire linked list.
- Reversing nodes in groups.
- Reordering a linked list.
- Checking whether a linked list is a palindrome.

### Memory Trick

```text
HEAD INSERTION

SAVE → DETACH → CONNECT → INSERT
```

```text
THREE-POINTER REVERSAL

SAVE → REVERSE → MOVE → RECONNECT
```

---

## Problem 2 — LC 19: Remove Nth Node From End of List

[LeetCode Problem](https://leetcode.com/problems/remove-nth-node-from-end-of-list/)

**Difficulty:** Medium

**Pattern:** Two Pointers + Fixed Gap + Dummy Node

### Problem

Given the head of a linked list, remove the Nth node
from the end of the list and return its updated head.

### Constraints

- The number of nodes is between 1 and 30.
- `0 <= Node.val <= 100`
- `1 <= n <= length`

### Follow-Up

Can you solve the problem using a single traversal?

---

### Example 1 — Remove Middle Node

```python
head = [1, 2, 3, 4, 5]

n = 2
```

Original list:

```text
1 → 2 → 3 → 4 → 5
```

The second node from the end is node 4.

Output:

```python
[1, 2, 3, 5]
```

---

### Example 2 — Remove Only Node

```python
head = [1]

n = 1
```

Output:

```python
[]
```

---

### Example 3 — Remove Head

```python
head = [1, 2, 3, 4, 5]

n = 5
```

Output:

```python
[2, 3, 4, 5]
```

---

### Example 4 — Remove Tail

```python
head = [1, 2, 3, 4, 5]

n = 1
```

Output:

```python
[1, 2, 3, 4]
```

---

### Approach 1 — Two-Pass Traversal Without Dummy Node

This is the original approach developed during practice.

### Core Intuition

If we know the total length of the linked list, we can
convert the Nth position from the end into an index
from the beginning.

Then we can traverse the linked list again to reach
the predecessor and remove the target node.

### Mathematical Intuition

Consider:

```python
head = [1, 2, 3, 4, 5]

n = 2

length = 5
```

### Position Mapping

| Node | Position from Beginning | Index from Beginning | Position from End |
|------|-------------------------|----------------------|-------------------|
| 1 | 1 | 0 | 5 |
| 2 | 2 | 1 | 4 |
| 3 | 3 | 2 | 3 |
| 4 | 4 | 3 | 2 |
| 5 | 5 | 4 | 1 |

The target node is node 4.

### Important Formulas

Target position using 1-based indexing:

```python
target_position = length - n + 1
```

Target index using 0-based indexing:

```python
target_index = length - n
```

Predecessor index using 0-based indexing:

```python
previous_index = length - n - 1
```

### Example

```text
length = 5

n = 2
```

```text
Target Position = 5 - 2 + 1 = 4

Target Index = 5 - 2 = 3

Predecessor Index = 5 - 2 - 1 = 2
```

The predecessor is at index 2, which contains node 3.

### Approach

1. Traverse the entire linked list and calculate its length.
2. If length equals n, remove the head by returning `head.next`.
3. Move `length - n - 1` steps from the head.
4. Skip the target node by updating the predecessor's next reference.
5. Return the original head.

---

### Step 1 — Calculate Linked List Length

```python
curr = head

length = 0

while curr:
    length += 1

    curr = curr.next
```

### Why Use `while curr`?

We need to count every node, including the final node.

Using `while curr.next` would count only the connections
between consecutive nodes.

---

### Step 2 — Handle Head Removal

```python
if length == n:
    return head.next
```

When the Nth node from the end is the first node,
the next node becomes the updated head.

### Example

```python
head = [1, 2, 3, 4, 5]

n = 5

length = 5
```

```python
length == n

# True
```

Return:

```python
head.next
```

Output:

```python
[2, 3, 4, 5]
```

---

### Step 3 — Reach the Predecessor

```python
prev = head

for _ in range(length - n - 1):
    prev = prev.next
```

### Step 4 — Remove the Target Node

```python
prev.next = prev.next.next
```

### Step 5 — Return the Head

```python
return head
```

---

### Complete Dry Run

```python
head = [1, 2, 3, 4, 5]

n = 2
```

Initially:

```text
1 → 2 → 3 → 4 → 5 → None
```

### First Traversal — Calculate Length

| Iteration | Current Node | Length |
|-----------|--------------|--------|
| Initial | 1 | 0 |
| 1 | 1 | 1 |
| 2 | 2 | 2 |
| 3 | 3 | 3 |
| 4 | 4 | 4 |
| 5 | 5 | 5 |

Final length:

```python
length = 5
```

### Check Head Removal

```python
length == n

# 5 == 2 → False
```

### Calculate Required Steps

```python
length - n - 1

# 5 - 2 - 1 = 2
```

### Second Traversal

| Iteration | Previous Pointer |
|-----------|------------------|
| Initial | Node 1 |
| 1 | Node 2 |
| 2 | Node 3 |

Current state:

```text
prev = 3

prev.next = 4

prev.next.next = 5
```

### Delete Target

```python
prev.next = prev.next.next
```

Updated connection:

```text
3 → 5
```

Final list:

```text
1 → 2 → 3 → 5 → None
```

Output:

```python
[1, 2, 3, 5]
```

---

### Important Edge Case — Single Node

```python
head = [1]

n = 1
```

First traversal:

```python
length = 1
```

Check:

```python
length == n

# True
```

Return:

```python
head.next

# None
```

Output:

```python
[]
```

---

### Common Mistake from Practice

Original incorrect length calculation:

```python
curr = head
count = 0

while curr.next:
    count += 1

    curr = curr.next
```

### Why Does This Fail?

Consider:

```python
head = [1]

n = 1
```

Initially:

```python
curr.next = None
```

The loop never executes.

```python
count = 0
```

If we subsequently attempt:

```python
prev = head

curr = prev.next
```

Then:

```python
curr = None
```

Accessing:

```python
curr.next
```

Raises:

```text
AttributeError: 'NoneType' object has no attribute 'next'
```

### Corrected Length Calculation

```python
while curr:
    count += 1

    curr = curr.next
```

### Corrected Head Removal Check

```python
if count == n:
    return head.next
```

### Corrected Predecessor Calculation

```python
for _ in range(count - n - 1):
    prev = prev.next
```

---

### Code — Approach 1

```python
class Solution:
    def removeNthFromEnd(
        self, head: ListNode | None, n: int
    ) -> ListNode | None:

        curr = head
        length = 0

        # First pass: calculate linked list length
        while curr:
            length += 1
            curr = curr.next

        # Handle removal of the head
        if length == n:
            return head.next

        prev = head

        # Second pass: reach the predecessor
        for _ in range(length - n - 1):
            prev = prev.next

        # Skip the target node
        prev.next = prev.next.next

        return head
```

### Complexity Analysis

Let L represent the total number of nodes.

First traversal:

```text
O(L)
```

Second traversal:

```text
O(L - n)
```

Total:

```text
O(L) + O(L - n)

= O(L)
```

**Time Complexity:** O(L)

**Space Complexity:** O(1)

### Bottleneck

We traverse the list once to calculate its length and
then restart from the head to locate the predecessor.

We can eliminate the initial length calculation by
maintaining a fixed gap between two pointers.

---

### Optimal Approach 2 — Single Pass Without Dummy Node

This is the optimized approach submitted during practice.

### Core Intuition

Instead of calculating the total linked list length,
maintain a fixed distance of n edges between two pointers.

When the fast pointer reaches the last node, the slow
pointer will be positioned immediately before the target,
provided that the head-removal case has been handled.

### Important Variables

| Variable | Purpose |
|----------|---------|
| `head` | Original starting node |
| `slow` | Eventually reaches the predecessor |
| `fast` | Maintains a fixed gap ahead of slow |
| `n` | Required distance from the end |

### Approach

1. Initialize slow and fast at the head.
2. Move fast forward exactly n times.
3. If fast becomes None, return `head.next`.
4. Otherwise, move both pointers one step at a time
   until fast reaches the last node.
5. Skip the node immediately after slow.
6. Return the original head.

---

### Mathematical Intuition

Let:

```text
L = Length of linked list

n = Position from the end
```

After creating the gap:

```text
Slow Index = 0

Fast Index = n
```

The difference between the indices remains n.

```text
Fast Index - Slow Index = n
```

When fast reaches the last node:

```text
Fast Index = L - 1
```

Therefore:

```text
Slow Index = Fast Index - n

           = L - 1 - n

           = L - n - 1
```

This is exactly the predecessor index required
for removing the target node.

### Important Observation

The fixed distance eliminates the need to know the
length of the linked list beforehand.

---

### Step 1 — Initialize Both Pointers

```python
slow = fast = head
```

For:

```python
head = [1, 2, 3, 4, 5]
```

Initially:

```text
slow = Node 1

fast = Node 1
```

---

### Step 2 — Create a Fixed Gap

```python
for _ in range(n):
    fast = fast.next
```

For:

```python
n = 2
```

| Movement | Slow | Fast | Gap |
|----------|------|------|-----|
| Initial | 1 | 1 | 0 |
| First | 1 | 2 | 1 |
| Second | 1 | 3 | 2 |

Current pointers:

```text
slow = Node 1

fast = Node 3
```

---

### Step 3 — Check Whether the Head Must Be Removed

```python
if fast is None:
    return head.next
```

If moving n steps takes the fast pointer beyond the
last node, then n equals the length of the list under
the given constraints.

Therefore, the target is the head.

---

### Step 4 — Move Both Pointers Together

```python
while fast.next:
    fast = fast.next

    slow = slow.next
```

Both pointers move at the same speed.

The fixed gap remains unchanged.

---

### Step 5 — Skip the Target Node

```python
slow.next = slow.next.next
```

The slow pointer now directly connects to the node
following the target.

### Step 6 — Return Head

```python
return head
```

---

### Complete Dry Run 1 — Remove Middle Node

```python
head = [1, 2, 3, 4, 5]

n = 2
```

Initially:

```text
1 → 2 → 3 → 4 → 5 → None
```

```python
slow = head

fast = head
```

### Create Gap

| Iteration | Slow | Fast |
|-----------|------|------|
| Initial | 1 | 1 |
| 1 | 1 | 2 |
| 2 | 1 | 3 |

Current state:

```text
slow = 1

fast = 3
```

### Check Head Removal

```python
fast is None

# False
```

### Move Both Pointers

| Iteration | Slow | Fast | Fast.next |
|-----------|------|------|-----------|
| Initial | 1 | 3 | 4 |
| 1 | 2 | 4 | 5 |
| 2 | 3 | 5 | None |

Stop traversal because:

```python
fast.next is None
```

Current pointers:

```text
slow = 3

fast = 5
```

### Remove Target

```python
slow.next

# Node 4
```

```python
slow.next.next

# Node 5
```

Operation:

```python
slow.next = slow.next.next
```

Updated connection:

```text
3 → 5
```

Final linked list:

```text
1 → 2 → 3 → 5 → None
```

Output:

```python
[1, 2, 3, 5]
```

---

### Dry Run 2 — Remove Head

```python
head = [1, 2, 3, 4, 5]

n = 5
```

### Create Gap

| Iteration | Slow | Fast |
|-----------|------|------|
| Initial | 1 | 1 |
| 1 | 1 | 2 |
| 2 | 1 | 3 |
| 3 | 1 | 4 |
| 4 | 1 | 5 |
| 5 | 1 | None |

Now:

```python
fast is None

# True
```

This means the required target is the head.

Return:

```python
head.next
```

Output:

```python
[2, 3, 4, 5]
```

### Why Do We Need This Condition?

Without this condition, the next operation would be:

```python
while fast.next:
```

Since fast is None, this raises an AttributeError.

Handling head removal explicitly prevents the error.

---

### Dry Run 3 — Single Node

```python
head = [1]

n = 1
```

Initially:

```text
slow = 1

fast = 1
```

Move fast once:

```python
fast = fast.next

# None
```

Check:

```python
if fast is None:
    return head.next
```

Output:

```python
[]
```

---

### Dry Run 4 — Remove Last Node

```python
head = [1, 2, 3, 4, 5]

n = 1
```

### Create Gap

```text
slow = 1

fast = 2
```

### Move Both Pointers

| Iteration | Slow | Fast |
|-----------|------|------|
| Initial Gap | 1 | 2 |
| 1 | 2 | 3 |
| 2 | 3 | 4 |
| 3 | 4 | 5 |

Current state:

```text
slow = 4

slow.next = 5

slow.next.next = None
```

Operation:

```python
slow.next = slow.next.next
```

Equivalent to:

```python
slow.next = None
```

Output:

```python
[1, 2, 3, 4]
```

---

### Dry Run 5 — Remove Second Node

```python
head = [1, 2, 3, 4, 5]

n = 4
```

After creating the gap:

```text
slow = 1

fast = 5
```

Since fast already references the last node:

```python
while fast.next:
```

The loop does not execute.

Remove:

```python
slow.next = slow.next.next
```

Updated connection:

```text
1 → 3
```

Output:

```python
[1, 3, 4, 5]
```

---

### Why Use `while fast.next` Instead of `while fast`?

Consider:

```python
head = [1, 2, 3, 4, 5]

n = 2
```

After creating the gap:

```text
slow = 1

fast = 3
```

### Incorrect for This Deletion Implementation

```python
while fast:
    fast = fast.next

    slow = slow.next
```

| Iteration | Slow | Fast |
|-----------|------|------|
| Initial | 1 | 3 |
| 1 | 2 | 4 |
| 2 | 3 | 5 |
| 3 | 4 | None |

The slow pointer reaches node 4.

But node 4 is the target itself.

Using:

```python
slow.next = slow.next.next
```

Would incorrectly remove node 5.

### Correct

```python
while fast.next:
    fast = fast.next

    slow = slow.next
```

| Iteration | Slow | Fast |
|-----------|------|------|
| Initial | 1 | 3 |
| 1 | 2 | 4 |
| 2 | 3 | 5 |

The slow pointer stops at node 3.

Node 3 is the predecessor of the target.

```python
slow.next = slow.next.next
```

Correctly removes node 4.

---

### Submitted Deletion Approach

```python
target = slow.next

slow.next = target.next
```

### Simplified Deletion Approach

```python
slow.next = slow.next.next
```

Both implementations are correct.

The first version is useful if we need to preserve
a reference to the removed node.

The second version is sufficient when we only need
to update the linked list.

---

### Code — Approach 2

```python
class Solution:
    def removeNthFromEnd(
        self, head: ListNode | None, n: int
    ) -> ListNode | None:

        slow = fast = head

        # Create a fixed gap of n steps
        for _ in range(n):
            fast = fast.next

        # Handle removal of the original head
        if fast is None:
            return head.next

        # Move both pointers until fast reaches the last node
        while fast.next:
            fast = fast.next
            slow = slow.next

        # Skip the target node
        slow.next = slow.next.next

        return head
```

### Complexity Analysis

Let L represent the linked list length.

Initial fast pointer movement:

```text
n steps
```

For a non-head deletion, the remaining fast pointer movement:

```text
L - n - 1 steps
```

Total fast pointer movement:

```text
n + L - n - 1

= L - 1
```

The slow pointer advances only during the second phase.

Both pointers move forward without restarting from the head.

**Time Complexity:** O(L)

**Space Complexity:** O(1)

### Why Is This a Single-Pass Solution Despite Two Loops?

The first loop establishes the initial gap.

The second loop continues moving the same fast pointer
toward the end.

The fast pointer never restarts from the beginning.

The algorithm performs one forward scan with a trailing
slow pointer.

### Key Takeaways — Approach 2

- Initialize both pointers at the head.
- Move fast exactly n steps.
- Maintain a fixed distance between both pointers.
- Handle head removal when fast becomes None.
- Use `while fast.next` to reach the predecessor.
- Remove the target using one pointer update.
- Return the original head for non-head deletions.
- A dummy node is optional.

---

### Optimal Approach 3 — Single Pass With Dummy Node

### Core Intuition

Instead of handling head removal separately, create
a temporary dummy node before the head.

Initialize both pointers at the dummy node.

Maintain a fixed gap of n steps.

When the fast pointer reaches the last node, the slow
pointer will always reference the predecessor of the target.

This also works when the target is the original head.

### Important Variables

| Variable | Purpose |
|----------|---------|
| `dummy` | Temporary predecessor of the original head |
| `slow` | Predecessor of the target node |
| `fast` | Maintains the fixed gap |
| `n` | Position from the end |

### Approach

1. Create a dummy node pointing to the original head.
2. Initialize both slow and fast at the dummy node.
3. Move fast forward exactly n steps.
4. Move both pointers simultaneously until fast reaches the last node.
5. Skip the node immediately after slow.
6. Return `dummy.next`.

### Initialization

```python
dummy = ListNode(0, head)

slow = fast = dummy
```

### Gap Creation

```python
for _ in range(n):
    fast = fast.next
```

### Simultaneous Movement

```python
while fast.next:
    slow = slow.next

    fast = fast.next
```

### Deletion

```python
slow.next = slow.next.next
```

### Return

```python
return dummy.next
```

---

### Complete Dry Run 1 — Remove Middle Node

```python
head = [1, 2, 3, 4, 5]

n = 2
```

Initially:

```text
Dummy → 1 → 2 → 3 → 4 → 5 → None
```

```text
slow = Dummy

fast = Dummy
```

### Create Gap

| Iteration | Slow | Fast |
|-----------|------|------|
| Initial | Dummy | Dummy |
| 1 | Dummy | 1 |
| 2 | Dummy | 2 |

### Move Both Pointers

| Iteration | Slow | Fast | Fast.next |
|-----------|------|------|-----------|
| Initial | Dummy | 2 | 3 |
| 1 | 1 | 3 | 4 |
| 2 | 2 | 4 | 5 |
| 3 | 3 | 5 | None |

Stop traversal.

Current state:

```text
slow = Node 3

fast = Node 5
```

Delete:

```python
slow.next = slow.next.next
```

Updated list:

```text
Dummy → 1 → 2 → 3 → 5 → None
```

Return:

```python
dummy.next
```

Output:

```python
[1, 2, 3, 5]
```

---

### Dry Run 2 — Remove Head

```python
head = [1, 2, 3, 4, 5]

n = 5
```

Initially:

```text
Dummy → 1 → 2 → 3 → 4 → 5
```

### Create Gap

| Iteration | Slow | Fast |
|-----------|------|------|
| Initial | Dummy | Dummy |
| 1 | Dummy | 1 |
| 2 | Dummy | 2 |
| 3 | Dummy | 3 |
| 4 | Dummy | 4 |
| 5 | Dummy | 5 |

Now:

```python
fast.next is None

# True
```

The simultaneous movement loop does not execute.

The slow pointer remains at the dummy node.

```text
slow = Dummy

slow.next = Node 1

slow.next.next = Node 2
```

Delete:

```python
slow.next = slow.next.next
```

Updated list:

```text
Dummy → 2 → 3 → 4 → 5
```

Return:

```python
dummy.next
```

Output:

```python
[2, 3, 4, 5]
```

### Important Observation

No explicit head-removal condition is required.

The dummy node automatically provides the predecessor
of the original head.

---

### Dry Run 3 — Single Node

```python
head = [1]

n = 1
```

Initially:

```text
Dummy → 1 → None
```

Both pointers start at dummy.

After moving fast once:

```text
slow = Dummy

fast = Node 1
```

Since:

```python
fast.next is None
```

The simultaneous movement loop does not execute.

Delete:

```python
slow.next = slow.next.next
```

Equivalent to:

```python
dummy.next = None
```

Return:

```python
dummy.next
```

Output:

```python
[]
```

---

### Dry Run 4 — Remove Tail

```python
head = [1, 2, 3, 4, 5]

n = 1
```

| Iteration | Slow | Fast |
|-----------|------|------|
| Initial | Dummy | Dummy |
| Create Gap | Dummy | 1 |
| 1 | 1 | 2 |
| 2 | 2 | 3 |
| 3 | 3 | 4 |
| 4 | 4 | 5 |

Delete:

```python
slow.next = slow.next.next
```

Equivalent to:

```python
slow.next = None
```

Output:

```python
[1, 2, 3, 4]
```

---

### Why Is There No `fast is None` Check?

Both pointers start at the dummy node.

The dummy node represents position zero.

After moving fast exactly n steps, fast reaches position n.

Since the problem guarantees:

```text
1 <= n <= length
```

The fast pointer is guaranteed to reference a valid node.

Even when n equals the entire length, fast reaches
the last node instead of None.

Therefore:

```python
while fast.next:
```

Is safe under the supplied constraints.

---

### Code — Approach 3

```python
class Solution:
    def removeNthFromEnd(
        self, head: ListNode | None, n: int
    ) -> ListNode | None:

        dummy = ListNode(0, head)

        slow = fast = dummy

        # Create a fixed gap of n steps
        for _ in range(n):
            fast = fast.next

        # Reach the predecessor of the target
        while fast.next:
            slow = slow.next
            fast = fast.next

        # Remove the target node
        slow.next = slow.next.next

        return dummy.next
```

**Time Complexity:** O(L)

**Space Complexity:** O(1)

---

### Alternative Dummy Node Gap Convention

Another common implementation advances fast by `n + 1`
steps and continues until fast becomes None.

```python
dummy = ListNode(0, head)

slow = fast = dummy

for _ in range(n + 1):
    fast = fast.next

while fast:
    slow = slow.next
    fast = fast.next

slow.next = slow.next.next

return dummy.next
```

Both dummy-node conventions are correct under valid input
constraints.

### Important Comparison

| Starting Position | Initial Gap | Loop Condition | Head Check |
|-------------------|-------------|----------------|------------|
| Head | n | `while fast.next` | Required |
| Dummy | n | `while fast.next` | Not required |
| Dummy | n + 1 | `while fast` | Not required |

Avoid mixing the gap and termination conditions from
different implementations.

---

### Comparison of All Three Approaches

| Feature | Two Pass Without Dummy | Single Pass Without Dummy | Single Pass With Dummy |
|---------|------------------------|---------------------------|------------------------|
| Time Complexity | O(L) | O(L) | O(L) |
| Space Complexity | O(1) | O(1) | O(1) |
| Traversals | Two | One | One |
| Calculate Length | Yes | No | No |
| Initial Position | Head | Head | Dummy |
| Explicit Head Check | Yes | Yes | No |
| Additional Node | No | No | Yes |
| Fixed Gap | No | n | n |
| Deletion | Skip target | Skip target | Skip target |
| Return Value | Head or head.next | Head or head.next | dummy.next |
| Satisfies Single-Pass Follow-Up | No | Yes | Yes |

Where L represents the length of the linked list.

### Which Approach Should We Use?

#### Two-Pass Traversal

Useful when:

- Explaining the initial straightforward solution.
- Understanding position conversion.
- Practicing linked list length calculation.
- Establishing the predecessor index mathematically.

#### Single Pass Without Dummy Node

Useful when:

- Avoiding additional node allocation.
- Demonstrating the fixed gap technique.
- Handling head removal explicitly.
- Implementing a concise single-pass solution.

#### Single Pass With Dummy Node

Useful when:

- We want uniform deletion logic.
- The original head may change.
- We want to minimize special-case conditions.
- The interviewer prefers a reusable linked list template.

### Recommended Interview Approach

Both single-pass approaches are optimal.

The dummy-node approach provides uniform handling for
all valid deletion positions.

The without-dummy approach achieves the same complexity
while avoiding the additional temporary node.

### Memory Trick

```text
TWO PASS

COUNT → CALCULATE POSITION → REACH PREDECESSOR → DELETE
```

```text
SINGLE PASS WITHOUT DUMMY

CREATE GAP → CHECK HEAD → MOVE TOGETHER → DELETE
```

```text
SINGLE PASS WITH DUMMY

CREATE DUMMY → CREATE GAP → MOVE TOGETHER → DELETE
```

---

# 7. Important Python Tricks

```python
# Definition of a singly linked list node
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


# Create a node
node = ListNode(10)

# Create a node pointing to another node
node = ListNode(10, head)

# Create a dummy node
dummy = ListNode(0, head)

# Alternative dummy node initialization
dummy = ListNode(0)
dummy.next = head

# Initialize current pointer
curr = head

# Initialize previous pointer
prev = None

# Initialize two pointers
slow = fast = head

# Initialize two pointers at dummy
slow = fast = dummy

# Access node value
value = curr.val

# Access next node
next_node = curr.next

# Move pointer forward
curr = curr.next

# Move pointer forward twice when safe
if fast and fast.next:
    fast = fast.next.next

# Check whether node exists
if curr is not None:
    print(curr.val)

# Check whether next node exists
if curr and curr.next:
    print(curr.next.val)

# Traverse entire linked list
curr = head

while curr:
    curr = curr.next

# Reach the last node
curr = head

while curr and curr.next:
    curr = curr.next

# Calculate linked list length
length = 0
curr = head

while curr:
    length += 1
    curr = curr.next

# Move k steps from current position
for _ in range(k):
    curr = curr.next

# Insert a new node at the beginning
head = ListNode(value, head)

# Insert a node after a known predecessor
new_node.next = prev.next
prev.next = new_node

# Remove the head
head = head.next

# Remove the node after prev
prev.next = prev.next.next

# Preserve and detach a target node
target = prev.next
prev.next = target.next
target.next = None

# Disconnect the remaining list
curr.next = None

# Preserve next node before reversal
next_node = curr.next

# Standard reversal step
next_node = curr.next
curr.next = prev
prev = curr
curr = next_node

# Compact reversal step
curr.next, prev, curr = prev, curr, curr.next

# Reach predecessor of reversal portion from dummy
for _ in range(left - 1):
    before = before.next

# Number of nodes to reverse
k = right - left + 1

# Number of head insertion operations
operations = right - left

# Head insertion technique
temp = curr.next
curr.next = temp.next
temp.next = prev.next
prev.next = temp

# Reconnect reversed portion
before.next = prev
tail.next = curr

# Find target index from beginning
target_index = length - n

# Find predecessor index from beginning
previous_index = length - n - 1

# Create a fixed gap
for _ in range(n):
    fast = fast.next

# Handle head removal without dummy
if fast is None:
    updated_head = head.next

# Move pointers with fixed gap to locate target
while fast:
    slow = slow.next
    fast = fast.next

# Move pointers to locate predecessor
while fast.next:
    slow = slow.next
    fast = fast.next

# Find middle node
slow = fast = head

while fast and fast.next:
    slow = slow.next
    fast = fast.next.next

# Compare node identities
same_node = first is second

# Compare node values
same_value = first.val == second.val

# Retrieve updated head from dummy
updated_head = dummy.next
```

Each snippet is an independent reference and assumes
the relevant pointers have been initialized correctly.

---

# 8. Common Mistakes

| Mistake | Why It Fails | Correct Approach |
|---------|--------------|------------------|
| Using `while curr.next` to calculate length | Misses the last node | Use `while curr` |
| Accessing `curr.next` when curr is None | Raises AttributeError | Validate current node |
| Accessing `fast.next.next` without checks | Fast or next may be None | Check `fast and fast.next` |
| Moving head during traversal without saving it | Loses the original starting reference | Use a separate pointer |
| Confusing `curr` with `curr.val` | Integer values do not contain next references | Preserve node references |
| Changing `curr.next` before saving it | Disconnects the remaining list | Save next node first |
| Forgetting to initialize previous | Incorrect reversal connections | Start with `prev = None` |
| Returning curr after full reversal | Curr ends at None | Return prev |
| Returning original head after reversing from position one | Original head is now inside the list | Return dummy.next |
| Returning dummy itself | Adds an unwanted extra node | Return dummy.next |
| Using `left` instead of `left - 1` | Moves beyond the predecessor | Account for dummy position zero |
| Using `right - left` for standard reversal | Reverses one fewer node | Use `right - left + 1` |
| Using `right - left + 1` for head insertion | Moves one extra node | Use `right - left` |
| Advancing curr during head insertion | Skips required nodes | Keep curr fixed |
| Advancing prev during head insertion | Changes the insertion boundary | Keep prev fixed |
| Updating prev.next before temp.next | Can create a self-cycle | Connect temp before inserting |
| Forgetting to preserve the original segment start | Loses the reversed tail reference | Save tail before reversal |
| Forgetting the first reconnection | Original prefix misses the reversed head | Set `before.next = prev` |
| Forgetting the second reconnection | Remaining list becomes disconnected | Set `tail.next = curr` |
| Reversing node values instead of connections | Does not reverse actual node identities | Modify next pointers |
| Forgetting head removal without dummy | Cannot locate a predecessor before head | Handle `length == n` or `fast is None` |
| Creating a gap of incorrect size | Stops at incorrect node | Match initialization and loop condition |
| Using `while fast` with head start and n-step gap for deletion | Slow reaches target rather than predecessor | Use `while fast.next` |
| Checking `fast.next` when fast is None | Raises AttributeError | Handle head-removal case first |
| Moving fast two steps in fixed-gap problems | Changes the required distance | Move both pointers one step |
| Comparing values for cycle detection | Duplicate values can produce false matches | Compare node identities |
| Assuming dummy node requires O(n) space | Only one additional node is allocated | Auxiliary space remains O(1) |
| Assuming two loops always mean two passes | Loops may continue the same traversal | Track actual pointer movement |
| Ignoring invalid pointer order | Can create cycles or lose nodes | Dry-run every connection change |

---

## Most Important Mistake from Practice — Incorrect Length

### Incorrect

```python
curr = head
count = 0

while curr.next:
    count += 1

    curr = curr.next
```

### Correct

```python
curr = head
count = 0

while curr:
    count += 1

    curr = curr.next
```

### Comparison

| Input | Incorrect Count | Correct Count |
|-------|-----------------|---------------|
| `[1]` | 0 | 1 |
| `[1,2]` | 1 | 2 |
| `[1,2,3]` | 2 | 3 |
| `[1,2,3,4,5]` | 4 | 5 |

### Why Did Some Test Cases Still Work?

The original implementation used:

```python
for _ in range(count - n):
    prev = prev.next
```

Since the incorrect count was actually:

```text
count = length - 1
```

The calculation became:

```text
count - n

= length - 1 - n

= length - n - 1
```

This accidentally produced the correct predecessor index
for non-head deletions.

However, the head-removal case was still missing.

Once the length calculation is corrected, the movement
formula must also be corrected.

```python
for _ in range(length - n - 1):
    prev = prev.next
```

---

## Most Important Reversal Mistake — Losing References

Incorrect:

```python
curr.next = prev

prev = curr

curr = curr.next
```

The original next node is lost after the first statement.

Correct:

```python
next_node = curr.next

curr.next = prev

prev = curr

curr = next_node
```

Remember:

```text
Save the next reference before changing the current connection.
```

---

# 9. Edge Cases Checklist

## General Linked List

- [x] Empty linked list when permitted
- [x] Single-node linked list
- [x] Two-node linked list
- [x] Multiple-node linked list
- [x] Duplicate node values
- [x] Negative node values
- [x] Zero-valued nodes
- [x] Original head remains unchanged
- [x] Original head changes
- [x] Tail connection becomes None
- [x] No unintended cycles
- [x] No unintended disconnected nodes
- [x] Correct node reference preservation

## Reverse Linked List II

- [x] Reverse a middle portion
- [x] Reverse from the original head
- [x] Reverse until the last node
- [x] Reverse the complete linked list
- [x] Reverse a single node
- [x] Reverse exactly two nodes
- [x] Left equals right
- [x] Left equals one
- [x] Right equals linked list length
- [x] Preserve nodes before reversal
- [x] Preserve nodes after reversal
- [x] Reconnect both boundaries
- [x] Preserve the original starting node as tail
- [x] Return the updated head
- [x] Avoid additional array or stack

## Remove Nth Node From End

- [x] Remove only node
- [x] Remove original head
- [x] Remove last node
- [x] Remove middle node
- [x] Remove second node
- [x] Remove second-last node
- [x] N equals one
- [x] N equals linked list length
- [x] Fast becomes None after gap creation
- [x] Fast reaches the last node immediately
- [x] Slow stops at the predecessor
- [x] Correct fixed gap maintenance
- [x] Dummy node handling
- [x] Explicit head removal without dummy
- [x] Single-pass traversal

---

## Important Test Cases — LC 92

| Input | Left | Right | Expected Output | Reason |
|-------|------|-------|-----------------|--------|
| `[1]` | 1 | 1 | `[1]` | Single node |
| `[1,2]` | 1 | 2 | `[2,1]` | Reverse two nodes |
| `[1,2]` | 2 | 2 | `[1,2]` | No reversal |
| `[1,2,3]` | 1 | 3 | `[3,2,1]` | Entire list |
| `[1,2,3,4,5]` | 2 | 4 | `[1,4,3,2,5]` | Middle reversal |
| `[1,2,3,4,5]` | 1 | 3 | `[3,2,1,4,5]` | Head changes |
| `[1,2,3,4,5]` | 3 | 5 | `[1,2,5,4,3]` | Tail changes |
| `[1,2,3,4,5]` | 3 | 3 | `[1,2,3,4,5]` | Left equals right |
| `[1,2,3,4,5]` | 2 | 3 | `[1,3,2,4,5]` | Adjacent swap |
| `[1,2,3,4,5]` | 1 | 5 | `[5,4,3,2,1]` | Full reversal |
| `[1,1,2,2]` | 2 | 3 | `[1,2,1,2]` | Duplicate values |
| `[-1,-2,-3]` | 1 | 2 | `[-2,-1,-3]` | Negative values |

---

## Important Test Cases — LC 19

| Input | n | Expected Output | Reason |
|-------|---|-----------------|--------|
| `[1]` | 1 | `[]` | Remove only node |
| `[1,2]` | 1 | `[1]` | Remove tail |
| `[1,2]` | 2 | `[2]` | Remove head |
| `[1,2,3]` | 2 | `[1,3]` | Remove middle |
| `[1,2,3,4,5]` | 1 | `[1,2,3,4]` | Remove last node |
| `[1,2,3,4,5]` | 2 | `[1,2,3,5]` | Remove second-last |
| `[1,2,3,4,5]` | 3 | `[1,2,4,5]` | Remove middle |
| `[1,2,3,4,5]` | 4 | `[1,3,4,5]` | Remove second node |
| `[1,2,3,4,5]` | 5 | `[2,3,4,5]` | Remove head |
| `[1,1,1]` | 2 | `[1,1]` | Duplicate values |
| `[0,1,0]` | 2 | `[0,0]` | Zero-valued nodes |

---

## Useful Correctness Checks

### Check for Unintended Cycles

```python
def has_cycle(head):
    slow = fast = head

    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next

        if slow is fast:
            return True

    return False
```

### Verify Reversal

For LC 92, the number of nodes should remain unchanged.

```python
assert not has_cycle(result)

assert len(linked_list_to_list(result)) == len(values)
```

The expected value order can be generated using Python slicing
for testing purposes.

```python
expected = (
    values[:left - 1]
    + values[left - 1:right][::-1]
    + values[right:]
)

assert linked_list_to_list(result) == expected
```

### Verify Removal

For LC 19, exactly one node should be removed.

```python
assert not has_cycle(result)

assert len(linked_list_to_list(result)) == len(values) - 1
```

Expected result:

```python
target_index = len(values) - n

expected = values[:target_index] + values[target_index + 1:]

assert linked_list_to_list(result) == expected
```

### Verify Node Identity Preservation

For in-place reversal problems, verify that the resulting
list contains the same original node objects.

```python
def collect_nodes(head):
    nodes = []

    curr = head

    while curr:
        nodes.append(curr)

        curr = curr.next

    return nodes
```

Before reversal:

```python
original_nodes = collect_nodes(head)
```

After reversal:

```python
assert not has_cycle(result)

updated_nodes = collect_nodes(result)

expected_nodes = (
    original_nodes[:left - 1]
    + original_nodes[left - 1:right][::-1]
    + original_nodes[right:]
)

assert len(updated_nodes) == len(expected_nodes)

assert all(
    actual is expected
    for actual, expected in zip(updated_nodes, expected_nodes)
)
```

This verifies that the correct nodes were rearranged,
including cases with duplicate values.

---

# 10. Complexity Cheat Sheet

| Problem / Technique | Time Complexity | Auxiliary Space |
|---------------------|-----------------|-----------------|
| Traverse Entire Linked List | O(n) | O(1) |
| Calculate Length | O(n) | O(1) |
| Access Kth Node | O(k) | O(1) |
| Find Tail | O(n) | O(1) |
| Insert at Head | O(1) | O(1) |
| Insert After Known Node | O(1) | O(1) |
| Insert at Tail with Tail Reference | O(1) | O(1) |
| Insert at Tail without Tail Reference | O(n) | O(1) |
| Remove Head | O(1) | O(1) |
| Remove After Known Predecessor | O(1) | O(1) |
| Remove Tail from Singly Linked List | O(n) | O(1) |
| Reverse Entire List Iteratively | O(n) | O(1) |
| Reverse Entire List Recursively | O(n) | O(n) |
| Find Middle Node | O(n) | O(1) |
| Detect Cycle Using Two Pointers | O(n) | O(1) |
| Find Nth Node From End | O(n) | O(1) |
| LC 92 — Stack | O(n) | O(k) |
| LC 92 — Head Insertion | O(n) | O(1) |
| LC 92 — Three-Pointer Reversal | O(n) | O(1) |
| LC 19 — Two Pass | O(L) | O(1) |
| LC 19 — Single Pass Without Dummy | O(L) | O(1) |
| LC 19 — Single Pass With Dummy | O(L) | O(1) |
| Convert Linked List into Array | O(n) | O(n) output |
| Construct Linked List from Array | O(n) | O(n) output |

Where:

```text
n or L = Length of the linked list

k = Number of nodes in the reversal portion
```

---

## Important Python Operation Complexities

| Operation | Time Complexity | Additional Space |
|-----------|-----------------|------------------|
| `node.val` | O(1) | O(1) |
| `node.next` | O(1) | O(1) |
| `curr = curr.next` | O(1) | O(1) |
| `curr.next = prev` | O(1) | O(1) |
| `ListNode(value)` | O(1) | O(1) |
| `ListNode(0, head)` | O(1) | O(1) |
| `next_node = curr.next` | O(1) | O(1) |
| `prev.next = prev.next.next` | O(1) | O(1) |
| `first is second` | O(1) | O(1) |
| Pointer swapping | O(1) | O(1) |
| `stack.append(node)` | O(1) amortized | O(1) amortized per entry |
| `stack.pop()` | O(1) amortized | O(1) |
| Moving k nodes forward | O(k) | O(1) |
| Traversing n nodes | O(n) | O(1) |

---

## Why Is Head Insertion O(n)?

Consider the two loops.

### First Loop

```python
for _ in range(left - 1):
    prev = prev.next
```

Operations:

```text
left - 1
```

### Second Loop

```python
for _ in range(right - left):
    temp = curr.next

    curr.next = temp.next

    temp.next = prev.next

    prev.next = temp
```

Each iteration performs a constant number of operations.

Number of iterations:

```text
right - left
```

### Total

```text
O(left - 1) + O(right - left)

= O(right)

= O(n) in the worst case
```

The loops are consecutive.

---

## Why Are Both One-Pass and Two-Pass Solutions O(n)?

### Two-Pass Traversal

```text
First traversal = O(n)

Second traversal = O(n)

Total = O(2n)

      = O(n)
```

### Single-Pass Traversal

```text
Initial gap creation = O(k)

Remaining traversal = O(n - k)

Total = O(n)
```

Both solutions have the same asymptotic time complexity.

The single-pass approach avoids restarting the traversal
from the original head to locate the target.

---

## Why Does a Dummy Node Use O(1) Space?

```python
dummy = ListNode(0, head)
```

Only one additional node is created.

The number of additional nodes does not increase with
the input size.

Therefore:

```text
Auxiliary Space = O(1)
```

The dummy node stores a reference to the existing linked
list without copying it.

---

# 11. Formula Revision Cheat Sheet

| Concept | Formula |
|---------|---------|
| Create Node | `node = ListNode(value)` |
| Create Dummy | `dummy = ListNode(0, head)` |
| Updated Head | `dummy.next` |
| Move Forward | `curr = curr.next` |
| Move Two Steps | `fast = fast.next.next` |
| Preserve Next Node | `next_node = curr.next` |
| Reverse Connection | `curr.next = prev` |
| Remove Head | `head = head.next` |
| Skip Next Node | `prev.next = prev.next.next` |
| Disconnect Tail | `curr.next = None` |
| Insert at Beginning | `head = ListNode(value, head)` |
| Reach Position K from Head | `k - 1` steps |
| Reach Position K from Dummy | `k` steps |
| Reach Predecessor from Dummy | `k - 1` steps |
| Reversal Segment Length | `right - left + 1` |
| Head Insertion Operations | `right - left` |
| Target Position from Beginning | `length - n + 1` |
| Target Index from Beginning | `length - n` |
| Predecessor Index | `length - n - 1` |
| Fixed Gap | `n` steps |
| Find Nth From End | `while fast` with n-step gap |
| Remove Nth From End | `while fast.next` with n-step gap |
| Check Head Removal | `fast is None` after advancing from head |
| Two-Pass Head Removal | `length == n` |
| Find Middle | `slow.next` and `fast.next.next` |
| Compare Node Identity | `first is second` |
| Compare Node Values | `first.val == second.val` |

---

## Position Conversion Cheat Sheet

Consider:

```python
head = [10, 20, 30, 40, 50]
```

| Node | 1-Based Position | 0-Based Index | Position From End |
|------|------------------|---------------|-------------------|
| 10 | 1 | 0 | 5 |
| 20 | 2 | 1 | 4 |
| 30 | 3 | 2 | 3 |
| 40 | 4 | 3 | 2 |
| 50 | 5 | 4 | 1 |

### Convert Position From End to Position From Beginning

```python
position = length - n + 1
```

### Convert Position From End to Zero-Based Index

```python
index = length - n
```

### Find Predecessor Index

```python
previous_index = length - n - 1
```

### Example

```python
length = 5

n = 2
```

```text
Target Position = 4

Target Index = 3

Predecessor Index = 2
```

---

## Standard Reversal Formula

```python
next_node = curr.next

curr.next = prev

prev = curr

curr = next_node
```

| Operation | Purpose |
|-----------|---------|
| `next_node = curr.next` | Preserve remaining list |
| `curr.next = prev` | Reverse current connection |
| `prev = curr` | Extend reversed segment |
| `curr = next_node` | Continue traversal |

---

## Head Insertion Formula

```python
temp = curr.next

curr.next = temp.next

temp.next = prev.next

prev.next = temp
```

| Operation | Purpose |
|-----------|---------|
| `temp = curr.next` | Save node to move |
| `curr.next = temp.next` | Detach node |
| `temp.next = prev.next` | Connect to current segment front |
| `prev.next = temp` | Insert at front |

---

## Partial Reversal Reconnection Formula

```python
before.next = prev

tail.next = curr
```

```text
Before Reversal → New Reversed Head

Original Segment Start → Remaining List
```

---

## Fixed Gap Formula

```python
slow = fast = head

for _ in range(n):
    fast = fast.next
```

### Find Target

```python
while fast:
    slow = slow.next
    fast = fast.next

return slow
```

### Find Predecessor and Remove Target

```python
if fast is None:
    return head.next

while fast.next:
    slow = slow.next
    fast = fast.next

slow.next = slow.next.next

return head
```

---

## Dummy Node Position Cheat Sheet

```text
Dummy → 10 → 20 → 30 → 40 → 50
```

| Node | Position From Dummy | Steps From Head |
|------|---------------------|-----------------|
| Dummy | 0 | — |
| 10 | 1 | 0 |
| 20 | 2 | 1 |
| 30 | 3 | 2 |
| 40 | 4 | 3 |
| 50 | 5 | 4 |

### Important Observation

The dummy node naturally supports 1-indexed linked list
positions because it can be treated as position zero.

---

# 12. Interview Follow-Up Questions

## Linked List Fundamentals

### Why can't we directly access the Kth element of a linked list?

A linked list stores references to subsequent nodes.

To reach the Kth element, we must follow the next references
from the starting node.

This requires O(k) time.

### Why is insertion at the beginning O(1)?

We only need to create a node, connect it to the current
head and update the head reference.

No existing elements need to shift.

### Why is deletion O(1) when the predecessor is known?

Deleting the next node requires updating one connection.

```python
prev.next = prev.next.next
```

The traversal required to find that predecessor may still
take O(n) time.

### Why is removing the tail O(n) in a singly linked list?

Even if we know the tail node, we generally need to locate
its predecessor to update the final connection.

A singly linked list does not provide direct backward traversal.

### What is the difference between a node and a pointer?

A node stores data and references.

A pointer is a variable that refers to a node.

In Python, these pointers are object references.

### Why do we create a dummy node?

A dummy node provides a predecessor for the original head.

This simplifies operations that may modify the starting
node of the linked list.

### Is a dummy node mandatory?

No.

We can explicitly handle cases where the head changes.

A dummy node reduces special-case handling for many
linked list operations.

### Does creating a dummy node change the space complexity?

A single dummy node requires constant additional memory.

Therefore, the auxiliary space complexity remains O(1).

### Why do we return dummy.next?

The dummy node is only a temporary helper.

Its next reference points to the correct updated beginning
of the linked list.

### What is the difference between `curr = curr.next`
and `curr.next = curr.next.next`?

The first operation moves a local pointer.

The second operation modifies the actual linked list
by removing the next node from the traversal path.

### Why do we preserve the next node before reversing?

Reversing the current connection replaces the reference
to the original next node.

Saving it allows us to continue processing the remaining list.

### Do we need to explicitly delete removed nodes in Python?

Generally, no.

Once an object is no longer reachable through any references,
Python's memory management can reclaim it.

For LeetCode linked list problems, updating the connections
is usually sufficient.

### What is the difference between node equality and identity?

Node values can be equal even when the nodes are different
objects.

Use identity comparison when determining whether two
pointers reference the same node.

```python
first is second
```

---

## LC 92 — Reverse Linked List II

### Why do we need the node before the reversal portion?

After reversing the segment, its first node changes.

The predecessor must connect to the new beginning of the
reversed segment.

Without preserving this reference, reconnecting the original
prefix becomes more difficult.

### Why do we move `left - 1` steps from the dummy node?

The dummy node represents position zero.

The predecessor of position left is located at position
`left - 1`.

Therefore, moving `left - 1` times reaches the correct node.

### Why use `right - left` iterations in head insertion?

The first node is already part of the reversal segment.

Only the remaining nodes need to be inserted at the front.

```text
Segment Length = right - left + 1

Insertion Operations = Segment Length - 1

                     = right - left
```

### Why use `right - left + 1` in three-pointer reversal?

The standard reversal technique processes each node
individually, including both the left and right endpoints.

Therefore, all nodes in the reversal segment must be processed.

### Why do prev and curr remain fixed in head insertion?

The previous pointer identifies the insertion boundary.

The current pointer identifies the eventual tail of the
reversed segment.

After detaching each successive node, the next unprocessed
node automatically becomes `curr.next`.

### Why insert the temporary node after prev?

The node after prev is always the beginning of the current
reversed segment.

Inserting each new node at that position reverses their order.

### Why is a temporary pointer necessary?

We must preserve the node being relocated before removing
its original incoming connection.

Otherwise, the node may become inaccessible.

### Why connect temp.next before updating prev.next?

The original `prev.next` references the current front of
the reversed segment.

We need that reference to connect the moved node correctly.

Updating `prev.next` first can cause temp to point to itself.

### Why does head insertion not require a separate reconnection step?

Every insertion preserves the connection between the
processed segment and the remaining linked list.

The predecessor always references the current reversed head.

The current node always references the next unprocessed node.

Therefore, both boundaries remain connected automatically.

### What happens when left equals right?

The reversal segment contains exactly one node.

In head insertion:

```python
right - left

# 0
```

No insertion operations are performed.

The original list remains unchanged.

### What happens when left equals one?

The reversal begins at the original head.

The previous pointer remains at the dummy node.

Each head insertion updates `dummy.next`, allowing the
original head to change safely.

### What happens when right equals the linked list length?

The reversal includes the original tail.

In head insertion, the final detachment naturally updates
the new tail's next reference to None.

In standard reversal, curr becomes None and is assigned
to the reversed tail's next reference.

### Can we solve the problem without a dummy node?

Yes.

We can explicitly handle whether the left position equals one.

If the reversal starts at the head, the new reversed segment
head becomes the updated head.

Otherwise, the predecessor must connect to the new reversed head.

### Can we reverse only the node values?

Some online judges may accept a value-based implementation
when checking only the resulting values.

However, the intended linked list operation is to reverse
the actual node connections.

Reversing connections also preserves the relationship
between node identity and stored data.

### Can this problem be solved recursively?

Yes.

We can recursively reach the left position and then reverse
the required number of nodes.

However, recursive calls require additional stack space,
while both iterative approaches use O(1) auxiliary space.

### Which approach is easier to reuse for Reverse Nodes in k-Group?

The standard three-pointer approach is particularly reusable.

We can locate each complete group, preserve its boundaries,
reverse its nodes and reconnect the group.

### Can the time complexity be improved below O(n)?

In the worst case, the entire linked list may need to be
visited or reversed.

Therefore, O(n) is asymptotically optimal.

### How would you prove head insertion is correct?

Initially, the reversal segment contains its first node,
which is already a correctly reversed segment of length one.

After each insertion, the next unprocessed node is moved
to the beginning of the reversed segment.

The existing reversed segment remains in reverse order,
and the new node becomes its first element.

After `right - left` insertions, every node in the requested
segment appears in reverse order.

The connections outside the segment remain correct throughout
the process.

### How would you prove three-pointer reversal is correct?

Before each iteration, prev references the reversed portion
of the nodes already processed.

Curr references the first unprocessed node.

Saving the next reference prevents losing the remaining list.

Reversing the current connection extends the reversed
portion by exactly one node.

After processing the required number of nodes, prev references
the reversed head and curr references the remaining list.

Reconnecting both boundaries produces the required result.

---

## LC 19 — Remove Nth Node From End of List

### Why calculate length in the brute-force approach?

The linked list does not support direct backward traversal.

Knowing its total length allows us to convert a position
from the end into a position from the beginning.

### What is the formula for the target node?

Using 0-based indexing:

```python
target_index = length - n
```

Using 1-based indexing:

```python
target_position = length - n + 1
```

### What is the formula for the predecessor?

```python
previous_index = length - n - 1
```

This is the number of forward movements required from
the head for a non-head deletion.

### Why use `while curr` when calculating length?

We need to process every node.

Using `while curr.next` stops at the final node without
counting it.

### Why does `length == n` indicate head removal?

The first node is exactly the Lth node from the end of
a linked list containing L nodes.

Therefore, when n equals length, the target is the head.

### How can we avoid calculating the linked list length?

Maintain a fixed gap of n steps between two pointers.

When the leading pointer reaches the last node, the
trailing pointer reaches the target's predecessor.

### Why move fast n times initially?

The target is located n positions from the end.

Creating a gap of n edges allows the slow pointer to
maintain the required offset as the fast pointer approaches
the last node.

### Why do both pointers move at the same speed?

Moving both pointers one step preserves their fixed distance.

If the fast pointer moved two steps during this phase,
the distance would increase and the slow pointer would
reach an incorrect position.

### Why check whether fast is None after creating the gap?

When both pointers start at the head, moving fast exactly
n steps can take it beyond the final node.

Under the valid input constraints, this happens when
n equals the linked list length.

Therefore, the target is the original head.

### Why return head.next when fast becomes None?

Removing the first node makes the second node the new head.

For a single-node linked list, `head.next` is None,
which correctly represents an empty list.

### Why use `while fast.next`?

We want fast to stop at the last node.

With a gap of n steps, this places slow immediately
before the target.

### Why don't we use `while fast`?

With both pointers starting at the head and an initial
gap of n steps, `while fast` moves slow directly onto
the target node.

To perform a normal deletion, we need its predecessor.

### Why do we need the predecessor to remove a node?

A singly linked list contains forward references.

To remove the target from the list, the predecessor's
next reference must skip it.

```python
slow.next = slow.next.next
```

### Can we remove a node when only that node is provided?

For certain non-tail nodes, we can copy the next node's
value and bypass the next node.

However, this changes the identity of the logically removed
node and does not work for the tail.

For LC 19, locating the actual predecessor is the appropriate
general solution.

### Why does the dummy-node approach avoid the head-removal check?

The dummy node gives the original head a predecessor.

If the target is the head, slow remains at dummy,
and the normal skip operation removes the first node.

### Why is the fast pointer guaranteed to exist after n steps
when starting from dummy?

The dummy node represents position zero.

Moving n steps reaches position n.

The problem guarantees that n is at most the linked
list length.

Therefore, fast references a valid node.

### Can we move fast n + 1 steps instead?

Yes, when both pointers start from dummy.

Then continue until fast becomes None.

```python
for _ in range(n + 1):
    fast = fast.next

while fast:
    slow = slow.next

    fast = fast.next
```

The slow pointer still reaches the predecessor.

The initial gap and loop condition must be chosen together.

### Why does the single-pass approach have two loops?

The first loop creates the gap.

The second loop completes the forward traversal.

The fast pointer continues from its existing position
without restarting from the head.

### Is the single-pass approach asymptotically faster?

Both approaches require O(L) time.

The single-pass solution avoids restarting the traversal
and satisfies the interview follow-up requirement.

### What happens when n equals one?

The target is the last node.

The slow pointer eventually stops at the second-last node.

```python
slow.next = None
```

The last node is removed.

### What if n exceeds the linked list length?

LC 19 guarantees a valid value of n.

For unrestricted input, we should validate n during
the initial gap creation.

```python
if n <= 0:
    raise ValueError("n must be positive")

fast = head

for _ in range(n):
    if fast is None:
        raise ValueError("n exceeds linked list length")

    fast = fast.next
```

### Can we solve this problem using a stack?

Yes.

Store the nodes during traversal and use the stack to
locate the target relative to the end.

However, this requires O(L) additional space.

The fixed-gap approach achieves O(1) auxiliary space.

### How would you find the Nth node without removing it?

Initialize both pointers at the head.

Move fast n steps ahead.

Move both pointers until fast becomes None.

Return slow.

```python
def findNthFromEnd(head, n):
    slow = fast = head

    for _ in range(n):
        fast = fast.next

    while fast:
        slow = slow.next
        fast = fast.next

    return slow
```

### How would you prove the fixed-gap approach is correct?

After initialization, fast is exactly n edges ahead of slow.

Moving both pointers simultaneously preserves that distance.

When fast reaches the last node at index `L - 1`,
slow reaches index `L - n - 1`.

The target is located at index `L - n`.

Therefore, slow points immediately before the target.

Skipping its next node removes exactly the requested node
while preserving the order of all remaining nodes.

The explicit head-removal condition or dummy node handles
the case where the target is the original head.

---

# 13. Practice Tracker

## Completed Problems

- [x] [LC 92 — Reverse Linked List II](https://leetcode.com/problems/reverse-linked-list-ii/) — Medium
- [x] [LC 19 — Remove Nth Node From End of List](https://leetcode.com/problems/remove-nth-node-from-end-of-list/) — Medium

## Approaches Covered

### LC 92 — Reverse Linked List II

- [x] Brute Force Stack Approach
- [x] Dummy Node Initialization
- [x] Predecessor Identification
- [x] Head Insertion Technique
- [x] Standard Three-Pointer Reversal
- [x] Reversal Length Calculation
- [x] Preserving Next References
- [x] Reconnecting Both Boundaries
- [x] Reversing from Head
- [x] Reversing Until Tail
- [x] Complete Linked List Reversal
- [x] Single-Node Handling
- [x] Constant Auxiliary Space Optimization

### LC 19 — Remove Nth Node From End of List

- [x] Two-Pass Traversal Without Dummy
- [x] Calculating Linked List Length
- [x] Position Conversion
- [x] Target Index Calculation
- [x] Predecessor Index Calculation
- [x] Single Pass Without Dummy
- [x] Single Pass With Dummy
- [x] Fixed Gap Two Pointers
- [x] N-Step Gap Convention
- [x] N + 1 Step Gap Convention
- [x] Explicit Head Removal
- [x] Removing the Last Node
- [x] Removing the Only Node
- [x] Loop Termination Conditions
- [x] Constant Auxiliary Space Optimization

---

## Additional Problems for Revision

### In-Place Reversal

| Problem | Difficulty | Concept |
|---------|------------|---------|
| [LC 24 — Swap Nodes in Pairs](https://leetcode.com/problems/swap-nodes-in-pairs/) | Medium | Pairwise Reversal |
| [LC 25 — Reverse Nodes in k-Group](https://leetcode.com/problems/reverse-nodes-in-k-group/) | Hard | Group Reversal |
| [LC 2074 — Reverse Nodes in Even Length Groups](https://leetcode.com/problems/reverse-nodes-in-even-length-groups/) | Medium | Conditional Group Reversal |
| [LC 143 — Reorder List](https://leetcode.com/problems/reorder-list/) | Medium | Middle + Reverse + Merge |
| [LC 2130 — Maximum Twin Sum of a Linked List](https://leetcode.com/problems/maximum-twin-sum-of-a-linked-list/) | Medium | Half Reversal + Two Pointers |

### Two Pointers and Node Removal

| Problem | Difficulty | Concept |
|---------|------------|---------|
| [LC 1721 — Swapping Nodes in a Linked List](https://leetcode.com/problems/swapping-nodes-in-a-linked-list/) | Medium | Fixed Gap |
| [LC 2095 — Delete the Middle Node of a Linked List](https://leetcode.com/problems/delete-the-middle-node-of-a-linked-list/) | Medium | Fast and Slow Pointers |
| [LC 82 — Remove Duplicates from Sorted List II](https://leetcode.com/problems/remove-duplicates-from-sorted-list-ii/) | Medium | Dummy Node + Duplicate Removal |
| [LC 2487 — Remove Nodes From Linked List](https://leetcode.com/problems/remove-nodes-from-linked-list/) | Medium | Reversal / Monotonic Stack |
| [LC 1171 — Remove Zero Sum Consecutive Nodes from Linked List](https://leetcode.com/problems/remove-zero-sum-consecutive-nodes-from-linked-list/) | Medium | Prefix Sum + HashMap |

### Linked List Reorganization

| Problem | Difficulty | Concept |
|---------|------------|---------|
| [LC 61 — Rotate List](https://leetcode.com/problems/rotate-list/) | Medium | Length + Circular Connection |
| [LC 86 — Partition List](https://leetcode.com/problems/partition-list/) | Medium | Two Dummy Nodes |
| [LC 328 — Odd Even Linked List](https://leetcode.com/problems/odd-even-linked-list/) | Medium | Pointer Rearrangement |
| [LC 725 — Split Linked List in Parts](https://leetcode.com/problems/split-linked-list-in-parts/) | Medium | Length + Partitioning |
| [LC 1669 — Merge In Between Linked Lists](https://leetcode.com/problems/merge-in-between-linked-lists/) | Medium | Segment Reconnection |

### Arithmetic and Merging

| Problem | Difficulty | Concept |
|---------|------------|---------|
| [LC 2 — Add Two Numbers](https://leetcode.com/problems/add-two-numbers/) | Medium | Dummy Node + Carry |
| [LC 445 — Add Two Numbers II](https://leetcode.com/problems/add-two-numbers-ii/) | Medium | Stack + Carry |
| [LC 148 — Sort List](https://leetcode.com/problems/sort-list/) | Medium | Merge Sort |
| [LC 147 — Insertion Sort List](https://leetcode.com/problems/insertion-sort-list/) | Medium | Sorted Insertion |
| [LC 23 — Merge k Sorted Lists](https://leetcode.com/problems/merge-k-sorted-lists/) | Hard | Heap + Linked List |

### Advanced Linked List Problems

| Problem | Difficulty | Concept |
|---------|------------|---------|
| [LC 138 — Copy List with Random Pointer](https://leetcode.com/problems/copy-list-with-random-pointer/) | Medium | HashMap / Interleaving |
| [LC 142 — Linked List Cycle II](https://leetcode.com/problems/linked-list-cycle-ii/) | Medium | Floyd's Algorithm |
| [LC 146 — LRU Cache](https://leetcode.com/problems/lru-cache/) | Medium | Doubly Linked List + HashMap |
| [LC 430 — Flatten a Multilevel Doubly Linked List](https://leetcode.com/problems/flatten-a-multilevel-doubly-linked-list/) | Medium | Stack / DFS |
| [LC 707 — Design Linked List](https://leetcode.com/problems/design-linked-list/) | Medium | Linked List Design |
| [LC 460 — LFU Cache](https://leetcode.com/problems/lfu-cache/) | Hard | HashMap + Doubly Linked Lists |

---

# 14. Final Revision Before Interview

## Pattern Recognition Checklist

Before writing code, ask yourself:

- [ ] Is the linked list singly or doubly linked?
- [ ] Can the linked list be empty?
- [ ] Can the original head change?
- [ ] Should I initialize a dummy node?
- [ ] Do I need to preserve the predecessor?
- [ ] Do I need to preserve the next node?
- [ ] Am I moving a pointer or modifying a connection?
- [ ] Does the problem require actual node rearrangement?
- [ ] Can I solve the problem in-place?
- [ ] Can I avoid an additional stack or array?
- [ ] Do I need to calculate the linked list length?
- [ ] Can I avoid calculating the length using two pointers?
- [ ] Should the pointers maintain a fixed gap?
- [ ] Should the pointers move at different speeds?
- [ ] Should I stop at the target or its predecessor?
- [ ] Am I using 0-based or 1-based positions?
- [ ] Have I calculated the correct number of iterations?
- [ ] Am I reversing the entire list or a specific portion?
- [ ] Do I need to reconnect both ends of a reversed segment?
- [ ] Could my pointer assignments create a cycle?
- [ ] Could I accidentally disconnect the remaining nodes?
- [ ] Have I considered a single-node linked list?
- [ ] Have I considered removing the head?
- [ ] Have I considered removing the tail?
- [ ] Should I return head, dummy.next, prev or slow?
- [ ] Have I correctly analyzed auxiliary space?

---

## Quick Problem Comparison

| Feature | LC 92 — Head Insertion | LC 92 — Three Pointers | LC 19 — Two Pass | LC 19 — Single Pass Without Dummy | LC 19 — Single Pass With Dummy |
|---------|------------------------|------------------------|------------------|----------------------------------|-------------------------------|
| Objective | Reverse segment | Reverse segment | Remove node | Remove node | Remove node |
| Main Technique | Head Insertion | Pointer Reversal | Length Calculation | Fixed Gap | Fixed Gap |
| Dummy Node | Yes | Yes | No | No | Yes |
| Head Handling | Automatic | Automatic | Explicit | Explicit | Automatic |
| Additional Stack | No | No | No | No | No |
| Length Calculation | No | No | Yes | No | No |
| Single Pass | Yes | Yes | No | Yes | Yes |
| Explicit Reconnection | No | Yes | Skip target | Skip target | Skip target |
| Time Complexity | O(n) | O(n) | O(n) | O(n) | O(n) |
| Space Complexity | O(1) | O(1) | O(1) | O(1) | O(1) |
| Return Value | `dummy.next` | `dummy.next` | `head` or `head.next` | `head` or `head.next` | `dummy.next` |

---

## Connection with Previous Patterns

| Problem | Pattern | Core Information Maintained |
|---------|---------|-----------------------------|
| LC 560 | Prefix Sum + HashMap | Frequency of previous sums |
| LC 974 | Prefix Sum + Modulo | Frequency of remainders |
| LC 525 | Prefix Balance | Earliest index |
| LC 1094 | Difference Array | Changes at interval boundaries |
| LC 53 | Kadane's Algorithm | Best ending sum |
| LC 152 | Modified Kadane's | Maximum and minimum products |
| LC 54 | Matrix Traversal | Four unvisited boundaries |
| LC 48 | Matrix Rotation | Symmetric positions |
| LC 394 | Stack | Previous string and count |
| LC 92 | Head Insertion | Fixed predecessor and reversed tail |
| LC 92 | Three-Pointer Reversal | Reversed and unprocessed portions |
| LC 19 | Fixed Gap | Distance between two pointers |

### Important Observation

Different DSA patterns focus on preserving different
types of information.

In Prefix Sum problems, we preserve historical cumulative values.

In Kadane's Algorithm, we preserve the previous optimal state.

In Matrix Manipulation, we preserve the remaining boundaries.

In Stack problems, we preserve unfinished expressions.

In Linked List problems, we preserve references to nodes
that will be needed after modifying connections.

### Choosing the Correct Pointer Technique

| Requirement | Technique |
|-------------|-----------|
| Traverse all nodes | Current Pointer |
| Find predecessor | Previous Pointer |
| Reverse connections | Three Pointers |
| Reverse a segment incrementally | Head Insertion |
| Handle changing head | Dummy Node |
| Find middle | Different-Speed Pointers |
| Detect cycle | Different-Speed Pointers |
| Find position from end | Fixed Gap |
| Delete position from end | Fixed Gap + Predecessor |
| Merge sorted lists | Dummy Node + Tail Pointer |
| Partition list | Multiple Dummy Nodes |
| Reconnect list portions | Preserve Segment Boundaries |

---

## How to Explain the Approach in an Interview

### LC 92 — Brute Force

My initial approach would be to traverse the linked list
until I reach the beginning of the required reversal portion.

I would preserve the node immediately before the reversal
and store all nodes between the left and right positions
inside a stack.

Since a stack follows the Last In First Out principle,
popping these nodes would give me the required reverse order.

I would reconnect the popped nodes and then connect the
final reversed node to the remaining linked list.

This would take linear time and additional space proportional
to the number of nodes being reversed.

However, since the linked list already contains references
between nodes, I can optimize the space by modifying those
references directly.

---

### LC 92 — Head Insertion Technique

The first thing I notice is that I only need to reverse
a specific portion of the linked list.

Since the reversal may start at the original head, I create
a dummy node to simplify that boundary case.

I move a previous pointer `left - 1` steps from the dummy
node so that it reaches the node immediately before the
reversal portion.

Then I initialize a current pointer at the first node
that needs to be reversed.

My approach is to keep both of these pointers fixed.

During every iteration, I take the node immediately after
the current pointer, detach it from its original position
and insert it immediately after the previous pointer.

This gradually builds the reversed portion from the front.

I repeat this operation `right - left` times because the
first node is already part of the reversal portion.

The main advantage of this approach is that the connections
to the remaining linked list are preserved during every
iteration.

Finally, I return `dummy.next` because the original head
may have changed.

This solution takes O(n) time and O(1) auxiliary space.

---

### LC 92 — Standard Three-Pointer Reversal

Another way to solve this problem is to reuse the standard
linked list reversal technique.

I first create a dummy node and locate the node immediately
before the reversal portion.

I also preserve the original starting node because it will
become the tail after reversal.

Then I use three pointers to reverse exactly
`right - left + 1` nodes.

During each iteration, I save the next node before reversing
the current connection so that I do not lose access to
the remaining linked list.

After completing the reversal, the previous pointer represents
the new beginning of the reversed portion.

The current pointer represents the first node after the
reversed portion.

I reconnect the original predecessor to the new reversed
head and connect the reversed tail to the remaining list.

Finally, I return `dummy.next`.

This also gives me O(n) time complexity and O(1) auxiliary
space.

---

### LC 19 — Two-Pass Traversal

My initial approach would be to calculate the length of
the linked list using a complete traversal.

Once I know the length, I can determine the target node's
index from the beginning by subtracting n from the length.

Since I need to remove the node, I want to stop at its
predecessor.

Therefore, I move `length - n - 1` steps from the head.

If the length equals n, the target is the original head,
so I return the second node directly.

Otherwise, I skip the target by updating the predecessor's
next reference.

This solution takes O(L) time and O(1) auxiliary space.

However, it requires calculating the length first, so I
would like to improve it using a fixed gap between
two pointers.

---

### LC 19 — Single Pass Without Dummy Node

Instead of calculating the linked list length beforehand,
I can maintain a fixed distance between two pointers.

I initialize both slow and fast at the head and move
the fast pointer forward exactly n times.

If the fast pointer becomes None after these movements,
it means the target is the original head.

In that case, I return `head.next`.

Otherwise, I move both pointers forward one step at a time
until the fast pointer reaches the last node.

Since the distance between them remains constant, the slow
pointer will now be positioned immediately before the
target node.

I remove the target by making the slow pointer skip its
next node.

Finally, I return the original head.

This satisfies the single-pass follow-up and requires
O(L) time and O(1) auxiliary space.

---

### LC 19 — Single Pass With Dummy Node

I can simplify the head-removal case by introducing
a dummy node before the original head.

I initialize both pointers at the dummy node and advance
the fast pointer by n steps.

Then I move both pointers together until the fast pointer
reaches the last node.

Because the distance remains fixed, the slow pointer
will always be positioned immediately before the target.

This also works when the target is the original head
because the slow pointer will remain at the dummy node.

I remove the target using a single next-pointer update
and return `dummy.next`.

The dummy node eliminates the need for a separate
head-removal condition.

The overall complexity remains O(L) time and O(1)
auxiliary space.

---

# 15. Final Memory Tricks

## Trick 1 — Moving vs Modifying

```python
curr = curr.next
```

Moves the pointer.

```python
curr.next = curr.next.next
```

Modifies the linked list connection.

Remember:

```text
Variable Assignment → Move Reference

.next Assignment → Change Connection
```

---

## Trick 2 — Dummy Node

```python
dummy = ListNode(0, head)

return dummy.next
```

Remember:

```text
Head Might Change → Consider Dummy Node
```

Useful for:

- Removing nodes.
- Reversing partial lists.
- Merging lists.
- Inserting before the first node.
- Partitioning lists.

---

## Trick 3 — Count Every Node

Correct:

```python
while curr:
    length += 1

    curr = curr.next
```

Remember:

```text
while curr → Process Every Node

while curr.next → Stop at Last Node
```

---

## Trick 4 — Standard Linked List Reversal

```python
next_node = curr.next

curr.next = prev

prev = curr

curr = next_node
```

Remember:

```text
SAVE → REVERSE → MOVE PREV → MOVE CURR
```

---

## Trick 5 — Head Insertion Technique

```python
temp = curr.next

curr.next = temp.next

temp.next = prev.next

prev.next = temp
```

Remember:

```text
SAVE → DETACH → CONNECT → INSERT
```

The previous and current pointers remain fixed.

---

## Trick 6 — Reversal Iteration Counts

| Requirement | Formula |
|-------------|---------|
| Reach predecessor from dummy | `left - 1` |
| Total nodes in reversal segment | `right - left + 1` |
| Head insertion operations | `right - left` |
| Standard reversal operations | `right - left + 1` |

Example:

```python
left = 2

right = 4
```

```text
Reach Predecessor = 1 step

Total Nodes = 3

Head Insertions = 2

Standard Reversals = 3
```

---

## Trick 7 — Reconnect Reversed Segments

```python
before.next = prev

tail.next = curr
```

Remember:

```text
Previous Boundary → New Segment Head

Original Segment Start → Remaining List
```

The original starting node becomes the reversed tail.

---

## Trick 8 — Remove a Node

```python
prev.next = prev.next.next
```

Expanded:

```python
target = prev.next

prev.next = target.next
```

Remember:

```text
Deletion → Find Predecessor → Skip Target
```

---

## Trick 9 — Position From End

```python
target_index = length - n

previous_index = length - n - 1
```

Remember:

```text
Find Target → Length - N

Find Predecessor → Length - N - 1
```

These formulas use zero-based indexing.

---

## Trick 10 — Fixed Gap Technique

```python
slow = fast = head

for _ in range(n):
    fast = fast.next
```

Then move both pointers together.

```python
while fast.next:
    slow = slow.next

    fast = fast.next
```

Remember to handle the head-removal case before
accessing `fast.next` when starting from head.

```text
CREATE GAP → MAINTAIN GAP → REACH PREDECESSOR
```

---

## Trick 11 — Find vs Delete

### Find Nth Node From End

```python
while fast:
    slow = slow.next

    fast = fast.next
```

### Remove Nth Node From End

```python
while fast.next:
    slow = slow.next

    fast = fast.next
```

Remember:

```text
FIND → Stop AT Node

DELETE → Stop BEFORE Node
```

These conditions assume the appropriate initial gap
has already been established.

---

## Trick 12 — Fixed Gap vs Different Speeds

### Fixed Gap

```python
slow = slow.next

fast = fast.next
```

### Different Speeds

```python
slow = slow.next

fast = fast.next.next
```

Remember:

```text
Nth From End → Same Speed, Different Starting Positions

Middle or Cycle → Different Speeds
```

---

## Trick 13 — Handle Head Removal

### Two-Pass Approach

```python
if length == n:
    return head.next
```

### Single Pass Without Dummy

```python
if fast is None:
    return head.next
```

### Single Pass With Dummy

```python
dummy = ListNode(0, head)

# Perform normal deletion

return dummy.next
```

Remember:

```text
No Dummy → Handle Head Explicitly

Dummy → Use Uniform Deletion Logic
```

---

## Trick 14 — Null Pointer Safety

```python
if curr and curr.next:
    print(curr.next.val)
```

```python
while fast and fast.next:
    slow = slow.next

    fast = fast.next.next
```

Remember:

```text
Check Parent Reference Before Accessing Its Next Reference
```

---

## Trick 15 — Know What to Return

| Problem | Return Value |
|---------|--------------|
| Reverse Entire Linked List | `prev` |
| Reverse Partial Linked List With Dummy | `dummy.next` |
| Remove Nth Without Dummy | `head` or `head.next` |
| Remove Nth With Dummy | `dummy.next` |
| Find Middle Node | `slow` |
| Find Nth Node From End | `slow` |
| Merge Sorted Lists With Dummy | `dummy.next` |
| Detect Cycle | Boolean |
| Find Cycle Start | Meeting node after second phase |
| Find Intersection | Common node or None |

---

## Trick 16 — Recognize the Pattern Immediately

| Problem Clue | Think About |
|--------------|-------------|
| Reverse entire list | Three Pointers |
| Reverse part of a list | Head Insertion |
| Reverse every K nodes | Group Reversal |
| Remove Nth node from end | Fixed Gap |
| Find middle | Fast and Slow |
| Detect cycle | Floyd's Algorithm |
| Find cycle beginning | Floyd's Second Phase |
| Original head may change | Dummy Node |
| Delete a particular node | Predecessor |
| Insert before or after node | Preserve Next Reference |
| Merge two sorted lists | Dummy + Tail |
| Find intersection | Pointer Switching |
| Reorder list | Middle + Reverse + Merge |
| Check palindrome | Middle + Reverse + Compare |
| Rotate list | Length + Circular Connection |
| Add two numbers | Carry + Dummy |
| Copy random pointers | HashMap / Interleaving |
| Sort linked list | Merge Sort |
| Partition linked list | Multiple Dummy Nodes |
| Constant-time cache operations | HashMap + Doubly Linked List |

---

# 🏆 Pattern 06 — Linked Lists Revision Summary

## Completed Sections

| Part | Topic | Status |
|------|-------|--------|
| Part 1 | Linked List Fundamentals | ✅ Completed |
| Part 2 | In-Place Linked List Reversal | ✅ Completed |
| Part 3 | Fixed Gap Two Pointers | ✅ Completed |

## Complete Problem Revision Tracker

| # | Problem | Difficulty | Primary Pattern | Status |
|---|---------|------------|-----------------|--------|
| 1 | [LC 92 — Reverse Linked List II](https://leetcode.com/problems/reverse-linked-list-ii/) | Medium | Head Insertion + Partial Reversal | ✅ |
| 2 | [LC 19 — Remove Nth Node From End of List](https://leetcode.com/problems/remove-nth-node-from-end-of-list/) | Medium | Fixed Gap Two Pointers | ✅ |

## Five Main Implementations Covered

| Problem | Approach | Time | Space |
|---------|----------|------|-------|
| LC 92 | Head Insertion | O(n) | O(1) |
| LC 92 | Standard Three-Pointer Reversal | O(n) | O(1) |
| LC 19 | Two-Pass Without Dummy | O(n) | O(1) |
| LC 19 | Single Pass Without Dummy | O(n) | O(1) |
| LC 19 | Single Pass With Dummy | O(n) | O(1) |

---

## Master Linked List Template Cheat Sheet

### Template 1 — Standard Traversal

```python
curr = head

while curr:
    curr = curr.next
```

### Template 2 — Dummy Node

```python
dummy = ListNode(0, head)

prev = dummy

return dummy.next
```

### Template 3 — Complete Reversal

```python
prev = None
curr = head

while curr:
    next_node = curr.next
    curr.next = prev
    prev = curr
    curr = next_node

return prev
```

### Template 4 — Partial Reversal Using Head Insertion

```python
dummy = ListNode(0, head)
prev = dummy

for _ in range(left - 1):
    prev = prev.next

curr = prev.next

for _ in range(right - left):
    temp = curr.next
    curr.next = temp.next
    temp.next = prev.next
    prev.next = temp

return dummy.next
```

### Template 5 — Partial Reversal Using Three Pointers

```python
dummy = ListNode(0, head)
before = dummy

for _ in range(left - 1):
    before = before.next

curr = before.next
tail = curr
prev = None

for _ in range(right - left + 1):
    next_node = curr.next
    curr.next = prev
    prev = curr
    curr = next_node

before.next = prev
tail.next = curr

return dummy.next
```

### Template 6 — Fixed Gap Without Dummy

```python
slow = fast = head

for _ in range(n):
    fast = fast.next

if fast is None:
    return head.next

while fast.next:
    slow = slow.next
    fast = fast.next

slow.next = slow.next.next

return head
```

### Template 7 — Fixed Gap With Dummy

```python
dummy = ListNode(0, head)

slow = fast = dummy

for _ in range(n):
    fast = fast.next

while fast.next:
    slow = slow.next
    fast = fast.next

slow.next = slow.next.next

return dummy.next
```

### Template 8 — Find Middle Node

```python
slow = fast = head

while fast and fast.next:
    slow = slow.next
    fast = fast.next.next

return slow
```

### Template 9 — Detect Cycle

```python
slow = fast = head

while fast and fast.next:
    slow = slow.next
    fast = fast.next.next

    if slow is fast:
        return True

return False
```

### Template 10 — Merge Two Sorted Lists

```python
dummy = ListNode(0)

tail = dummy

while list1 and list2:
    if list1.val <= list2.val:
        tail.next = list1
        list1 = list1.next
    else:
        tail.next = list2
        list2 = list2.next

    tail = tail.next

tail.next = list1 or list2

return dummy.next
```

---

## Final Interview Revision Strategy

Before attempting any new linked list problem:

1. Draw a small linked list with four or five nodes.
2. Identify whether the head can change.
3. Decide whether a dummy node simplifies the solution.
4. Determine which pointers must move and which must remain fixed.
5. Identify references that must be preserved before modification.
6. Determine whether you need the target node or its predecessor.
7. Calculate the exact number of forward movements.
8. Dry-run every pointer reassignment.
9. Verify that no nodes are accidentally lost.
10. Verify that no unintended cycles are created.
11. Check single-node, head and tail edge cases.
12. Confirm which pointer represents the updated head.
13. Analyze time complexity and auxiliary space.

---

## Final Memory Map

```text
Current Pointer       → Traverse Nodes

Previous Pointer      → Preserve Predecessor

Next Pointer          → Preserve Remaining List

Dummy Node            → Handle Head Modification

Three Pointers        → Reverse Connections

Head Insertion        → Move Nodes to Segment Front

Fixed Gap             → Find Position From End

Different Speeds      → Find Middle or Detect Cycle

Predecessor           → Remove a Node

Tail Pointer          → Build or Reconnect Lists

Node Identity         → Detect Shared Nodes

Boundary References   → Preserve Linked List Segments
```

### Five Essential Formulas to Remember

```python
# 1. Create Dummy Node
dummy = ListNode(0, head)

# 2. Delete a Node
prev.next = prev.next.next

# 3. Standard Reversal
next_node = curr.next
curr.next = prev
prev = curr
curr = next_node

# 4. Head Insertion
temp = curr.next
curr.next = temp.next
temp.next = prev.next
prev.next = temp

# 5. Fixed Gap
for _ in range(n):
    fast = fast.next
```

### One-Line Revision

> Linked list problems involve managing node references and preserving connections.
>
> Always save the next node before reversing a connection.
>
> A dummy node simplifies operations where the original head might change.
>
> Moving a pointer changes the local reference, while modifying `.next` changes the linked list.
>
> Standard reversal uses previous, current and next pointers.
>
> Head insertion reverses a segment by repeatedly moving the next node to the front.
>
> The original starting node becomes the tail of the reversed segment.
>
> Fixed gap pointers eliminate the need to calculate linked list length beforehand.
>
> Finding a node requires stopping at the target, while deleting a node generally requires stopping at its predecessor.
>
> Different-speed pointers are useful for finding middle nodes and detecting cycles.
>
> Correct pointer assignment order prevents lost nodes and unintended cycles.
>
> Always verify which pointer represents the updated head before returning the result.

---

**Pattern 06 — Linked Lists: Fundamentals, Partial Reversal and Fixed Gap Two Pointers Completed ✅**

---
