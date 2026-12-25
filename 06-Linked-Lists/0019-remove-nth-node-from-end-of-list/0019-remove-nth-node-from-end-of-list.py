# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
# 19. Remove Nth Node From End of List
# Difficulty: Medium
# Pattern: Two Pointers - Fixed Gap Technique

# ---------------------------------------------------------
# 1. BRUTE FORCE APPROACH - TWO PASS TRAVERSAL
# ---------------------------------------------------------
# 1. Traverse the entire linked list to calculate its length.
# 2. If length equals n, remove the head by returning head.next.
# 3. Otherwise, move (length - n - 1) steps from the head
#    to reach the node immediately before the target.
# 4. Skip the target node by updating the next pointer.
# 5. Return the original head.
#
# Mathematical Intuition:
#
# Target Position (1-indexed) = length - n + 1
# Target Index (0-indexed)    = length - n
# Previous Node Index         = length - n - 1
#
# Example:
#
# head = [1, 2, 3, 4, 5]
# n = 2
#
# length = 5
#
# Target Index = 5 - 2 = 3 (Node 4)
# Previous Index = 5 - 2 - 1 = 2 (Node 3)
#
# Time Complexity: O(L) - Two traversals.
# Space Complexity: O(1)
#
# L = Length of the linked list.
#
# Bottleneck:
# We traverse the linked list once to calculate its length
# and again to reach the predecessor of the target node.

# ---------------------------------------------------------
# 2. OPTIMAL APPROACH - TWO POINTERS WITH FIXED GAP
# ---------------------------------------------------------
# 1. Initialize slow and fast pointers at the head.
# 2. Move the fast pointer forward n times.
# 3. If fast becomes None, the target is the head node.
#    Return head.next.
# 4. Move both pointers simultaneously until fast reaches
#    the last node.
# 5. Skip the node immediately after slow and return head.
#
# Core Intuition:
#
# Maintain a fixed distance of n edges between fast and slow.
#
# When fast reaches the last node, slow will be positioned
# immediately before the node that needs to be removed.
#
# Mathematical Intuition:
#
# Let L = Length of linked list.
#
# Initially:
# slow index = 0
# fast index = n
#
# When fast reaches the last node:
#
# fast index = L - 1
# slow index = L - 1 - n
#            = L - n - 1
#
# This is exactly the predecessor index required for deletion.
#
# Why while fast.next instead of while fast?
#
# while fast.next:
#     Fast stops at the last node.
#     Slow stops BEFORE the target node.
#
# while fast:
#     Fast moves beyond the last node.
#     Slow stops AT the target node.
#
# We need the predecessor to delete a node from a
# singly linked list using the standard skip operation.
#
# Time Complexity: O(L) - Single forward pass.
# Space Complexity: O(1) - Two pointers.

# ---------------------------------------------------------
# 3. DRY RUN
# ---------------------------------------------------------
# head = [1, 2, 3, 4, 5]
# n = 2
#
# Initially:
#
# 1 -> 2 -> 3 -> 4 -> 5 -> None
#
# slow = 1
# fast = 1
#
# ---------------- STEP 1: CREATE GAP ----------------
#
# Move fast forward n times.
#
# Iteration     Slow     Fast
# ----------------------------
# Initial         1        1
#    1            1        2
#    2            1        3
#
# Current State:
#
# slow = 1
# fast = 3
#
# Fixed Gap = 2
#
# ---------------- STEP 2: CHECK HEAD REMOVAL ----------------
#
# fast is None -> False
#
# Continue traversal.
#
# ---------------- STEP 3: MOVE BOTH POINTERS ----------------
#
# Iteration     Slow     Fast     fast.next
# ------------------------------------------
# Initial         1        3          4
#    1            2        4          5
#    2            3        5         None
#
# Stop traversal because fast.next is None.
#
# slow = 3
# fast = 5
#
# ---------------- STEP 4: REMOVE TARGET ----------------
#
# Original List:
#
# 1 -> 2 -> 3 -> 4 -> 5 -> None
#
# slow = 3
# slow.next = 4
# slow.next.next = 5
#
# Operation:
#
# slow.next = slow.next.next
#
# Node 3 now points directly to node 5.
#
# Updated List:
#
# 1 -> 2 -> 3 -> 5 -> None
#
# Output: [1, 2, 3, 5]
#
# ---------------- EDGE CASE 1 ----------------
#
# Remove Head:
#
# head = [1, 2, 3, 4, 5]
# n = 5
#
# Iteration     Slow     Fast
# ----------------------------
# Initial         1        1
#    1            1        2
#    2            1        3
#    3            1        4
#    4            1        5
#    5            1       None
#
# fast is None -> True
#
# Return head.next
#
# Output: [2, 3, 4, 5]
#
# ---------------- EDGE CASE 2 ----------------
#
# Single Node:
#
# head = [1]
# n = 1
#
# slow = 1
# fast = 1
#
# Move fast once:
#
# fast = None
#
# Return head.next -> None
#
# Output: []
#
# ---------------- EDGE CASE 3 ----------------
#
# Remove Last Node:
#
# head = [1, 2, 3, 4, 5]
# n = 1
#
# Iteration     Slow     Fast
# ----------------------------
# Initial         1        1
# Create Gap      1        2
#    1            2        3
#    2            3        4
#    3            4        5
#
# slow = 4
# slow.next = 5
# slow.next.next = None
#
# slow.next = None
#
# Output: [1, 2, 3, 4]

# ---------------------------------------------------------
# 4. KEY TAKEAWAYS
# ---------------------------------------------------------
# - Use two pointers with a fixed gap for Nth-from-end problems.
# - No need to calculate the linked list length beforehand.
# - Move fast forward n times to establish the required gap.
# - Maintain the same gap while moving both pointers.
# - If fast becomes None after initialization, remove the head.
# - Stop fast at the last node using while fast.next.
# - Slow will point to the predecessor of the target node.
# - Remove the target by skipping its connection.
# - A dummy node is optional when head removal is handled.
# - No additional array, stack or HashMap is required.
#
# Important Formulas:
#
# Target Index      = length - n
# Predecessor Index = length - n - 1
# Fixed Gap         = n
#
# Standard Node Deletion:
#
# prev.next = prev.next.next
#
# Find Nth Node From End:
#
# Move fast n steps.
# Continue while fast exists.
# Slow reaches the target node.
#
# Remove Nth Node From End:
#
# Move fast n steps.
# Continue while fast.next exists.
# Slow reaches the predecessor node.
#
# Pattern Recognition:
#
# Find Middle Node        -> Fast and Slow (Different Speeds)
# Detect Cycle            -> Fast and Slow (Different Speeds)
# Find Nth Node From End  -> Two Pointers (Fixed Gap)
# Remove Nth From End     -> Fixed Gap + Predecessor
# Reverse Entire List     -> Three Pointers
# Reverse Partial List    -> Head Insertion
# Head Might Change       -> Dummy Node or Explicit Edge Case
#
# Memory Trick:
#
# CREATE GAP -> CHECK HEAD -> MOVE TOGETHER -> SKIP NODE

# ---------------------------------------------------------
# 5. IMPLEMENTATION
# ---------------------------------------------------------

class Solution:
    def removeNthFromEnd(
        self, head: ListNode | None, n: int
    ) -> ListNode | None:

        slow = fast = head

        # Create a fixed gap of n nodes
        for _ in range(n):
            fast = fast.next

        # Handle removal of the head
        if fast is None:
            return head.next

        # Move both pointers until fast reaches the last node
        while fast.next:
            fast = fast.next
            slow = slow.next

        # Skip the target node
        slow.next = slow.next.next

        return head