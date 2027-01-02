import heapq

# LeetCode 23 - Merge K Sorted Lists
# Difficulty: Hard
# Pattern: Min Heap + Linked List + K-way Merge

# ============================================================
# 1. BRUTE FORCE APPROACH - SORTING
# ============================================================
# 1. Initialize an empty array.
# 2. Traverse every linked list and collect all node values.
# 3. Sort the collected values in ascending order.
# 4. Create a new linked list using the sorted values.
# 5. Return the head of the resulting linked list.
#
# N = Total number of nodes across all linked lists
# k = Number of linked lists
#
# Time Complexity: O(k + N log N)
# Space Complexity: O(N)
#
# Drawback:
# We ignore the fact that each individual linked list
# is already sorted and unnecessarily sort all elements.

# ============================================================
# 2. OPTIMAL APPROACH - MIN HEAP + K-WAY MERGE
# ============================================================
# 1. Initialize an empty Min Heap.
# 2. Traverse all linked lists and push the head of each
#    non-empty list into the heap.
# 3. Store each entry as (node.val, index, node).
# 4. Initialize a dummy node and a tail pointer.
# 5. Pop the smallest node from the heap.
# 6. Attach the popped node to the tail.
# 7. Move the tail pointer to the attached node.
# 8. If the popped node has a next node, push it into
#    the heap using the same linked list index.
# 9. Repeat until the heap becomes empty.
# 10. Return dummy.next.
#
# Why Min Heap?
# Since every linked list is already sorted, the smallest
# remaining element must be among the current heads.
#
# Why (node.val, index, node)?
# node.val -> Determines the priority.
# index    -> Breaks ties when node values are equal.
# node     -> Provides access to the node and next pointer.
#
# Why don't we explicitly maintain heap size k?
# Initially, we insert at most one node from each list.
# Every pop is followed by at most one insertion.
# Therefore, the heap size never exceeds k.
#
# Important Operations:
# Insert       = heapq.heappush(heap, (node.val, i, node))
# Remove       = heapq.heappop(heap)
# Attach Node  = tail.next = node
# Move Tail    = tail = node
# Return Head  = dummy.next
#
# Time Complexity: O(k + N log(k + 1))
# Common interview shorthand: O(N log k)
# Auxiliary Space Complexity: O(k)
#
# Every node is inserted and removed exactly once.
# Each heap operation takes at most O(log(k + 1)) time.
# Existing linked list nodes are reused.

# ============================================================
# 3. DRY RUN
# ============================================================
# Input: lists = [[1,4,5],[1,3,4],[2,6]]
#
# List 0: 1 -> 4 -> 5
# List 1: 1 -> 3 -> 4
# List 2: 2 -> 6
#
# Initial Heap:
# [(1,0),(1,1),(2,2)]
#
# Heap entries represented as (value,index) for simplicity.
# Entries displayed in priority order.
#
# Pop   | Push  | Heap                | Result
# ------|-------|---------------------|------------------
# (1,0) | (4,0) | [(1,1),(2,2),(4,0)] | [1]
# (1,1) | (3,1) | [(2,2),(3,1),(4,0)] | [1,1]
# (2,2) | (6,2) | [(3,1),(4,0),(6,2)] | [1,1,2]
# (3,1) | (4,1) | [(4,0),(4,1),(6,2)] | [1,1,2,3]
# (4,0) | (5,0) | [(4,1),(5,0),(6,2)] | [1,1,2,3,4]
# (4,1) |   -   | [(5,0),(6,2)]       | [1,1,2,3,4,4]
# (5,0) |   -   | [(6,2)]             | [1,1,2,3,4,4,5]
# (6,2) |   -   | []                  | [1,1,2,3,4,4,5,6]
#
# Final Linked List:
# dummy -> 1 -> 1 -> 2 -> 3 -> 4 -> 4 -> 5 -> 6
#
# Output: [1,1,2,3,4,4,5,6]

# ============================================================
# 4. EDGE CASES
# ============================================================
# Empty input:
# lists = [] -> []
#
# Single empty linked list:
# lists = [[]] -> []
#
# Multiple empty linked lists:
# lists = [[],[],[]] -> []
#
# Single linked list:
# lists = [[1,2,3]] -> [1,2,3]
#
# Duplicate values:
# lists = [[1,1],[1,1]] -> [1,1,1,1]
#
# Negative values:
# lists = [[-5,-2],[-4,-1]] -> [-5,-4,-2,-1]
#
# Unequal linked list lengths:
# lists = [[1],[2,3,4],[5,6]] -> [1,2,3,4,5,6]
#
# Combination of empty and non-empty lists:
# lists = [[],[1,3],[2],[]] -> [1,2,3]

# ============================================================
# 5. KEY TAKEAWAYS
# ============================================================
# - Multiple sorted sequences -> K-way Merge.
# - Repeatedly selecting the smallest element -> Min Heap.
# - Store only the current head of each linked list.
# - Use (value, index, node) to handle duplicate values.
# - Preserve the same index when pushing the next node.
# - Use a dummy node to simplify linked list construction.
# - Reuse existing nodes to avoid unnecessary allocations.
# - Heap size automatically remains at most k.
# - Always return dummy.next instead of dummy.
#
# Memory Trick:
# Push all heads -> Pop smallest -> Attach to tail
# -> Push its next node -> Repeat until heap is empty.

# ============================================================
# 6. IMPLEMENTATION
# ============================================================

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeKLists(self, lists: list[ListNode | None]) -> ListNode | None:
        heap = []

        # Store one head per list with its index as a tie-breaker
        for i, node in enumerate(lists):
            if node:
                heapq.heappush(heap, (node.val, i, node))

        dummy = ListNode()
        tail = dummy

        while heap:
            _, i, node = heapq.heappop(heap)

            tail.next = node
            tail = node

            # Insert the next candidate from the same list
            if node.next:
                heapq.heappush(heap, (node.next.val, i, node.next))

        return dummy.next