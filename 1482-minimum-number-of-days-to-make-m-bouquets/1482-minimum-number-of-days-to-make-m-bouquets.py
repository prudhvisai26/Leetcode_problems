# ============================================================
# 1482. Minimum Number of Days to Make m Bouquets
# Difficulty: Medium
# Pattern: Binary Search on Answer | Greedy Feasibility
# ============================================================


# ------------------------------------------------------------
# 1. BRUTE FORCE APPROACH
# ------------------------------------------------------------
#
# Approach:
# 1. Check whether enough flowers exist to create m bouquets.
# 2. Start from the minimum bloom day.
# 3. Try every possible day up to the maximum bloom day.
# 4. For each day, count how many bouquets can be created
#    using consecutive bloomed flowers.
# 5. Return the first day when at least m bouquets
#    can be created.
#
# Example:
#
# bloomDay = [1, 10, 3, 10, 2]
# m = 3
# k = 1
#
# Day 1 -> 1 bouquet  -> Impossible
# Day 2 -> 2 bouquets -> Impossible
# Day 3 -> 3 bouquets -> Possible
#
# Output = 3
#
# Time Complexity: O(n * R)
# Space Complexity: O(1)
#
# Where:
# n = Number of flowers
# R = max(bloomDay) - min(bloomDay) + 1
#
# Bottleneck:
# We check every possible day individually.
# Each day requires traversing the entire flower array.
# Bloom days can be as large as 10^9.


# ------------------------------------------------------------
# 2. OPTIMAL APPROACH - BINARY SEARCH ON ANSWER
# ------------------------------------------------------------
#
# Intuition:
# Once a flower blooms, it remains available on every
# subsequent day.
#
# If we can create m bouquets on a particular day,
# we can also create them on every later day.
#
# This creates a monotonic feasibility condition.
#
# Example:
#
# bloomDay = [1, 10, 3, 10, 2]
# m = 3
# k = 1
#
# Day      = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# Possible = [F, F, T, T, T, T, T, T, T,  T]
#                   ^
#               First True
#
# Our objective is to find the minimum feasible day.
#
# ------------------------------------------------------------
# STEP 1 - CHECK THE IMPOSSIBLE CONDITION
# ------------------------------------------------------------
#
# Required Flowers = m * k
# Available Flowers = len(bloomDay)
#
# If m * k > len(bloomDay):
#     Return -1
#
# Example:
#
# bloomDay = [1, 10, 3, 10, 2]
# m = 3
# k = 2
#
# Required Flowers = 3 * 2 = 6
# Available Flowers = 5
#
# Even after every flower blooms, we cannot create
# the required number of bouquets.
#
# Output = -1
#
# ------------------------------------------------------------
# STEP 2 - IDENTIFY THE SEARCH SPACE
# ------------------------------------------------------------
#
# Minimum Possible Day:
# left = min(bloomDay)
#
# Maximum Possible Day:
# right = max(bloomDay)
#
# Why use min(bloomDay)?
#
# Before the earliest bloom day, no flowers are available.
#
# Why use max(bloomDay)?
#
# By the maximum bloom day, every flower has bloomed.
# If enough flowers exist, creating m bouquets is guaranteed.
#
# ------------------------------------------------------------
# STEP 3 - CREATE A GREEDY FEASIBILITY FUNCTION
# ------------------------------------------------------------
#
# The helper function determines whether we can create
# at least m bouquets by a given day.
#
# Initialize:
#
# consecutive = 0
# bouquets = 0
#
# Case 1 - Flower has bloomed:
#
# bloom <= day
#
# Increment the consecutive flower count.
#
# Case 2 - Enough consecutive flowers are available:
#
# consecutive == k
#
# Increment the bouquet count.
# Reset consecutive to zero.
#
# Case 3 - Flower has not bloomed:
#
# bloom > day
#
# Reset consecutive to zero because adjacency is broken.
#
# Early Termination:
#
# If bouquets == m:
#     Return True
#
# If the traversal finishes without creating enough
# bouquets, return False.
#
# ------------------------------------------------------------
# STEP 4 - PERFORM BINARY SEARCH
# ------------------------------------------------------------
#
# Approach:
# 1. Initialize left and right using the minimum
#    and maximum bloom days.
# 2. Calculate the middle day.
# 3. Check whether m bouquets can be created by that day.
# 4. If feasible, search for an earlier day.
# 5. Otherwise, search for a later day.
#
# Important Conditions:
#
# If canMake(mid) is True:
#     right = mid - 1
#
# If canMake(mid) is False:
#     left = mid + 1
#
# Return left.
#
# ------------------------------------------------------------
# IMPORTANT OBSERVATIONS
# ------------------------------------------------------------
#
# Why use bloom <= day instead of bloom == day?
#
# A flower that bloomed earlier remains available
# on subsequent days.
#
# Example:
#
# bloomDay = [1, 2, 3]
# currentDay = 3
#
# All three flowers are available.
#
#
# Why maintain a consecutive flower count?
#
# Each bouquet requires k adjacent bloomed flowers.
# Counting the total number of bloomed flowers alone
# does not guarantee that they are adjacent.
#
# Example:
#
# bloomDay = [1, 10, 3, 10, 2]
# day = 3
# k = 2
#
# Available = [T, F, T, F, T]
#
# Total bloomed flowers = 3
# Consecutive pairs = 0
#
# Bouquets possible = 0
#
#
# Why reset consecutive after creating a bouquet?
#
# Every flower can be used only once.
# Resetting prevents previously consumed flowers
# from being reused in another bouquet.
#
#
# Why reset consecutive when encountering an
# unbloomed flower?
#
# An unbloomed flower breaks the adjacency between
# the flowers on its left and right.
#
#
# Why is the greedy approach correct?
#
# Creating a bouquet immediately after finding k
# consecutive flowers leaves the maximum possible
# remaining flowers available for future bouquets.
#
# A consecutive group of length L can create
# exactly L // k non-overlapping bouquets.
#
#
# Why can't we sort bloomDay?
#
# Sorting changes the original positions of flowers
# and destroys the adjacency requirement.
#
#
# Why can we return True immediately when bouquets == m?
#
# We have already satisfied the required condition.
# Additional flowers cannot invalidate existing bouquets.
#
#
# Why do we no longer need ans = -1?
#
# The initial impossible-condition check guarantees
# that a feasible answer exists within the search range.
#
# Therefore, left will represent the minimum feasible
# day after binary search terminates.
#
#
# Time Complexity:
#
# Finding minimum and maximum -> O(n)
# Binary Search               -> O(log(R + 1))
# Feasibility Check           -> O(n) per iteration
#
# Total Time Complexity       -> O(n * log(R + 1))
#
# Where R = max(bloomDay) - min(bloomDay) + 1
#
# Space Complexity: O(1)
#
# No additional arrays or recursion are required.


# ------------------------------------------------------------
# 3. DRY RUN
# ------------------------------------------------------------
#
# EXAMPLE 1
#
# bloomDay = [1, 10, 3, 10, 2]
# m = 3
# k = 1
#
# Required Flowers = 3 * 1 = 3
# Available Flowers = 5
#
# Initial:
# left = 1
# right = 10
#
# ------------------------------------------------------------
# Left | Right | Mid | Bouquets | Possible | Action
# ------------------------------------------------------------
#  1   |  10   |  5  |    3     |   True   | right = 4
#  1   |   4   |  2  |    2     |   False  | left = 3
#  3   |   4   |  3  |    3     |   True   | right = 2
# ------------------------------------------------------------
#
# Iteration 1:
#
# mid = (1 + 10) // 2 = 5
#
# bloomDay = [1, 10, 3, 10, 2]
# Available = [T, F, T, F, T]
#
# Bouquets = 3
#
# 3 >= 3 -> Possible
#
# Search for an earlier day.
# right = mid - 1 = 4
#
#
# Iteration 2:
#
# mid = (1 + 4) // 2 = 2
#
# Available = [T, F, F, F, T]
#
# Bouquets = 2
#
# 2 < 3 -> Impossible
#
# Search for a later day.
# left = mid + 1 = 3
#
#
# Iteration 3:
#
# mid = (3 + 4) // 2 = 3
#
# Available = [T, F, T, F, T]
#
# Bouquets = 3
#
# 3 >= 3 -> Possible
#
# right = mid - 1 = 2
#
# left = 3
# right = 2
#
# Search space exhausted.
#
# Final Output = 3
#
#
# ------------------------------------------------------------
# EXAMPLE 2 - UNDERSTANDING ADJACENCY
# ------------------------------------------------------------
#
# bloomDay = [7, 7, 7, 7, 12, 7, 7]
# m = 2
# k = 3
#
# Required Flowers = 6
# Available Flowers = 7
#
# Consider currentDay = 7
#
# ------------------------------------------------------------
# Index | Bloom | Available | Consecutive | Bouquets
# ------------------------------------------------------------
#   0   |   7   |   True    |      1      |    0
#   1   |   7   |   True    |      2      |    0
#   2   |   7   |   True    |    3 -> 0   |    1
#   3   |   7   |   True    |      1      |    1
#   4   |  12   |   False   |      0      |    1
#   5   |   7   |   True    |      1      |    1
#   6   |   7   |   True    |      2      |    1
# ------------------------------------------------------------
#
# Available = [T, T, T, T, F, T, T]
#
# First consecutive group:
# 4 // 3 = 1 bouquet
#
# Second consecutive group:
# 2 // 3 = 0 bouquets
#
# Total Bouquets = 1
#
# Although 6 flowers have bloomed, we cannot create
# 2 bouquets because adjacency is broken.
#
# Consider currentDay = 12
#
# Available = [T, T, T, T, T, T, T]
#
# Total Bouquets = 7 // 3 = 2
#
# ------------------------------------------------------------
# Left | Right | Mid | Bouquets | Possible | Action
# ------------------------------------------------------------
#  7   |  12   |  9  |    1     |   False  | left = 10
# 10   |  12   | 11  |    1     |   False  | left = 12
# 12   |  12   | 12  |    2     |   True   | right = 11
# ------------------------------------------------------------
#
# Final Output = 12


# ------------------------------------------------------------
# 4. EDGE CASES
# ------------------------------------------------------------
#
# Insufficient flowers:
# bloomDay = [1, 10, 3, 10, 2], m = 3, k = 2
# Output = -1
#
# Single flower:
# bloomDay = [5], m = 1, k = 1
# Output = 5
#
# All flowers bloom on the same day:
# bloomDay = [4, 4, 4, 4], m = 2, k = 2
# Output = 4
#
# Only one flower required per bouquet:
# bloomDay = [1, 10, 3, 10, 2], m = 3, k = 1
# Output = 3
#
# All flowers required:
# bloomDay = [1, 2, 3, 4], m = 2, k = 2
# Output = 4
#
# Adjacency is broken:
# bloomDay = [1, 10, 1, 10, 1], m = 1, k = 2
# Output = 10
#
# Multiple bouquets from one consecutive group:
# bloomDay = [2, 2, 2, 2, 2, 2], m = 2, k = 3
# Output = 2
#
# Only one bouquet required:
# bloomDay = [5, 1, 2, 3, 8], m = 1, k = 3
# Output = 3
#
# Large bloom days:
# bloomDay = [1, 1000000000], m = 1, k = 2
# Output = 1000000000


# ------------------------------------------------------------
# 5. KEY TAKEAWAYS
# ------------------------------------------------------------
#
# Pattern Recognition:
# - Minimum number of days.
# - Minimum feasible answer.
# - Consecutive or adjacent elements.
# - Non-overlapping groups.
# - Increasing the candidate day preserves feasibility.
#
# Important Formulas:
#
# Impossible Condition:
# m * k > len(bloomDay)
#
# Search Boundaries:
# left = min(bloomDay)
# right = max(bloomDay)
#
# Flower Availability:
# bloom <= day
#
# Bouquet Creation:
# consecutive == k
#
# Bouquets from a Consecutive Group:
# groupLength // k
#
# Feasibility:
# bouquets >= m
#
# Binary Search on Answer:
#
# Possible   -> right = mid - 1
# Impossible -> left = mid + 1
# Return left
#
# Reset Consecutive Count When:
# 1. A bouquet is successfully created.
# 2. An unbloomed flower breaks adjacency.
#
# Common Mistakes:
# - Forgetting the impossible-condition check when
#   returning left directly.
# - Sorting the bloomDay array.
# - Checking bloom == day instead of bloom <= day.
# - Counting all bloomed flowers without checking adjacency.
# - Forgetting to reset the count after creating a bouquet.
# - Forgetting to reset the count for unbloomed flowers.
# - Reusing flowers across multiple bouquets.
# - Returning immediately when a feasible day is found
#   inside the binary search.
#
# Memory Trick:
#
# Minimum Days     -> First True
# Flower Bloomed   -> Increment Consecutive Count
# Flower Unbloomed -> Reset Consecutive Count
# Count Reaches k  -> Create Bouquet and Reset
# Bouquets Reach m -> Return True
# Possible         -> Search Earlier Days
# Impossible       -> Search Later Days


# ------------------------------------------------------------
# 6. OPTIMAL IMPLEMENTATION
# ------------------------------------------------------------

class Solution:
    def minDays(self, bloomDay: list[int], m: int, k: int) -> int:

        if m * k > len(bloomDay):
            return -1

        def canMake(day: int) -> bool:
            consecutive = bouquets = 0

            for bloom in bloomDay:
                if bloom <= day:
                    consecutive += 1

                    if consecutive == k:
                        bouquets += 1
                        consecutive = 0  # Prevent flower reuse.

                        if bouquets == m:
                            return True
                else:
                    # An unbloomed flower breaks adjacency.
                    consecutive = 0

            return False

        left, right = min(bloomDay), max(bloomDay)

        while left <= right:
            mid = (left + right) // 2

            if canMake(mid):
                right = mid - 1
            else:
                left = mid + 1

        return left