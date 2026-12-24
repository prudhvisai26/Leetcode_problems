class Solution:
    def findDuplicate(self, nums: list[int]) -> int:

        # LC 287 - Find the Duplicate Number
        # Pattern: Fast and Slow Pointers (Floyd's Algorithm)

        # 1. BRUTE FORCE
        # - Compare every element with all subsequent elements.
        # - Return the first duplicate encountered.
        # TC: O(N^2) | SC: O(1)

        # 2. BETTER APPROACH - HASHSET
        # - Maintain a set of previously visited numbers.
        # - Return the number that already exists in the set.
        # TC: O(N) average | SC: O(N)
        # Violates the constant-space constraint.

        # 3. OPTIMAL APPROACH
        # - Treat the array as an implicit linked list.
        # - Each index represents a node and nums[index] its next node.
        # - Move slow one step and fast two steps to detect a cycle.
        # - Reset slow to the original starting position.
        # - Move both pointers equally until they meet.
        # - The cycle entry represents the duplicate number.
        # TC: O(N) | SC: O(1)

        # 4. DRY RUN
        # Input: nums = [1,3,4,2,2]
        #
        # Index:  0  1  2  3  4
        # Value:  1  3  4  2  2
        #
        # Traversal: 0 -> 1 -> 3 -> 2 -> 4 -> 2 -> 4 ...
        #
        # PHASE 1: Detect cycle
        #
        # Iteration | Slow | Fast
        # Initial   |  1   |  1
        #     1     |  3   |  2
        #     2     |  2   |  2
        #
        # Meeting point = 2
        #
        # PHASE 2: Find cycle entry
        #
        # Iteration | Slow | Fast
        # Initial   |  1   |  2
        #     1     |  3   |  4
        #     2     |  2   |  2
        #
        # Output: 2

        slow = nums[0]
        fast = nums[0]

        # Phase 1: Detect the cycle
        while True:
            slow = nums[slow]
            fast = nums[nums[fast]]

            if slow == fast:
                break

        # Phase 2: Find the cycle entrance
        slow = nums[0]

        while slow != fast:
            slow = nums[slow]
            fast = nums[fast]

        return slow

        # 5. KEY TAKEAWAYS
        # - Identification: N+1 elements with values from 1 to N.
        # - Array values can act as pointers to other indices.
        # - nums[i] represents the next node.
        # - nums[nums[i]] represents moving two steps.
        # - Duplicate number creates multiple incoming references.
        # - Index 0 cannot be revisited because values start at 1.
        # - Reset to the same starting position used in Phase 1.
        # - Use == for integer index comparisons.
        # - Sorting violates the input modification constraint.
        # - HashSet violates the constant-space constraint.
        # - Summation fails if the duplicate occurs more than twice.
        # - TC: O(N) | SC: O(1)