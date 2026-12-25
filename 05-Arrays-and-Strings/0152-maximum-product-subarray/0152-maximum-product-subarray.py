# 152. Maximum Product Subarray
# Difficulty: Medium
# Pattern: Prefix and Suffix Product / Modified Kadane's

# ---------------------------------------------------------
# 1. BRUTE FORCE APPROACH
# ---------------------------------------------------------
# 1. Iterate through every possible starting index.
# 2. Initialize the current product to 1.
# 3. Expand the subarray using another loop.
# 4. Multiply each element into the current product.
# 5. Update the maximum product for every possible subarray.
#
# Time Complexity: O(n²)
# Space Complexity: O(1)
#
# Bottleneck:
# We repeatedly calculate products for overlapping subarrays
# across different starting positions.

# ---------------------------------------------------------
# 2. OPTIMAL APPROACH - PREFIX AND SUFFIX PRODUCT
# ---------------------------------------------------------
# 1. Initialize prefix and suffix products to 1.
# 2. Traverse the array from both directions simultaneously.
# 3. Calculate prefix product from left to right and suffix
#    product from right to left.
# 4. Whenever a running product becomes zero, reset it to 1
#    before processing the next element.
# 5. Update the maximum product using both running products.
#
# Mathematical Intuition:
#
# Case 1: Even number of negative elements
#
# nums = [-2, 3, -4]
#
# Product = -2 * 3 * -4 = 24
#
# The entire nonzero segment produces a positive product.
#
# Case 2: Odd number of negative elements
#
# nums = [-2, 3, -4, 5, -6]
#
# Remove the prefix through the first negative:
# [3, -4, 5, -6] = 360
#
# Remove the suffix starting at the last negative:
# [-2, 3, -4, 5] = 120
#
# Maximum Product = 360
#
# For nonzero integers, every absolute value is at least 1.
# Therefore, an optimal positive product can be found by
# considering these prefix and suffix possibilities.
#
# Case 3: Zero elements
#
# nums = [2, 3, 0, -2, -4]
#
# Zero divides the array into independent nonzero segments.
# [2, 3]   -> 6
# [0]      -> 0
# [-2, -4] -> 8
#
# Reset the product to 1 after considering zero as a candidate.
#
# Time Complexity: O(n) - Single traversal.
# Space Complexity: O(1) - Constant extra variables.

# ---------------------------------------------------------
# 3. DRY RUN
# ---------------------------------------------------------
# nums = [2, 3, -2, 4]
#
# Initially:
# prefix = 1
# suffix = 1
# max_product = -inf
#
# i   Left   Right   Prefix   Suffix   Max Product
# -------------------------------------------------
# 0     2      4        2        4          4
# 1     3     -2        6       -8          6
# 2    -2      3      -12      -24          6
# 3     4      2      -48      -48          6
#
# Maximum Product Subarray = [2, 3]
#
# Output: 6
#
# Edge Case 1: Negative Numbers
#
# nums = [-2, 3, -4]
#
# i   Left   Right   Prefix   Suffix   Max Product
# -------------------------------------------------
# 0    -2     -4       -2       -4         -2
# 1     3      3       -6      -12         -2
# 2    -4     -2       24       24         24
#
# Output: 24
#
# Edge Case 2: Zero in the Array
#
# nums = [-2, 0, -1]
#
# i   Left   Right   Prefix   Suffix   Max Product
# -------------------------------------------------
# 0    -2     -1       -2       -1         -1
# 1     0      0        0        0          0
# 2    -1     -2       -1       -2          0
#
# At index 2, both running products are reset to 1
# before multiplying the next elements.
#
# Output: 0

# ---------------------------------------------------------
# 4. KEY TAKEAWAYS
# ---------------------------------------------------------
# - Never discard negative products immediately.
# - Two negative numbers can produce a positive product.
# - Traverse from both directions to handle negative elements.
# - Zero separates independent nonzero segments.
# - Reset products to 1 because 1 is the multiplicative identity.
# - Initialize maximum product with -inf for negative arrays.
# - Consider zero as a candidate before resetting.
#
# Why Prefix and Suffix?
#
# Left-to-right traversal can exclude a trailing negative.
# Right-to-left traversal can exclude a leading negative.
# Both directions cover the necessary boundary candidates.
#
# Alternative Modified Kadane's Formula:
#
# curr_max = max(num, prev_max * num, prev_min * num)
# curr_min = min(num, prev_max * num, prev_min * num)
# max_product = max(max_product, curr_max)
#
# Pattern Recognition:
#
# Maximum contiguous sum     -> Standard Kadane's
# Maximum contiguous product -> Prefix/Suffix or Modified Kadane's
# Minimum contiguous sum     -> Minimum Kadane's
#
# Memory Trick:
#
# Sum     -> Discard negative running sums.
# Product -> Preserve negative products.
# Zero    -> Record and restart.

# ---------------------------------------------------------
# 5. IMPLEMENTATION
# ---------------------------------------------------------

class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        curr_max = curr_min = max_product = nums[0]

        for i in range(1, len(nums)):
            num = nums[i]

            prev_max = curr_max
            prev_min = curr_min

            curr_max = max(num, prev_max * num, prev_min * num)
            curr_min = min(num, prev_max * num, prev_min * num)

            max_product = max(max_product, curr_max)

        return max_product