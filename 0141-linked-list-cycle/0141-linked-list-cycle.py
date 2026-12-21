# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, x):
#         self.val = x
#         self.next = None

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:

        # LC 141 - Linked List Cycle
        # Pattern: Fast and Slow Pointers (Floyd's Algorithm)

        # 1. BRUTE FORCE
        # - Maintain a set of previously visited nodes.
        # - Traverse the linked list one node at a time.
        # - If a node already exists in the set, return True.
        # - Return False if we reach None.
        # TC: O(N) average | SC: O(N)

        # 2. OPTIMAL APPROACH
        # - Initialize slow and fast pointers at the head.
        # - Move slow by one step and fast by two steps.
        # - If a cycle exists, both pointers eventually meet.
        # - Return True when they reference the same node.
        # - Return False if fast reaches the end.
        # TC: O(N) | SC: O(1)

        # 3. DRY RUN
        # Input: head = [3,2,0,-4], pos = 1
        # Last node connects back to the node with value 2.
        #
        # Iteration | Slow | Fast | Result
        # Initial   |  3   |  3   | Start
        #     1     |  2   |  0   | Continue
        #     2     |  0   |  2   | Continue
        #     3     | -4   | -4   | Cycle detected
        #
        # Output: True

        slow = head
        fast = head

        # Ensure fast can safely move two steps
        while fast and fast.next:

            slow = slow.next
            fast = fast.next.next

            # Check whether both pointers reference the same node
            if slow is fast:
                return True

        return False

        # 4. KEY TAKEAWAYS
        # - Identification: Cycle detection + constant space.
        # - Slow moves one step, fast moves two steps.
        # - Compare node references, not node values.
        # - Check for equality AFTER moving both pointers.
        # - fast and fast.next prevent NoneType errors.
        # - Fast gains one position per iteration inside the cycle.
        # - Meeting point is not necessarily the cycle's starting point.
        # - No visited set is required.
        # - Edge cases: Empty list, single node, self-loop, duplicates.
        # - TC: O(N) | SC: O(1)