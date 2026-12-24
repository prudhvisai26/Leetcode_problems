# 525. Contiguous Array
# Difficulty: Medium
# Pattern: Prefix Sum + HashMap

# ---------------------------------------------------------
# 1. BRUTE FORCE APPROACH
# ---------------------------------------------------------
# 1. Iterate through every possible starting index.
# 2. Initialize two counters to track zeros and ones.
# 3. Expand the subarray using another loop.
# 4. Whenever both counters are equal, update maximum length.
# 5. Reset the counters for every new starting index.
#
# Time Complexity: O(n²)
# Space Complexity: O(1)
#
# Bottleneck:
# We repeatedly calculate the number of zeros and ones
# for overlapping subarrays.

# ---------------------------------------------------------
# 2. OPTIMAL APPROACH - PREFIX SUM + HASHMAP
# ---------------------------------------------------------
# 1. Treat every 0 as -1 and every 1 as +1 on the fly.
# 2. Maintain a running prefix sum.
# 3. Store each prefix sum and its earliest index.
# 4. If the same prefix sum appears again, the elements
#    between those indices have an equal number of 0s and 1s.
# 5. Calculate the length and update the maximum length.
#
# Mathematical Intuition:
#
# prefix_sum = count(ones) - count(zeros)
#
# When zeros and ones are equal:
# count(ones) - count(zeros) = 0
#
# If prefix_sum[i] == prefix_sum[j]:
# prefix_sum[j] - prefix_sum[i] = 0
#
# Therefore, the subarray from i + 1 to j is balanced.
# Length = j - i
#
# Time Complexity: O(n) - Single traversal.
# Space Complexity: O(n) - HashMap stores unique prefix sums.

# ---------------------------------------------------------
# 3. DRY RUN
# ---------------------------------------------------------
# nums = [0, 0, 1, 0, 1, 1, 0]
#
# Conceptual transformation:
#        [-1, -1, 1, -1, 1, 1, -1]
#
# Initially:
# first_index = {0: -1}
# prefix_sum = 0
# max_length = 0
#
# i   num   prefix_sum    Action               max_length
# -------------------------------------------------------
# 0    0       -1         Store -1: 0              0
# 1    0       -2         Store -2: 1              0
# 2    1       -1         2 - 0 = 2                2
# 3    0       -2         3 - 1 = 2                2
# 4    1       -1         4 - 0 = 4                4
# 5    1        0         5 - (-1) = 6             6
# 6    0       -1         6 - 0 = 6                6
#
# Final HashMap:
# {0: -1, -1: 0, -2: 1}
#
# Output: 6

# ---------------------------------------------------------
# 4. KEY TAKEAWAYS
# ---------------------------------------------------------
# - Convert equal frequency problems into zero-sum problems.
# - No additional transformed array is required.
# - Initialize {0: -1} to handle balanced subarrays
#   starting from index 0.
# - Always preserve the earliest index to maximize length.
# - Never overwrite an existing prefix sum index.
#
# Pattern Recognition:
# LC 560 -> Prefix Sum : Frequency
# LC 974 -> Remainder  : Frequency
# LC 525 -> Prefix Sum : Earliest Index
#
# Count subarrays   -> Store frequency.
# Longest subarray  -> Store earliest index.
# Shortest nonempty subarray with exact target sum
#                   -> Store latest index.

# ---------------------------------------------------------
# 5. IMPLEMENTATION
# ---------------------------------------------------------

class Solution:
    def findMaxLength(self, nums: List[int]) -> int:
        first_index = {0: -1}
        prefix_sum = 0
        max_length = 0

        for i, num in enumerate(nums):
            # Treat 0 as -1 and 1 as +1
            prefix_sum += -1 if num == 0 else 1

            if prefix_sum in first_index:
                length = i - first_index[prefix_sum]
                max_length = max(max_length, length)
            else:
                # Preserve the earliest occurrence
                first_index[prefix_sum] = i

        return max_length