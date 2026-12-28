# ============================================================
# 875. Koko Eating Bananas
# Difficulty: Medium
# Pattern: Binary Search on Answer | Minimum Feasible Value
# ============================================================


# ------------------------------------------------------------
# 1. BRUTE FORCE APPROACH
# ------------------------------------------------------------
#
# Approach:
# 1. Start with the minimum possible eating speed of 1.
# 2. Try every eating speed up to max(piles).
# 3. Calculate the total hours required at each speed
#    using ceiling division.
# 4. If the total hours are less than or equal to h,
#    return the current speed.
# 5. Otherwise, increase the speed and repeat.
#
# Example:
#
# piles = [3, 6, 7, 11]
# h = 8
#
# Speed 1 -> 27 hours -> Impossible
# Speed 2 -> 15 hours -> Impossible
# Speed 3 -> 10 hours -> Impossible
# Speed 4 ->  8 hours -> Possible
#
# Output = 4
#
# Time Complexity: O(n * M)
# Space Complexity: O(1)
#
# Where:
# n = Number of piles
# M = Maximum pile size
#
# Bottleneck:
# We check every possible eating speed individually.
# The maximum pile size can be as large as 10^9,
# making linear search inefficient.


# ------------------------------------------------------------
# 2. OPTIMAL APPROACH - BINARY SEARCH ON ANSWER
# ------------------------------------------------------------
#
# Intuition:
# Although the input array is unsorted, the feasibility
# of possible eating speeds follows a monotonic pattern.
#
# If Koko can finish eating at a particular speed,
# she can also finish at every higher speed.
#
# Example:
#
# piles = [3, 6, 7, 11]
# h = 8
#
# Speed    = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11]
# Possible = [F, F, F, T, T, T, T, T, T, T,  T]
#                      ^
#                  First True
#
# Our objective is to find the first feasible speed.
#
# This is similar to finding the first occurrence
# in a sorted array.
#
# ------------------------------------------------------------
# STEP 1 - IDENTIFY THE SEARCH SPACE
# ------------------------------------------------------------
#
# Minimum Speed:
# left = 1
#
# Maximum Required Speed:
# right = max(piles)
#
# Why start with 1?
# - Koko must eat at least one banana per hour.
# - A speed of zero is invalid.
#
# Why use max(piles)?
# - At this speed, every pile takes exactly one hour.
# - Increasing the speed further cannot reduce the
#   time required for an individual pile below one hour.
# - The problem guarantees h >= len(piles).
#
# ------------------------------------------------------------
# STEP 2 - CREATE A FEASIBILITY FUNCTION
# ------------------------------------------------------------
#
# The helper function determines whether Koko can finish
# all piles within h hours at a given eating speed.
#
# Important Formula:
#
# Hours Required = ceil(pile / speed)
#
# Method 1 - Using math.ceil()
#
# hours += math.ceil(pile / speed)
#
# Method 2 - Using Integer Division and Modulo
#
# hours += pile // speed
#
# if pile % speed != 0:
#     hours += 1
#
# Method 3 - Using Integer Ceiling Division
#
# hours += (pile + speed - 1) // speed
#
# Example:
#
# pile = 11
# speed = 4
#
# Normal Division:
# 11 / 4 = 2.75
#
# Ceiling Division:
# ceil(11 / 4) = 3
#
# Integer Formula:
# (11 + 4 - 1) // 4
# = 14 // 4
# = 3
#
# Why use ceiling division?
#
# Hour 1 -> Eat 4 bananas
# Hour 2 -> Eat 4 bananas
# Hour 3 -> Eat remaining 3 bananas
#
# Total Hours = 3
#
# Even a partially consumed final hour counts as
# one complete hour.
#
# Why calculate hours separately for every pile?
#
# Koko cannot start another pile during the same hour,
# even if she finishes the current pile early.
#
# Example:
#
# piles = [3, 3]
# speed = 6
#
# Incorrect:
# ceil((3 + 3) / 6) = 1
#
# Correct:
# ceil(3 / 6) + ceil(3 / 6) = 2
#
# Early Termination:
#
# If hours > h, immediately return False.
# Processing additional piles can only increase
# the total number of hours.
#
# ------------------------------------------------------------
# STEP 3 - PERFORM BINARY SEARCH
# ------------------------------------------------------------
#
# Approach:
# 1. Initialize left = 1 and right = max(piles).
# 2. Calculate the middle eating speed.
# 3. Check whether Koko can finish at that speed.
# 4. If feasible, search for a smaller valid speed.
# 5. Otherwise, increase the speed and search again.
#
# Important Conditions:
#
# If canFinish(mid) is True:
#     right = mid - 1
#
# If canFinish(mid) is False:
#     left = mid + 1
#
# Return left.
#
# ------------------------------------------------------------
# IMPORTANT OBSERVATIONS
# ------------------------------------------------------------
#
# Why can't we immediately return when hours == h?
#
# piles = [3, 6, 7, 11]
# h = 8
#
# Speed 5 -> 8 hours
# Speed 4 -> 8 hours
#
# Both speeds are valid, but we need the minimum speed.
# Therefore, we must continue searching towards the left.
#
#
# Why return left after the loop?
#
# During binary search:
#
# All speeds below left are known to be infeasible.
# All speeds above right are known to be feasible
# within the original search space.
#
# When the loop terminates:
#
# left = right + 1
#
# left points to the first feasible eating speed.
# right points to the last infeasible speed,
# or zero if every positive speed is feasible.
#
#
# Why does binary search work on an unsorted array?
#
# We perform binary search on possible eating speeds.
# Increasing the speed never increases the required hours.
#
# This creates a monotonic feasibility condition.
#
#
# Time Complexity:
#
# Finding max(piles)       -> O(n)
# Binary Search            -> O(log M) iterations
# Feasibility Check        -> O(n) per iteration
#
# Total Time Complexity    -> O(n * log M) for M >= 2
# Including M = 1         -> O(n * log(M + 1))
#
# Space Complexity: O(1)
#
# No additional arrays or recursive calls are required.


# ------------------------------------------------------------
# 3. DRY RUN
# ------------------------------------------------------------
#
# Input:
#
# piles = [3, 6, 7, 11]
# h = 8
#
# Initial:
# left = 1
# right = 11
#
# -------------------------------------------------------------
# Left | Right | Mid | Hours Per Pile | Total | Action
# -------------------------------------------------------------
#  1   |  11   |  6  | [1,1,2,2]     |   6   | right = 5
#  1   |   5   |  3  | [1,2,3,4]     |  10   | left = 4
#  4   |   5   |  4  | [1,2,2,3]     |   8   | right = 3
# -------------------------------------------------------------
#
# Iteration 1:
#
# left = 1
# right = 11
#
# mid = (1 + 11) // 2 = 6
#
# Eating Speed = 6
#
# Pile 3  -> ceil(3 / 6)  = 1
# Pile 6  -> ceil(6 / 6)  = 1
# Pile 7  -> ceil(7 / 6)  = 2
# Pile 11 -> ceil(11 / 6) = 2
#
# Total Hours = 1 + 1 + 2 + 2 = 6
#
# 6 <= 8 -> Possible
#
# Try a smaller eating speed.
# right = mid - 1 = 5
#
#
# Iteration 2:
#
# left = 1
# right = 5
#
# mid = (1 + 5) // 2 = 3
#
# Eating Speed = 3
#
# Pile 3  -> ceil(3 / 3)  = 1
# Pile 6  -> ceil(6 / 3)  = 2
# Pile 7  -> ceil(7 / 3)  = 3
# Pile 11 -> ceil(11 / 3) = 4
#
# Total Hours = 1 + 2 + 3 + 4 = 10
#
# 10 > 8 -> Impossible
#
# Increase the eating speed.
# left = mid + 1 = 4
#
#
# Iteration 3:
#
# left = 4
# right = 5
#
# mid = (4 + 5) // 2 = 4
#
# Eating Speed = 4
#
# Pile 3  -> ceil(3 / 4)  = 1
# Pile 6  -> ceil(6 / 4)  = 2
# Pile 7  -> ceil(7 / 4)  = 2
# Pile 11 -> ceil(11 / 4) = 3
#
# Total Hours = 1 + 2 + 2 + 3 = 8
#
# 8 <= 8 -> Possible
#
# Try a smaller eating speed.
# right = mid - 1 = 3
#
# left = 4
# right = 3
#
# left > right, terminate the loop.
#
# Return left = 4
#
# Final Output = 4


# ------------------------------------------------------------
# 4. EDGE CASES
# ------------------------------------------------------------
#
# Single pile:
# piles = [10], h = 5
# Output = 2
#
# Single pile and single hour:
# piles = [10], h = 1
# Output = 10
#
# Hours equal to the number of piles:
# piles = [30, 11, 23, 4, 20], h = 5
# Output = 30
#
# More hours available:
# piles = [30, 11, 23, 4, 20], h = 6
# Output = 23
#
# All piles contain one banana:
# piles = [1, 1, 1, 1], h = 4
# Output = 1
#
# All piles have equal sizes:
# piles = [5, 5, 5], h = 6
# Output = 3
#
# Enough hours to eat one banana per hour:
# piles = [3, 6, 7, 11], h = 27
# Output = 1
#
# Large pile:
# piles = [1000000000], h = 2
# Output = 500000000


# ------------------------------------------------------------
# 5. KEY TAKEAWAYS
# ------------------------------------------------------------
#
# Pattern Recognition:
# - Minimum possible speed.
# - Minimum capacity.
# - Minimum number of days.
# - Minimize the maximum.
# - A candidate answer can be checked for feasibility.
# - Increasing the answer preserves feasibility.
#
# Important Formulas:
#
# Ceiling Division:
# ceil(a / b) = (a + b - 1) // b
#
# Search Boundaries:
# left = 1
# right = max(piles)
#
# Feasibility:
# Total Hours <= h
#
# Binary Search on Answer:
#
# Minimum Valid Answer:
# [False, False, False, True, True, True]
#                       ^
#                   First True
#
# Maximum Valid Answer:
# [True, True, True, False, False, False]
#               ^
#           Last True
#
# Inclusive Binary Search Template:
#
# Find Minimum Valid Answer:
# Possible   -> right = mid - 1
# Impossible -> left = mid + 1
# Return left
#
# Find Maximum Valid Answer:
# Possible   -> left = mid + 1
# Impossible -> right = mid - 1
# Return right
#
# Common Mistakes:
# - Assuming the input array must be sorted.
# - Initializing left with zero.
# - Using normal floor division without handling remainders.
# - Calculating ceiling division on the total bananas.
# - Returning immediately when hours == h.
# - Forgetting to reset hours for every candidate speed.
# - Mixing different binary search boundary templates.
# - Returning mid instead of the correct final boundary.
#
# Memory Trick:
#
# Search for Minimum -> First True
# Search for Maximum -> Last True
#
# Minimum Valid Answer:
# Possible   -> Try Smaller
# Impossible -> Try Larger
#
# Binary Search on Answer:
# Identify Range -> Check Feasibility -> Eliminate Half


# ------------------------------------------------------------
# 6. OPTIMAL IMPLEMENTATION
# ------------------------------------------------------------

class Solution:
    def minEatingSpeed(self, piles: list[int], h: int) -> int:

        def canFinish(speed: int) -> bool:
            hours = 0

            for pile in piles:
                # Ceiling division for each individual pile.
                hours += (pile + speed - 1) // speed

                if hours > h:
                    return False

            return True

        left, right = 1, max(piles)

        while left <= right:
            mid = (left + right) // 2

            if canFinish(mid):
                # Current speed works, try a smaller speed.
                right = mid - 1
            else:
                left = mid + 1

        return left