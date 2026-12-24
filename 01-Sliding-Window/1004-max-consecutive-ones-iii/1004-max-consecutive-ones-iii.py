class Solution:
    def longestOnes(self, nums: list[int], k: int) -> int:

        # LC 1004 - Max Consecutive Ones III
        # Pattern: Variable Sliding Window + Counter

        # 1. BRUTE FORCE
        # - Iterate through every possible starting index.
        # - Expand the subarray while counting zeros.
        # - Stop when zero count exceeds K.
        # - Update the maximum valid window length.
        # TC: O(N^2) | SC: O(1)

        # 2. OPTIMAL APPROACH
        # - Maintain a sliding window and a zero counter.
        # - Increment the counter whenever a zero enters.
        # - Shrink the window while zero_count > K.
        # - Decrement the counter when a zero leaves.
        # - Update the maximum valid window length.
        # TC: O(N) | SC: O(1)

        # 3. DRY RUN
        # Input: nums = [1,0,1,1,0,1,0], k = 2
        #
        # Right | Value | Left | Zeros | Window Length | Max
        #   0   |   1   |  0   |   0   |       1       |  1
        #   1   |   0   |  0   |   1   |       2       |  2
        #   2   |   1   |  0   |   1   |       3       |  3
        #   3   |   1   |  0   |   1   |       4       |  4
        #   4   |   0   |  0   |   2   |       5       |  5
        #   5   |   1   |  0   |   2   |       6       |  6
        #   6   |   0   |  2   |   2   |       5       |  6
        #
        # At right = 6, zero_count becomes 3.
        # Remove 1, then 0 from the left to restore validity.
        # Output: 6

        left = 0
        zero_count = 0
        max_length = 0

        for right in range(len(nums)):

            # Expand and count incoming zeros
            if nums[right] == 0:
                zero_count += 1

            # Shrink until the window is valid
            while zero_count > k:
                if nums[left] == 0:
                    zero_count -= 1
                left += 1

            max_length = max(max_length, right - left + 1)

        return max_length

        # 4. KEY TAKEAWAYS
        # - Identification: Longest consecutive ones + at most K flips.
        # - Invalid condition: zero_count > k.
        # - Zeros need not be consecutive.
        # - No need to physically flip elements.
        # - No dictionary required, only one counter.
        # - Both pointers move forward at most N times each.
        # - Edge cases: k=0, all zeros, all ones, k=len(nums).
        # - TC: O(N) | SC: O(1)