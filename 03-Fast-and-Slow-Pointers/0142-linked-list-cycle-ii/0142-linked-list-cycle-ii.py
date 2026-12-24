# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, x):
#         self.val = x
#         self.next = None

class Solution:
    def detectCycle(self, head: Optional[ListNode]) -> Optional[ListNode]:

        # LC 142 - Linked List Cycle II
        # Pattern: Fast and Slow Pointers (Floyd's Algorithm)

        # 1. BRUTE FORCE
        # - Maintain a set of previously visited nodes.
        # - Traverse the linked list one node at a time.
        # - Return the first node encountered twice.
        # - Return None if the linked list terminates.
        # TC: O(N) average | SC: O(N)

        # 2. OPTIMAL APPROACH
        # - Initialize slow, fast and entry pointers at head.
        # - Move slow one step and fast two steps.
        # - Once slow and fast meet, a cycle is confirmed.
        # - Move entry and slow one step at a time.
        # - Their meeting point is the cycle's starting node.
        # TC: O(N) | SC: O(1)

        # 3. DRY RUN
        # Input: head = [1,2,3,4,5,6], pos = 2
        # Last node connects back to node 3.
        #
        # PHASE 1: Detect the cycle
        #
        # Iteration | Slow | Fast | Entry
        # Initial   |  1   |  1   |   1
        #     1     |  2   |  3   |   1
        #     2     |  3   |  5   |   1
        #     3     |  4   |  3   |   1
        #     4     |  5   |  5   |   1
        #
        # Meeting point = Node 5
        #
        # PHASE 2: Find the cycle entry
        #
        # Iteration | Slow | Entry
        # Initial   |  5   |   1
        #     1     |  6   |   2
        #     2     |  3   |   3
        #
        # Output: Node 3 (index 2)

        slow = head
        fast = head
        entry = head

        # Phase 1: Detect the cycle
        while fast and fast.next:

            slow = slow.next
            fast = fast.next.next

            if slow is fast:

                # Phase 2: Move both pointers at equal speed
                while slow is not entry:
                    slow = slow.next
                    entry = entry.next

                return slow

        return None

        # 4. KEY TAKEAWAYS
        # - Identification: Find the starting node of a cycle.
        # - Phase 1: Different speeds to detect the cycle.
        # - Phase 2: Equal speeds to find the entry.
        # - Meeting point may differ from the cycle entry.
        # - Compare node references, not node values.
        # - Return the actual node, not its value or index.
        # - Return None when no cycle exists.
        # - No modification of the linked list is required.
        # - Edge cases: Empty list, self-loop, cycle at head.
        # - TC: O(N) | SC: O(1)