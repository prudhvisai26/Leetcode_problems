# LC 974 - Subarray Sums Divisible by K
# Difficulty: Medium
# Pattern: Prefix Sum + HashMap + Modulo

# ---------------------------------------------------------
# 1. BRUTE FORCE APPROACH
# ---------------------------------------------------------
# - Iterate through every possible starting index.
# - Extend the subarray using another loop.
# - Maintain a running sum for each starting index.
# - If the sum is divisible by k, increment count.
#
# TC: O(N^2)
# SC: O(1)

# ---------------------------------------------------------
# 2. OPTIMAL APPROACH
# ---------------------------------------------------------
# - Maintain a running prefix sum.
# - Calculate remainder = curr_sum % k.
# - If two prefix sums have the same remainder, their
#   difference is divisible by k.
# - Add the previous frequency of the remainder to count.
# - Update the frequency of the current remainder.
#
# Formula:
# (prefix[j] - prefix[i]) % k == 0
# Therefore:
# prefix[j] % k == prefix[i] % k
#
# TC: O(N) average
# SC: O(min(N, K))

# ---------------------------------------------------------
# 3. DRY RUN
# ---------------------------------------------------------
# nums = [4, 5, 0, -2, -3, 1], k = 5
#
# Initially:
# curr_sum = 0, count = 0, d = {0: 1}
#
# Num   Sum   Rem   Prev Freq   Count   Dictionary
#  4     4     4        0         0     {0:1, 4:1}
#  5     9     4        1         1     {0:1, 4:2}
#  0     9     4        2         3     {0:1, 4:3}
# -2     7     2        0         3     {0:1, 4:3, 2:1}
# -3     4     4        3         6     {0:1, 4:4, 2:1}
#  1     5     0        1         7     {0:2, 4:4, 2:1}
#
# Output: 7

# ---------------------------------------------------------
# 4. KEY TAKEAWAYS
# ---------------------------------------------------------
# - Exact sum K       -> Search curr_sum - k
# - Divisible by K    -> Search curr_sum % k
# - Count subarrays   -> Store frequencies
# - Longest subarray  -> Store earliest index
# - d = {0:1} handles subarrays starting at index 0.
# - Always search before updating the frequency.
# - Python handles negative modulo with positive k.
#   Example: -2 % 5 = 3
# - At most k distinct remainders are possible.

# ---------------------------------------------------------
# 5. OPTIMAL IMPLEMENTATION
# ---------------------------------------------------------

class Solution:
    def subarraysDivByK(self, nums: list[int], k: int) -> int:
        curr_sum = 0
        count = 0

        # Empty prefix has remainder 0
        d = {0: 1}

        for num in nums:
            curr_sum += num
            remainder = curr_sum % k

            # Same remainder means the difference is divisible by k
            if remainder in d:
                count += d[remainder]

            # Update frequency after counting valid subarrays
            d[remainder] = d.get(remainder, 0) + 1

        return count