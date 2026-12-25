# 53. Maximum Subarray
# Difficulty: Medium
# Pattern: Kadane's Algorithm

# ---------------------------------------------------------
# 1. BRUTE FORCE APPROACH
# ---------------------------------------------------------
# 1. Iterate through every possible starting index.
# 2. Initialize the current sum to zero.
# 3. Expand the subarray using another loop.
# 4. Add each element to the current sum.
# 5. Update the maximum sum for every possible subarray.
#
# Time Complexity: O(n²)
# Space Complexity: O(1)
#
# Bottleneck:
# We repeatedly calculate sums for overlapping subarrays
# across different starting positions.

# ---------------------------------------------------------
# 2. OPTIMAL APPROACH - KADANE'S ALGORITHM
# ---------------------------------------------------------
# 1. Initialize current sum to zero and maximum sum to -inf.
# 2. Traverse the array and add each element to current sum.
# 3. Update the maximum sum before resetting the current sum.
# 4. If the current sum becomes negative, reset it to zero.
# 5. Return the maximum sum found during traversal.
#
# Mathematical Intuition:
#
# A negative running sum reduces the value of any future
# subarray that extends it.
#
# Suppose:
# curr_sum = -5
# next_num = 7
#
# Continuing previous subarray:
# -5 + 7 = 2
#
# Starting fresh:
# 7
#
# Therefore, discarding a negative running sum is always
# at least as good for future maximum sum calculations.
#
# Alternative Kadane's Formula:
#
# curr_sum = max(num, curr_sum + num)
# max_sum = max(max_sum, curr_sum)
#
# Time Complexity: O(n) - Single traversal.
# Space Complexity: O(1) - Only two variables are maintained.

# ---------------------------------------------------------
# 3. DRY RUN
# ---------------------------------------------------------
# nums = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
#
# Initially:
# curr_sum = 0
# max_sum = -inf
#
# Index   Num   curr_sum   max_sum   After Reset
# ------------------------------------------------
#   0     -2       -2        -2           0
#   1      1        1         1           1
#   2     -3       -2         1           0
#   3      4        4         4           4
#   4     -1        3         4           3
#   5      2        5         5           5
#   6      1        6         6           6
#   7     -5        1         6           1
#   8      4        5         6           5
#
# Maximum Subarray = [4, -1, 2, 1]
#
# Output: 6
#
# Edge Case: All Negative Numbers
#
# nums = [-3, -2, -5, -1]
#
# Index   Num   curr_sum   max_sum   After Reset
# ------------------------------------------------
#   0     -3       -3        -3           0
#   1     -2       -2        -2           0
#   2     -5       -5        -2           0
#   3     -1       -1        -1           0
#
# Output: -1
#
# Updating max_sum before resetting curr_sum ensures
# that all-negative arrays are handled correctly.

# ---------------------------------------------------------
# 4. KEY TAKEAWAYS
# ---------------------------------------------------------
# - Use Kadane's Algorithm for maximum contiguous subarray sum.
# - Maintain a running sum and a global maximum.
# - Negative running sums hurt future subarrays.
# - Reset the running sum whenever it becomes negative.
# - Always update maximum sum BEFORE resetting current sum.
# - Initialize maximum sum with -inf to handle negative arrays.
# - A negative element does not necessarily require a reset.
# - Only a negative running sum requires a reset.
#
# Pattern Recognition:
#
# Maximum contiguous sum     -> Kadane's Algorithm
# Minimum contiguous sum     -> Minimum Kadane's
# Maximum contiguous product -> Modified Kadane's
# Maximum sum of K elements  -> Fixed Sliding Window
# Count subarrays with sum K -> Prefix Sum + Frequency
# Longest subarray sum K     -> Prefix Sum + Earliest Index
#
# Memory Trick:
#
# ADD -> UPDATE -> RESET

# ---------------------------------------------------------
# 5. IMPLEMENTATION
# ---------------------------------------------------------

class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        curr_sum = 0
        max_sum = float("-inf")

        for num in nums:
            curr_sum += num

            # Update maximum before resetting
            max_sum = max(max_sum, curr_sum)

            # Discard negative running sum
            if curr_sum < 0:
                curr_sum = 0

        return max_sum