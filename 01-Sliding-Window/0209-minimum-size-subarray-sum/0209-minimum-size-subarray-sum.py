class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:

        # LC 209 - Minimum Size Subarray Sum
        # Pattern: Variable Sliding Window - Minimum Length

        # 1. BRUTE FORCE
        # - Iterate through every possible starting index.
        # - Expand the subarray while calculating its sum.
        # - Once sum >= target, update minimum length and break.
        # - Repeat for every starting index.
        # TC: O(N^2) | SC: O(1)

        # 2. OPTIMAL APPROACH
        # - Expand the window by adding incoming elements.
        # - Once the sum reaches or exceeds the target,
        #   update the minimum length.
        # - Shrink while the window remains valid.
        # - Return 0 if no valid window exists.
        # TC: O(N) | SC: O(1)

        # 3. DRY RUN
        # Input: target = 7, nums = [2,3,1,2,4,3]
        #
        # Right | Window       | Sum | MinLength | Action
        #   0   | [2]          |  2  | inf       | Expand
        #   1   | [2,3]        |  5  | inf       | Expand
        #   2   | [2,3,1]      |  6  | inf       | Expand
        #   3   | [2,3,1,2]    |  8  | 4         | Shrink
        #   3   | [3,1,2]      |  6  | 4         | Expand
        #   4   | [3,1,2,4]    | 10  | 4         | Shrink
        #   4   | [1,2,4]      |  7  | 3         | Shrink
        #   4   | [2,4]        |  6  | 3         | Expand
        #   5   | [2,4,3]      |  9  | 3         | Shrink
        #   5   | [4,3]        |  7  | 2         | Shrink
        #   5   | [3]          |  3  | 2         | End
        #
        # Output: 2

        min_length = float("inf")
        window_sum = 0
        left = 0

        for right in range(len(nums)):
            window_sum += nums[right]

            # Shrink while the window is valid
            while window_sum >= target:

                # Update minimum BEFORE removing elements
                min_length = min(min_length, right - left + 1)

                window_sum -= nums[left]
                left += 1

        return 0 if min_length == float("inf") else min_length

        # 4. KEY TAKEAWAYS
        # - Identification: Minimum length + contiguous + target sum.
        # - Expand when window_sum < target.
        # - Shrink while window_sum >= target.
        # - Update minimum BEFORE shrinking.
        # - Initialize minimum length with infinity.
        # - Positive numbers guarantee predictable sum changes.
        # - Negative numbers can invalidate this approach.
        # - Both pointers move forward at most N times each.
        # - TC: O(N) | SC: O(1)