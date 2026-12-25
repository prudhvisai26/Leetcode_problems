# 92. Reverse Linked List II
# Difficulty: Medium
# Pattern: Linked List - In-Place Reversal + Head Insertion

# ---------------------------------------------------------
# 1. BRUTE FORCE APPROACH - STACK
# ---------------------------------------------------------
# 1. Traverse the linked list until reaching position left.
# 2. Store all nodes from position left to right in a stack.
# 3. Preserve the nodes before and after the reversal portion.
# 4. Pop nodes from the stack and reconnect them in reverse order.
# 5. Connect the final reversed node to the remaining linked list.
#
# Time Complexity: O(n)
# Space Complexity: O(k)
#
# k = right - left + 1
#
# Bottleneck:
# We require additional space to store the nodes that need
# to be reversed. We can eliminate this space by directly
# modifying the next pointers.

# ---------------------------------------------------------
# 2. OPTIMAL APPROACH - HEAD INSERTION TECHNIQUE
# ---------------------------------------------------------
# 1. Create a dummy node pointing to the original head.
# 2. Move prev forward (left - 1) times to reach the node
#    immediately before the reversal portion.
# 3. Initialize curr as the first node to be reversed.
# 4. Repeatedly remove the node immediately after curr
#    and insert it immediately after prev.
# 5. Repeat (right - left) times and return dummy.next.
#
# Core Intuition:
#
# Instead of reversing every pointer and reconnecting the
# boundaries afterward, move each successive node to the
# beginning of the reversal portion.
#
# Important Pointer Responsibilities:
#
# dummy -> Handles modification of the original head.
# prev  -> Fixed node immediately before reversal.
# curr  -> Original starting node, becomes the reversed tail.
# temp  -> Node being removed and inserted at the front.
#
# Important Pointer Operations:
#
# temp = curr.next
#     Save the node that needs to move forward.
#
# curr.next = temp.next
#     Remove temp from its current position.
#
# temp.next = prev.next
#     Connect temp to the current beginning of reversed portion.
#
# prev.next = temp
#     Make temp the new beginning of reversed portion.
#
# Why (left - 1)?
#
# Starting from the dummy node at position 0, we need to
# reach the node immediately before position left.
#
# Why (right - left)?
#
# Number of nodes in reversal portion = right - left + 1
#
# The first node is already present in the reversal portion.
# Only the remaining nodes need to be moved to the front.
#
# Number of operations = (right - left + 1) - 1
#                      = right - left
#
# Time Complexity: O(n) - Single traversal.
# Space Complexity: O(1) - Constant additional pointers.

# ---------------------------------------------------------
# 3. DRY RUN
# ---------------------------------------------------------
# head = [1, 2, 3, 4, 5]
# left = 2
# right = 4
#
# Initially:
#
# dummy -> 1 -> 2 -> 3 -> 4 -> 5 -> None
#
# prev = dummy
#
# ---------------- STEP 1: REACH LEFT ----------------
#
# Move prev (left - 1) times.
#
# left - 1 = 2 - 1 = 1
#
# prev = 1
# curr = prev.next = 2
#
# dummy -> 1 -> 2 -> 3 -> 4 -> 5
#
# prev = 1
# curr = 2
#
# Number of reversal operations:
#
# right - left = 4 - 2 = 2
#
# ---------------- ITERATION 1 ----------------
#
# Current List:
# dummy -> 1 -> 2 -> 3 -> 4 -> 5
#
# Step 1: temp = curr.next
#
# temp = 3
#
# Step 2: curr.next = temp.next
#
# Node 2 now points to node 4.
#
# dummy -> 1 -> 2 -> 4 -> 5
#
# Step 3: temp.next = prev.next
#
# Node 3 now points to node 2.
#
# 3 -> 2 -> 4 -> 5
#
# Step 4: prev.next = temp
#
# Node 1 now points to node 3.
#
# Updated List:
#
# dummy -> 1 -> 3 -> 2 -> 4 -> 5
#
# prev = 1 (Unchanged)
# curr = 2 (Unchanged)
#
# ---------------- ITERATION 2 ----------------
#
# Current List:
# dummy -> 1 -> 3 -> 2 -> 4 -> 5
#
# Step 1: temp = curr.next
#
# temp = 4
#
# Step 2: curr.next = temp.next
#
# Node 2 now points to node 5.
#
# dummy -> 1 -> 3 -> 2 -> 5
#
# Step 3: temp.next = prev.next
#
# Node 4 now points to node 3.
#
# 4 -> 3 -> 2 -> 5
#
# Step 4: prev.next = temp
#
# Node 1 now points to node 4.
#
# Updated List:
#
# dummy -> 1 -> 4 -> 3 -> 2 -> 5
#
# Return dummy.next
#
# Output: [1, 4, 3, 2, 5]
#
# ---------------- DRY RUN SUMMARY ----------------
#
# Iteration   prev   curr   temp   Linked List
# --------------------------------------------------
# Initial       1      2      -    [1, 2, 3, 4, 5]
#    1          1      2      3    [1, 3, 2, 4, 5]
#    2          1      2      4    [1, 4, 3, 2, 5]
#
# ---------------- EDGE CASE 1 ----------------
#
# Reverse From Head:
#
# head = [1, 2, 3, 4, 5]
# left = 1
# right = 3
#
# prev = dummy
# curr = 1
#
# Initial:
# dummy -> 1 -> 2 -> 3 -> 4 -> 5
#
# Iteration 1:
# dummy -> 2 -> 1 -> 3 -> 4 -> 5
#
# Iteration 2:
# dummy -> 3 -> 2 -> 1 -> 4 -> 5
#
# Output: [3, 2, 1, 4, 5]
#
# Dummy node automatically handles the head modification.
#
# ---------------- EDGE CASE 2 ----------------
#
# No Reversal Required:
#
# head = [1, 2, 3, 4, 5]
# left = 3
# right = 3
#
# right - left = 0
#
# Reversal loop does not execute.
#
# Output: [1, 2, 3, 4, 5]
#
# ---------------- EDGE CASE 3 ----------------
#
# Reverse Entire Linked List:
#
# head = [1, 2, 3, 4, 5]
# left = 1
# right = 5
#
# Initial:     [1, 2, 3, 4, 5]
# Iteration 1: [2, 1, 3, 4, 5]
# Iteration 2: [3, 2, 1, 4, 5]
# Iteration 3: [4, 3, 2, 1, 5]
# Iteration 4: [5, 4, 3, 2, 1]
#
# Output: [5, 4, 3, 2, 1]

# ---------------------------------------------------------
# 4. KEY TAKEAWAYS
# ---------------------------------------------------------
# - Use a dummy node whenever the original head might change.
# - Linked list positions in this problem are 1-indexed.
# - Move (left - 1) times from dummy to reach the predecessor.
# - Perform (right - left) head insertion operations.
# - Both prev and curr remain fixed during reversal.
# - Only temp changes during each iteration.
# - The original starting node becomes the reversed tail.
# - Always preserve the node before modifying connections.
# - Pointer modification order is extremely important.
# - No separate reconnection step is required.
# - Return dummy.next instead of the original head.
# - Reverse actual node connections, not just node values.
#
# Head Insertion Formula:
#
# temp = curr.next
# curr.next = temp.next
# temp.next = prev.next
# prev.next = temp
#
# Pattern Recognition:
#
# Reverse Entire List      -> Three Pointers
# Reverse Partial List     -> Head Insertion
# Reverse Every K Nodes    -> Group Reversal
# Head Might Change        -> Dummy Node
# Remove Nth Node From End -> Two Pointers with Gap
# Find Middle Node         -> Fast and Slow Pointers
# Detect Cycle             -> Fast and Slow Pointers
# Merge Sorted Lists       -> Dummy Node + Two Pointers
#
# Memory Trick:
#
# SAVE -> DETACH -> CONNECT -> INSERT

# ---------------------------------------------------------
# 5. IMPLEMENTATION
# ---------------------------------------------------------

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