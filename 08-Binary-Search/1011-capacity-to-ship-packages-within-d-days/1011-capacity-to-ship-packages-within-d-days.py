# ============================================================
# 1011. Capacity To Ship Packages Within D Days
# Difficulty: Medium
# Pattern: Binary Search on Answer | Greedy Feasibility
# ============================================================


# ------------------------------------------------------------
# 1. BRUTE FORCE APPROACH
# ------------------------------------------------------------
#
# Approach:
# 1. Start with the minimum possible capacity, max(weights).
# 2. Try every capacity up to sum(weights).
# 3. For each capacity, calculate the required shipping days
#    by loading packages sequentially.
# 4. If the required days are less than or equal to the
#    allowed days, return the current capacity.
# 5. Otherwise, increase the capacity and repeat.
#
# Example:
#
# weights = [3, 2, 2, 4, 1, 4]
# days = 3
#
# Capacity 4 -> 5 days -> Impossible
# Capacity 5 -> 4 days -> Impossible
# Capacity 6 -> 3 days -> Possible
#
# Output = 6
#
# Time Complexity: O(n * R)
# Space Complexity: O(1)
#
# Where:
# n = Number of packages
# R = sum(weights) - max(weights) + 1
#
# Bottleneck:
# We check every possible capacity individually.
# Each capacity requires traversing the packages.


# ------------------------------------------------------------
# 2. OPTIMAL APPROACH - BINARY SEARCH ON ANSWER
# ------------------------------------------------------------
#
# Intuition:
# Increasing the ship's capacity allows us to carry more
# packages in a single day.
#
# If a particular capacity allows us to ship all packages
# within the given days, every larger capacity also works.
#
# This creates a monotonic feasibility condition.
#
# Example:
#
# weights = [3, 2, 2, 4, 1, 4]
# days = 3
#
# Capacity = [4, 5, 6, 7, 8, 9, 10, ..., 16]
# Possible = [F, F, T, T, T, T,  T, ...,  T]
#                  ^
#              First True
#
# Our objective is to find the minimum feasible capacity.
#
# ------------------------------------------------------------
# STEP 1 - IDENTIFY THE SEARCH SPACE
# ------------------------------------------------------------
#
# Minimum Capacity:
# left = max(weights)
#
# Maximum Capacity:
# right = sum(weights)
#
# Why use max(weights) as the lower boundary?
#
# - Packages cannot be divided.
# - The ship must carry the heaviest individual package.
# - Any smaller capacity is automatically impossible.
#
# Why use sum(weights) as the upper boundary?
#
# - At this capacity, all packages can be shipped
#   within a single day.
# - We never need a larger capacity.
#
# ------------------------------------------------------------
# STEP 2 - CREATE A GREEDY FEASIBILITY FUNCTION
# ------------------------------------------------------------
#
# The helper function determines whether all packages
# can be shipped within the allowed number of days
# using a given capacity.
#
# Initialize:
#
# currentLoad = 0
# requiredDays = 1
#
# Traverse each package in its original order.
#
# Case 1 - Package fits within the current capacity:
#
# currentLoad + weight <= capacity
#
# Add the package to the current day's load.
#
# currentLoad += weight
#
# Case 2 - Package exceeds the current capacity:
#
# currentLoad + weight > capacity
#
# Start a new shipping day.
#
# requiredDays += 1
# currentLoad = weight
#
# Early Termination:
#
# If requiredDays > days:
#     Return False
#
# Otherwise, after processing all packages:
#     Return True
#
# ------------------------------------------------------------
# STEP 3 - PERFORM BINARY SEARCH
# ------------------------------------------------------------
#
# Approach:
# 1. Initialize left = max(weights) and right = sum(weights).
# 2. Calculate the middle capacity.
# 3. Check whether all packages can be shipped using
#    the current capacity within the allowed days.
# 4. If feasible, search for a smaller capacity.
# 5. Otherwise, increase the capacity.
#
# Important Conditions:
#
# If canShip(mid) is True:
#     right = mid - 1
#
# If canShip(mid) is False:
#     left = mid + 1
#
# Return left.
#
# ------------------------------------------------------------
# IMPORTANT OBSERVATIONS
# ------------------------------------------------------------
#
# Why initialize requiredDays with 1?
#
# We start loading packages on the first shipping day.
# Every capacity being tested can carry at least one package.
#
#
# Why reset currentLoad to weight instead of zero?
#
# The current package could not fit in the previous day's
# shipment, so it becomes the first package of the new day.
#
# Example:
#
# capacity = 6
# currentLoad = 5
# weight = 2
#
# 5 + 2 = 7 > 6
#
# Start a new day.
# currentLoad = 2
#
# Resetting to zero would incorrectly skip the package.
#
#
# Why use > instead of >= when starting a new day?
#
# A shipment exactly equal to the capacity is valid.
#
#
# Why use a greedy approach?
#
# Packages must be shipped in their original order.
# Loading as many consecutive packages as possible each
# day ensures that the fewest possible days are used
# for the given capacity.
#
# Ending a day earlier cannot allow us to ship more
# packages by that day.
#
#
# Why can't we sort the packages?
#
# The problem requires preserving the original order.
# Sorting would change the shipping sequence and could
# produce an invalid answer.
#
#
# Why can't we use ceiling division like Koko?
#
# Packages cannot be split between different days.
# The order of packages must also be preserved.
#
# Example:
#
# weights = [3, 3, 3]
# capacity = 5
#
# Incorrect:
# ceil(9 / 5) = 2 days
#
# Actual:
# Day 1 -> [3]
# Day 2 -> [3]
# Day 3 -> [3]
#
# Required Days = 3
#
#
# Why return True when requiredDays < days?
#
# Finishing earlier than the allowed number of days
# also satisfies the problem's requirements.
#
#
# Why can we terminate the helper function early?
#
# Once requiredDays exceeds the allowed days,
# processing additional packages cannot decrease
# the number of days already used.
#
#
# Why return left?
#
# When binary search terminates, left points to
# the first feasible capacity.
#
#
# Time Complexity:
#
# Finding max(weights)   -> O(n)
# Finding sum(weights)   -> O(n)
# Binary Search          -> O(log(R + 1)) iterations
# Feasibility Check      -> O(n) per iteration
#
# Total Time Complexity  -> O(n * log(R + 1))
#
# Where R = sum(weights) - max(weights) + 1
#
# Space Complexity: O(1)
#
# Only a constant number of variables are maintained.


# ------------------------------------------------------------
# 3. DRY RUN
# ------------------------------------------------------------
#
# Input:
#
# weights = [3, 2, 2, 4, 1, 4]
# days = 3
#
# Initial:
#
# left = max(weights) = 4
# right = sum(weights) = 16
#
# ------------------------------------------------------------
# Left | Right | Mid | Required Days | Possible | Action
# ------------------------------------------------------------
#  4   |  16   | 10  |       2       |   True   | right = 9
#  4   |   9   |  6  |       3       |   True   | right = 5
#  4   |   5   |  4  |       5       |   False  | left = 5
#  5   |   5   |  5  |       4       |   False  | left = 6
# ------------------------------------------------------------
#
# Required days above show complete shipping schedules.
# The optimized helper stops as soon as days exceed 3.
#
# ------------------------------------------------------------
# ITERATION 1
# ------------------------------------------------------------
#
# left = 4, right = 16
#
# mid = (4 + 16) // 2 = 10
#
# Capacity = 10
#
# Day 1 -> [3, 2, 2] -> Load = 7
# Day 2 -> [4, 1, 4] -> Load = 9
#
# Required Days = 2
#
# 2 <= 3 -> Possible
#
# Try a smaller capacity.
# right = mid - 1 = 9
#
# ------------------------------------------------------------
# ITERATION 2
# ------------------------------------------------------------
#
# left = 4, right = 9
#
# mid = (4 + 9) // 2 = 6
#
# Capacity = 6
#
# ------------------------------------------------------------
# Weight | Load + Weight | Action  | Current Load | Days
# ------------------------------------------------------------
#   3    | 0 + 3 = 3     | Load    |      3       |  1
#   2    | 3 + 2 = 5     | Load    |      5       |  1
#   2    | 5 + 2 = 7     | New Day |      2       |  2
#   4    | 2 + 4 = 6     | Load    |      6       |  2
#   1    | 6 + 1 = 7     | New Day |      1       |  3
#   4    | 1 + 4 = 5     | Load    |      5       |  3
# ------------------------------------------------------------
#
# Day 1 -> [3, 2] -> Load = 5
# Day 2 -> [2, 4] -> Load = 6
# Day 3 -> [1, 4] -> Load = 5
#
# Required Days = 3
#
# 3 <= 3 -> Possible
#
# Try a smaller capacity.
# right = mid - 1 = 5
#
# ------------------------------------------------------------
# ITERATION 3
# ------------------------------------------------------------
#
# left = 4, right = 5
#
# mid = (4 + 5) // 2 = 4
#
# Capacity = 4
#
# Day 1 -> [3]
# Day 2 -> [2, 2]
# Day 3 -> [4]
# Day 4 -> [1]
# Day 5 -> [4]
#
# Required Days = 5
#
# The helper returns False as soon as Day 4 begins.
#
# Increase the capacity.
# left = mid + 1 = 5
#
# ------------------------------------------------------------
# ITERATION 4
# ------------------------------------------------------------
#
# left = 5, right = 5
#
# mid = (5 + 5) // 2 = 5
#
# Capacity = 5
#
# Day 1 -> [3, 2]
# Day 2 -> [2]
# Day 3 -> [4, 1]
# Day 4 -> [4]
#
# Required Days = 4
#
# 4 > 3 -> Impossible
#
# Increase the capacity.
# left = mid + 1 = 6
#
# left = 6
# right = 5
#
# Search space exhausted.
#
# Return left = 6
#
# Final Output = 6


# ------------------------------------------------------------
# 4. EDGE CASES
# ------------------------------------------------------------
#
# Single package:
# weights = [10], days = 1
# Output = 10
#
# Only one shipping day:
# weights = [1, 2, 3, 4, 5], days = 1
# Output = 15
#
# Days equal to the number of packages:
# weights = [1, 2, 3, 4, 5], days = 5
# Output = 5
#
# All packages have equal weights:
# weights = [5, 5, 5, 5], days = 2
# Output = 10
#
# All packages have weight one:
# weights = [1, 1, 1, 1, 1], days = 2
# Output = 3
#
# One significantly heavier package:
# weights = [1, 2, 20, 3, 4], days = 3
# Output = 20
#
# Capacity exactly filled:
# weights = [3, 3, 3, 3], days = 2
# Output = 6
#
# Finishing before the allowed days:
# weights = [1, 2, 3, 1, 1], days = 4
# Output = 3


# ------------------------------------------------------------
# 5. KEY TAKEAWAYS
# ------------------------------------------------------------
#
# Pattern Recognition:
# - Minimum possible capacity.
# - Complete tasks within a given number of days.
# - Preserve the original order.
# - Divide an array into consecutive groups.
# - Minimize the maximum group sum.
# - Increasing capacity preserves feasibility.
#
# Important Formulas:
#
# Minimum Capacity = max(weights)
# Maximum Capacity = sum(weights)
#
# Initial Days = 1
# Initial Load = 0
#
# Start New Day:
# currentLoad + weight > capacity
#
# Feasibility:
# requiredDays <= days
#
# Binary Search on Answer:
#
# Possible   -> right = mid - 1
# Impossible -> left = mid + 1
# Return left
#
# Difference Between LC 875 and LC 1011:
#
# LC 875 - Koko Eating Bananas:
# Minimize       = Eating Speed
# Lower Boundary = 1
# Upper Boundary = max(piles)
# Feasibility    = Ceiling Division
#
# LC 1011 - Ship Packages:
# Minimize       = Ship Capacity
# Lower Boundary = max(weights)
# Upper Boundary = sum(weights)
# Feasibility    = Greedy Sequential Loading
#
# Related Problems:
# - 410. Split Array Largest Sum
# - Allocate Minimum Number of Pages
# - Painter's Partition Problem
#
# Common Mistakes:
# - Initializing left with 1 instead of max(weights).
# - Initializing requiredDays with 0.
# - Resetting currentLoad to zero after exceeding capacity.
# - Using >= instead of > when checking capacity.
# - Sorting the packages.
# - Applying ceiling division to the total weight.
# - Checking requiredDays == days instead of <= days.
# - Returning immediately when a valid capacity is found.
#
# Memory Trick:
#
# Minimum Capacity -> First True
# Largest Package  -> Lower Boundary
# Total Weight     -> Upper Boundary
# Exceeds Capacity -> Start New Day
# New Day Load     -> Current Package Weight
# Possible         -> Try Smaller Capacity
# Impossible       -> Try Larger Capacity


# ------------------------------------------------------------
# 6. OPTIMAL IMPLEMENTATION
# ------------------------------------------------------------

class Solution:
    def shipWithinDays(self, weights: list[int], days: int) -> int:

        def canShip(capacity: int) -> bool:
            currentLoad = 0
            requiredDays = 1

            for weight in weights:
                if currentLoad + weight <= capacity:
                    currentLoad += weight
                else:
                    # Start a new day with the current package.
                    currentLoad = weight
                    requiredDays += 1

                    if requiredDays > days:
                        return False

            return True

        left, right = max(weights), sum(weights)

        while left <= right:
            mid = (left + right) // 2

            if canShip(mid):
                # Current capacity works, try a smaller one.
                right = mid - 1
            else:
                left = mid + 1

        return left