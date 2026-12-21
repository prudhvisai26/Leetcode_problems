class Solution:

    # LC 143 - Reorder List
    # Pattern: Fast & Slow Pointers + Reversal + Merge

    # 1. BRUTE FORCE
    # - Traverse the linked list and store all nodes in an array.
    # - Use two pointers at opposite ends of the array.
    # - Alternately connect nodes from the beginning and end.
    # - Set the final node's next pointer to None.
    # TC: O(N) | SC: O(N)

    # 2. OPTIMAL APPROACH
    # - Find the middle using fast and slow pointers.
    # - Split the linked list into two halves.
    # - Reverse the second half using three pointers.
    # - Merge both halves alternatively.
    # - Modify the original linked list in-place.
    # TC: O(N) | SC: O(1)

    # 3. DRY RUN
    # Input: 1 -> 2 -> 3 -> 4 -> 5 -> 6
    #
    # STEP 1: Find middle
    #
    # Iteration | Slow | Fast
    # Initial   |  1   |  2
    #     1     |  2   |  4
    #     2     |  3   |  6
    #
    # STEP 2: Split
    # First half:  1 -> 2 -> 3 -> None
    # Second half: 4 -> 5 -> 6 -> None
    #
    # STEP 3: Reverse second half
    # First half:  1 -> 2 -> 3 -> None
    # Second half: 6 -> 5 -> 4 -> None
    #
    # STEP 4: Merge alternatively
    #
    # head | fast | temp1 | temp2 | Merged portion
    #   1  |   6  |   2   |   5   | 1 -> 6 -> 2
    #   2  |   5  |   3   |   4   | 1 -> 6 -> 2 -> 5 -> 3
    #   3  |   4  | None  | None  | 1 -> 6 -> 2 -> 5 -> 3 -> 4
    #
    # Output: [1,6,2,5,3,4]

    def reverseList(self, head):
        curr = head
        prev = None

        while curr is not None:

            # Save next node before reversing the connection
            nextNode = curr.next
            curr.next = prev

            prev = curr
            curr = nextNode

        return prev

    def reorderList(self, head: ListNode | None) -> None:

        if not head or not head.next:
            return

        # Step 1: Find the middle
        slow = head
        fast = head.next

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        # Step 2: Split the linked list
        temp = slow.next
        slow.next = None

        # Step 3: Reverse the second half
        fast = self.reverseList(temp)

        # Step 4: Merge both halves alternatively
        while fast is not None:

            # Save original next references
            temp1 = head.next
            temp2 = fast.next

            # Rewire connections
            head.next = fast
            fast.next = temp1

            # Advance both pointers
            head = temp1
            fast = temp2

        # 4. KEY TAKEAWAYS
        # - Find Middle -> Split -> Reverse -> Merge.
        # - Initialize fast = head.next to get the first middle.
        # - Disconnect the first half to prevent cycles.
        # - Save next references before modifying connections.
        # - Use while fast because the second half may be shorter.
        # - Odd-length lists retain the middle node at the end.
        # - Modify node connections, not node values.
        # - No explicit return is required.
        # - TC: O(N) + O(N) + O(N) = O(N).
        # - SC: O(1).