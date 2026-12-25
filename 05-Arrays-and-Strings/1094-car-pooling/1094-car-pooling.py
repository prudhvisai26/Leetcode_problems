# 1094. Car Pooling
# Difficulty: Medium
# Pattern: Difference Array + Prefix Sum

# ---------------------------------------------------------
# 1. BRUTE FORCE APPROACH
# ---------------------------------------------------------
# 1. Create an array of size 1001 initialized with zeros.
# 2. Traverse each trip and extract passengers, start and end.
# 3. Increment the passenger count at every location from
#    start to end, excluding the drop-off location.
# 4. If any location exceeds capacity, return False.
# 5. Otherwise, return True after processing all trips.
#
# Time Complexity: O(n * m)
# Space Complexity: O(m)
#
# n = Number of trips
# m = Number of locations
#
# Bottleneck:
# We repeatedly update intermediate locations for every trip,
# even though passengers only enter and leave at two locations.

# ---------------------------------------------------------
# 2. OPTIMAL APPROACH - DIFFERENCE ARRAY + PREFIX SUM
# ---------------------------------------------------------
# 1. Create a difference array of size 1001.
# 2. Add the passenger count at the pickup location.
# 3. Subtract the passenger count at the drop-off location.
# 4. Calculate the running prefix sum to determine the actual
#    number of passengers at each location.
# 5. Return False if the running sum exceeds capacity.
#    Otherwise, return True.
#
# Mathematical Intuition:
#
# For every trip [passengers, start, end]:
#
# diff[start] += passengers
# diff[end]   -= passengers
#
# The positive value starts the passenger contribution.
# The negative value cancels it at the drop-off location.
#
# Prefix Sum = Actual number of passengers inside the car.
#
# Instead of updating every location within a range,
# we update only the two boundaries in O(1) time.
#
# Time Complexity: O(n + m)
# Space Complexity: O(m)
#
# Since m is fixed at 1001:
# Time Complexity: O(n)
# Space Complexity: O(1)

# ---------------------------------------------------------
# 3. DRY RUN
# ---------------------------------------------------------
# trips = [[2, 1, 5], [3, 3, 7]]
# capacity = 4
#
# Initially:
# diff = [0, 0, 0, 0, 0, 0, 0, 0]
#
# Trip 1: [2, 1, 5]
# diff[1] += 2
# diff[5] -= 2
#
# diff = [0, 2, 0, 0, 0, -2, 0, 0]
#
# Trip 2: [3, 3, 7]
# diff[3] += 3
# diff[7] -= 3
#
# diff = [0, 2, 0, 3, 0, -2, 0, -3]
#
# Calculate Prefix Sum:
#
# Location    Change    Current Passengers    Capacity
# ----------------------------------------------------
#    0           0              0               Valid
#    1          +2              2               Valid
#    2           0              2               Valid
#    3          +3              5               Exceeded
#
# 5 > 4, so return False immediately.
#
# Output: False
#
# Edge Case: Same pickup and drop-off location
#
# trips = [[2, 1, 5], [3, 5, 7]]
# capacity = 3
#
# diff[5] = -2 + 3 = 1
#
# diff       = [0, 2, 0, 0, 0, 1, 0, -3]
# prefix_sum = [0, 2, 2, 2, 2, 3, 3,  0]
#
# Output: True

# ---------------------------------------------------------
# 4. KEY TAKEAWAYS
# ---------------------------------------------------------
# - Use a difference array when multiple range updates exist.
# - Update only the boundaries instead of the entire range.
# - Pickup location is inclusive.
# - Drop-off location is exclusive.
# - Always accumulate changes instead of overwriting values.
# - Use prefix sum to reconstruct actual values.
# - Return False only when passengers exceed capacity.
# - Capacity being exactly full is valid.
#
# Pattern Recognition:
#
# Multiple range updates       -> Difference Array
# Multiple range sum queries   -> Prefix Sum
# Count target-sum subarrays   -> Prefix Sum + Frequency
# Longest target-sum subarray  -> Prefix Sum + Earliest Index
#
# General Difference Array Formula:
#
# Inclusive range [L, R]:
# diff[L]     += value
# diff[R + 1] -= value
#
# Exclusive end range [L, R):
# diff[L] += value
# diff[R] -= value

# ---------------------------------------------------------
# 5. IMPLEMENTATION
# ---------------------------------------------------------

class Solution:
    def carPooling(self, trips: list[list[int]], capacity: int) -> bool:
        diff = [0] * 1001

        # Record passenger changes at trip boundaries
        for passengers, start, end in trips:
            diff[start] += passengers
            diff[end] -= passengers

        curr = 0

        # Reconstruct passenger count using prefix sum
        for change in diff:
            curr += change

            if curr > capacity:
                return False

        return True