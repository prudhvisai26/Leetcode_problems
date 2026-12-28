# ============================================================
# 3964. Minimum Lights to Illuminate a Road
# Difficulty: Medium
# Pattern: Difference Array | Prefix Sum | Greedy
# Related Problems:
# 1094. Car Pooling
# 875. Koko Eating Bananas
# 1482. Minimum Number of Days to Make m Bouquets
# ============================================================


# ------------------------------------------------------------
# 1. BRUTE FORCE APPROACH
# ------------------------------------------------------------
#
# Approach:
# 1. Initialize a coverage array of size n with zeros.
# 2. Traverse every working bulb and calculate its left
#    and right illumination boundaries.
# 3. Traverse every position within those boundaries
#    and mark it as illuminated.
# 4. Traverse the coverage array and count consecutive
#    unilluminated positions.
# 5. Calculate the minimum additional bulbs required
#    for each group using ceiling division by 3.
#
# Example:
#
# lights = [0, 2, 0, 0, 2, 0, 0]
#
# Initial Coverage:
# [0, 0, 0, 0, 0, 0, 0]
#
# Bulb at index 1 with radius 2:
# Illuminates indices [0, 3]
#
# [1, 1, 1, 1, 0, 0, 0]
#
# Bulb at index 4 with radius 2:
# Illuminates indices [2, 6]
#
# [1, 1, 2, 2, 1, 1, 1]
#
# Every position is illuminated.
#
# Output = 0
#
# Time Complexity: O(n²)
# Space Complexity: O(n)
#
# Bottleneck:
# Every working bulb can potentially illuminate O(n)
# positions.
#
# If there are n working bulbs, updating each individual
# position can require O(n²) operations.


# ------------------------------------------------------------
# 2. OPTIMAL APPROACH - DIFFERENCE ARRAY + PREFIX SUM + GREEDY
# ------------------------------------------------------------
#
# Intuition:
# A single working bulb affects an entire range of indices.
#
# Whenever we encounter multiple range updates followed
# by a requirement to determine the final value at every
# position, we can use a Difference Array and Prefix Sum.
#
# We divide the solution into three phases.
#
# Phase 1 -> Difference Array
# Record where illumination starts and stops.
#
# Phase 2 -> Prefix Sum
# Calculate the actual illumination coverage.
#
# Phase 3 -> Greedy
# Calculate the minimum additional bulbs required for
# each consecutive group of dark positions.
#
# ------------------------------------------------------------
# PHASE 1 - BUILD THE DIFFERENCE ARRAY
# ------------------------------------------------------------
#
# Initialize a difference array of size n + 1 with zeros.
#
# Traverse every position in the lights array.
#
# If lights[i] == 0:
#     Skip the current position.
#
# Otherwise, calculate the illumination boundaries.
#
# Important Formulas:
#
# left = max(0, i - lights[i])
#
# right = min(n - 1, i + lights[i])
#
# Since both boundaries are inclusive:
#
# diff[left] += 1
# diff[right + 1] -= 1
#
# Example:
#
# lights = [0, 0, 0, 2, 0]
#
# i = 3
# radius = 2
#
# left = max(0, 3 - 2) = 1
# right = min(4, 3 + 2) = 4
#
# diff[1] += 1
# diff[5] -= 1
#
# Difference Array:
# [0, 1, 0, 0, 0, -1]
#
# ------------------------------------------------------------
# PHASE 2 - CALCULATE PREFIX SUM
# ------------------------------------------------------------
#
# Initialize coverage = 0.
#
# Traverse the first n positions of the difference array.
#
# coverage += diff[i]
#
# If coverage > 0:
#     The current position is illuminated.
#
# If coverage == 0:
#     The current position is dark.
#
# Example:
#
# Difference Array:
# [0, 1, 0, 0, 0, -1]
#
# Running Prefix Sum for road positions:
# [0, 1, 1, 1, 1]
#
# Only index 0 requires additional illumination.
#
# ------------------------------------------------------------
# PHASE 3 - GREEDY + CONSECUTIVE COUNTING
# ------------------------------------------------------------
#
# Every newly installed bulb has a fixed radius of 1.
#
# A new bulb installed at position i illuminates:
#
# [i - 1, i, i + 1]
#
# Therefore, one additional bulb can illuminate at most
# three consecutive positions.
#
# Maintain a variable darkCount to track consecutive
# unilluminated positions.
#
# If coverage == 0:
#     Increment darkCount.
#
# Otherwise:
#     Calculate the additional bulbs required.
#     Add them to the answer.
#     Reset darkCount to zero.
#
# After completing the traversal, process any remaining
# dark positions at the end of the road.
#
# ------------------------------------------------------------
# IMPORTANT CEILING DIVISION FORMULA
# ------------------------------------------------------------
#
# Minimum Bulbs = ceil(darkCount / 3)
#
# Integer Ceiling Division:
#
# ceil(a / b) = (a + b - 1) // b
#
# Therefore:
#
# requiredBulbs = (darkCount + 2) // 3
#
# ------------------------------------------------------------
# Dark Positions | Calculation      | Required Bulbs
# ------------------------------------------------------------
#       0        | (0 + 2) // 3     |       0
#       1        | (1 + 2) // 3     |       1
#       2        | (2 + 2) // 3     |       1
#       3        | (3 + 2) // 3     |       1
#       4        | (4 + 2) // 3     |       2
#       5        | (5 + 2) // 3     |       2
#       6        | (6 + 2) // 3     |       2
#       7        | (7 + 2) // 3     |       3
#       8        | (8 + 2) // 3     |       3
#       9        | (9 + 2) // 3     |       3
# ------------------------------------------------------------
#
# ------------------------------------------------------------
# IMPORTANT OBSERVATIONS
# ------------------------------------------------------------
#
# How do we identify the Difference Array pattern?
#
# - Each bulb affects multiple consecutive positions.
# - Multiple illumination ranges can overlap.
# - We need the final coverage at every position.
# - Updating individual positions repeatedly is expensive.
#
# These are strong indicators of a Difference Array.
#
#
# Why initialize the difference array with size n + 1?
#
# The right boundary can be n - 1.
#
# Since we update diff[right + 1], we may access index n.
# The additional position prevents an index error.
#
#
# Why increment diff[left]?
#
# The bulb starts contributing illumination from
# the left boundary.
#
#
# Why decrement diff[right + 1]?
#
# The right boundary is inclusive.
# The bulb stops contributing illumination immediately
# after the right boundary.
#
#
# Why skip lights[i] == 0?
#
# A zero indicates that there is no working bulb.
# Treating it as a bulb with radius zero would incorrectly
# mark that position as illuminated.
#
#
# Why use max(0, left) and min(n - 1, right)?
#
# A bulb's illumination range may extend beyond the road.
# Clamping ensures we only update valid road positions.
#
#
# Why do we need Prefix Sum?
#
# The difference array stores only changes in illumination.
# Prefix Sum accumulates those changes to recover the
# actual number of bulbs illuminating each position.
#
#
# Why check coverage == 0 instead of lights[i] == 0?
#
# A position without a working bulb may still receive
# illumination from a neighboring bulb.
#
# Example:
#
# lights = [0, 1, 0]
#
# Coverage = [1, 1, 1]
#
# Although indices 0 and 2 contain no working bulbs,
# both positions are already illuminated.
#
#
# Why divide consecutive dark positions by 3?
#
# Every newly installed bulb has radius 1.
# It can illuminate at most three consecutive positions.
#
# Example:
#
# Dark Positions = 5
#
# First bulb  -> Covers 3 positions
# Second bulb -> Covers remaining 2 positions
#
# Minimum Bulbs = ceil(5 / 3) = 2
#
#
# Why use ceiling division instead of floor division?
#
# Even one remaining dark position requires an
# additional bulb.
#
# Example:
#
# 5 // 3 = 1       -> Incorrect
# (5 + 2) // 3 = 2 -> Correct
#
#
# Why process consecutive dark groups separately?
#
# Existing working bulbs have a positive radius.
#
# Any illuminated region separating two dark groups
# contains at least three consecutive illuminated positions.
#
# A newly installed bulb covers at most three positions,
# so it cannot illuminate dark positions on both sides
# of such a separating region.
#
# Therefore, each dark group can be processed independently.
#
#
# Why can't we count all dark positions together?
#
# Example:
#
# lights   = [0, 0, 1, 0, 0]
# coverage = [0, 1, 1, 1, 0]
#
# Total Dark Positions = 2
#
# Incorrect:
# ceil(2 / 3) = 1
#
# Correct:
# First dark group  -> ceil(1 / 3) = 1
# Second dark group -> ceil(1 / 3) = 1
#
# Total Bulbs = 2
#
# One bulb cannot illuminate both endpoints.
#
#
# Why reset darkCount to zero?
#
# An illuminated position ends the current group
# of consecutive dark positions.
#
# The next dark group must be counted independently.
#
#
# Why process darkCount again after the loop?
#
# The road may end with unilluminated positions.
#
# Example:
#
# coverage = [1, 1, 1, 0, 0, 0, 0]
#
# The final four positions are dark.
# No illuminated position occurs afterward to trigger
# the calculation inside the loop.
#
# Therefore, we must explicitly process the final group.
#
#
# Why is the greedy approach optimal?
#
# A group containing L dark positions requires at least
# ceil(L / 3) bulbs because each bulb covers at most
# three positions.
#
# We can achieve this lower bound by covering consecutive
# groups of three positions and using one final bulb
# for any remaining one or two positions.
#
# Therefore, ceil(L / 3) is the minimum possible answer
# for each independent dark group.
#
#
# Time Complexity:
#
# Initialize Difference Array -> O(n)
# Build Difference Array      -> O(n)
# Calculate Prefix Sum        -> O(n)
# Count Dark Groups           -> O(n)
#
# These operations are performed in linear passes.
#
# Total Time Complexity = O(n)
#
# Space Complexity: O(n)
#
# The difference array requires n + 1 positions.
# All other variables require constant space.


# ------------------------------------------------------------
# 3. DRY RUN
# ------------------------------------------------------------
#
# EXAMPLE 1 - NO WORKING BULBS
#
# lights = [0, 0, 0, 0]
#
# n = 4
#
# Initial:
# diff = [0, 0, 0, 0, 0]
# coverage = 0
# darkCount = 0
# ans = 0
#
# PHASE 1:
#
# Every position contains zero.
# No range updates are performed.
#
# diff = [0, 0, 0, 0, 0]
#
# PHASE 2 AND PHASE 3:
#
# ------------------------------------------------------------
# Index | diff[i] | Coverage | DarkCount | Answer
# ------------------------------------------------------------
#   0   |    0    |    0     |     1     |   0
#   1   |    0    |    0     |     2     |   0
#   2   |    0    |    0     |     3     |   0
#   3   |    0    |    0     |     4     |   0
# ------------------------------------------------------------
#
# After traversal:
#
# darkCount = 4
#
# ans += (4 + 2) // 3
# ans += 2
#
# One optimal placement:
#
# Install bulb at index 1 -> Covers [0, 1, 2]
# Install bulb at index 3 -> Covers [2, 3]
#
# Final Output = 2
#
#
# ------------------------------------------------------------
# EXAMPLE 2 - SINGLE EXISTING BULB
# ------------------------------------------------------------
#
# lights = [0, 0, 0, 2, 0]
#
# n = 5
#
# Initial:
# diff = [0, 0, 0, 0, 0, 0]
#
# PHASE 1 - BUILD DIFFERENCE ARRAY
#
# Working bulb at index 3:
#
# radius = 2
#
# left = max(0, 3 - 2) = 1
# right = min(4, 3 + 2) = 4
#
# diff[1] += 1
# diff[5] -= 1
#
# Updated Difference Array:
# [0, 1, 0, 0, 0, -1]
#
# PHASE 2 AND PHASE 3:
#
# ------------------------------------------------------------
# Index | diff[i] | Coverage | DarkCount | Answer
# ------------------------------------------------------------
#   0   |    0    |    0     |     1     |   0
#   1   |    1    |    1     |     0     |   1
#   2   |    0    |    1     |     0     |   1
#   3   |    0    |    1     |     0     |   1
#   4   |    0    |    1     |     0     |   1
# ------------------------------------------------------------
#
# At index 1:
#
# Previous darkCount = 1
#
# ans += (1 + 2) // 3
# ans += 1
#
# Reset darkCount = 0
#
# Final Coverage = [0, 1, 1, 1, 1]
#
# Only index 0 needs additional illumination.
#
# Final Output = 1
#
#
# ------------------------------------------------------------
# EXAMPLE 3 - MULTIPLE EXISTING BULBS
# ------------------------------------------------------------
#
# lights = [0, 1, 0, 0, 0, 0, 0, 1, 0]
#
# n = 9
#
# Initial:
# diff = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
#
# PHASE 1 - BUILD DIFFERENCE ARRAY
#
# Bulb at index 1:
#
# left = max(0, 1 - 1) = 0
# right = min(8, 1 + 1) = 2
#
# diff[0] += 1
# diff[3] -= 1
#
# diff = [1, 0, 0, -1, 0, 0, 0, 0, 0, 0]
#
#
# Bulb at index 7:
#
# left = max(0, 7 - 1) = 6
# right = min(8, 7 + 1) = 8
#
# diff[6] += 1
# diff[9] -= 1
#
# diff = [1, 0, 0, -1, 0, 0, 1, 0, 0, -1]
#
# PHASE 2 AND PHASE 3:
#
# ------------------------------------------------------------
# Index | diff[i] | Coverage | DarkCount | Answer
# ------------------------------------------------------------
#   0   |    1    |    1     |     0     |   0
#   1   |    0    |    1     |     0     |   0
#   2   |    0    |    1     |     0     |   0
#   3   |   -1    |    0     |     1     |   0
#   4   |    0    |    0     |     2     |   0
#   5   |    0    |    0     |     3     |   0
#   6   |    1    |    1     |     0     |   1
#   7   |    0    |    1     |     0     |   1
#   8   |    0    |    1     |     0     |   1
# ------------------------------------------------------------
#
# Final Coverage:
#
# [1, 1, 1, 0, 0, 0, 1, 1, 1]
#
# Dark positions = [3, 4, 5]
#
# Required Bulbs = (3 + 2) // 3 = 1
#
# Install one additional bulb at index 4.
#
# Final Output = 1
#
#
# ------------------------------------------------------------
# EXAMPLE 4 - OVERLAPPING ILLUMINATION RANGES
# ------------------------------------------------------------
#
# lights = [0, 2, 0, 0, 2, 0, 0]
#
# Bulb at index 1 -> Range [0, 3]
# Bulb at index 4 -> Range [2, 6]
#
# Difference Array:
#
# [1, 0, 1, 0, -1, 0, 0, -1]
#
# ------------------------------------------------------------
# Index | diff[i] | Coverage | Status
# ------------------------------------------------------------
#   0   |    1    |    1     | Illuminated
#   1   |    0    |    1     | Illuminated
#   2   |    1    |    2     | Illuminated
#   3   |    0    |    2     | Illuminated
#   4   |   -1    |    1     | Illuminated
#   5   |    0    |    1     | Illuminated
#   6   |    0    |    1     | Illuminated
# ------------------------------------------------------------
#
# Every position is already illuminated.
#
# Final Output = 0


# ------------------------------------------------------------
# 4. EDGE CASES
# ------------------------------------------------------------
#
# Single dark position:
# lights = [0]
# Output = 1
#
# Single working bulb:
# lights = [1]
# Output = 0
#
# Two dark positions:
# lights = [0, 0]
# Output = 1
#
# Three dark positions:
# lights = [0, 0, 0]
# Output = 1
#
# Four dark positions:
# lights = [0, 0, 0, 0]
# Output = 2
#
# All working bulbs:
# lights = [1, 1, 1, 1, 1]
# Output = 0
#
# One bulb illuminates the entire road:
# lights = [0, 0, 5, 0, 0]
# Output = 0
#
# Dark positions at the beginning:
# lights = [0, 0, 0, 1, 0]
# Output = 1
#
# Dark positions at the end:
# lights = [0, 1, 0, 0, 0, 0, 0]
# Output = 2
#
# Multiple independent dark groups:
# lights = [0, 0, 1, 0, 0]
# Output = 2
#
# Overlapping illumination ranges:
# lights = [0, 2, 0, 0, 2, 0, 0]
# Output = 0
#
# Working bulb at the first position:
# lights = [1, 0, 0, 0, 0]
# Output = 1
#
# Working bulb at the last position:
# lights = [0, 0, 0, 0, 1]
# Output = 1


# ------------------------------------------------------------
# 5. KEY TAKEAWAYS
# ------------------------------------------------------------
#
# Pattern Recognition:
# - Multiple overlapping range updates.
# - One element affects several neighboring indices.
# - Determine coverage at every position.
# - Count consecutive uncovered positions.
# - Minimize additional resources.
#
# Important Formulas:
#
# Left Illumination Boundary:
# left = max(0, i - lights[i])
#
# Right Illumination Boundary:
# right = min(n - 1, i + lights[i])
#
# Inclusive Range Update:
# diff[left] += 1
# diff[right + 1] -= 1
#
# Prefix Sum:
# coverage += diff[i]
#
# Illuminated Position:
# coverage > 0
#
# Dark Position:
# coverage == 0
#
# Ceiling Division:
# ceil(a / b) = (a + b - 1) // b
#
# Additional Bulbs:
# (darkCount + 2) // 3
#
# General Formula:
#
# For a single consecutive dark group of length L
# and an additional bulb with radius r:
#
# Maximum Coverage = 2 * r + 1
#
# Required Bulbs = ceil(L / (2 * r + 1))
#
# Processing multiple groups independently additionally
# requires that one bulb cannot cover different groups.
#
# ------------------------------------------------------------
# CONNECTION WITH PREVIOUS PROBLEMS
# ------------------------------------------------------------
#
# LC 1094 - Car Pooling:
#
# Range Type = Exclusive End
#
# diff[pickup] += passengers
# diff[drop] -= passengers
#
# Prefix Sum represents active passengers.
#
#
# LC 3964 - Minimum Lights:
#
# Range Type = Inclusive End
#
# diff[left] += 1
# diff[right + 1] -= 1
#
# Prefix Sum represents active illumination.
#
#
# LC 875 - Koko Eating Bananas:
#
# Ceiling Division:
# hours = (pile + speed - 1) // speed
#
# Similar Formula:
# bulbs = (darkCount + 2) // 3
#
#
# LC 1482 - Minimum Days to Make Bouquets:
#
# Count consecutive available flowers.
# Reset when adjacency breaks.
#
# LC 3964:
#
# Count consecutive dark positions.
# Process and reset when illumination is encountered.
#
# ------------------------------------------------------------
# COMMON MISTAKES
# ------------------------------------------------------------
#
# - Updating every position individually.
# - Forgetting to initialize diff with size n + 1.
# - Treating lights[i] == 0 as a working bulb.
# - Forgetting to clamp the illumination boundaries.
# - Using diff[right] instead of diff[right + 1].
# - Checking lights[i] instead of actual coverage.
# - Assuming every position with zero has no illumination.
# - Counting all dark positions together.
# - Using floor division instead of ceiling division.
# - Forgetting to reset darkCount after processing a group.
# - Forgetting to process the final dark group.
# - Traversing the extra sentinel position as part of the road.
#
# ------------------------------------------------------------
# MEMORY TRICKS
# ------------------------------------------------------------
#
# Multiple Range Updates -> Difference Array
#
# Recover Actual Values -> Prefix Sum
#
# Inclusive Range:
# Start at left, stop at right + 1
#
# Exclusive Range:
# Start at left, stop at right
#
# Coverage Equals Zero -> Increment Dark Count
#
# Coverage Greater Than Zero -> Process and Reset
#
# Fixed Radius of 1 -> Maximum Coverage of 3
#
# Remaining Positions -> Ceiling Division
#
# End of Traversal -> Process Remaining Group


# ------------------------------------------------------------
# 6. OPTIMAL IMPLEMENTATION
# ------------------------------------------------------------

class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        diff = [0] * (n + 1)

        # Record inclusive illumination ranges.
        for i, radius in enumerate(lights):
            if radius == 0:
                continue

            left = max(0, i - radius)
            right = min(n - 1, i + radius)

            diff[left] += 1
            diff[right + 1] -= 1

        coverage = 0
        darkCount = 0
        ans = 0

        for i in range(n):
            coverage += diff[i]

            if coverage == 0:
                darkCount += 1
            else:
                # Each additional bulb covers up to 3 positions.
                ans += (darkCount + 2) // 3
                darkCount = 0

        # Handle the final consecutive group of dark positions.
        ans += (darkCount + 2) // 3

        return ans