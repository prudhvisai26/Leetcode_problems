# ============================================================
# 153. Find Minimum in Rotated Sorted Array
# Difficulty: Medium
# Pattern: Modified Binary Search | Finding Rotation Point
# ============================================================


# ------------------------------------------------------------
# 1. BRUTE FORCE APPROACH
# ------------------------------------------------------------
#
# Approach:
# 1. Initialize the minimum with the first element.
# 2. Traverse the entire array.
# 3. Compare each element with the current minimum.
# 4. Update the minimum whenever a smaller element is found.
# 5. Return the minimum element.
#
# Alternatively, use Python's built-in min(nums).
#
# Time Complexity: O(n)
# Space Complexity: O(1)
#
# Bottleneck:
# We traverse the entire array without utilizing its
# rotated sorted property.
# The problem specifically requires O(log n) time.


# ------------------------------------------------------------
# 2. OPTIMAL APPROACH - MODIFIED BINARY SEARCH
# ------------------------------------------------------------
#
# Intuition:
# A rotated sorted array containing unique elements
# has at most one point where the ascending order breaks.
#
# The minimum element represents the rotation point.
#
# By comparing the middle element with the rightmost
# element, we can determine which portion contains
# the minimum element.
#
# Approach:
# 1. Initialize left = 0 and right = n - 1.
# 2. Calculate the middle index while left < right.
# 3. If nums[mid] < nums[right], the minimum exists
#    at mid or somewhere to its left.
# 4. Otherwise, the minimum exists strictly after mid.
# 5. When both pointers converge, return nums[left].
#
# Important Formula:
#
# mid = left + (right - left) // 2
#
# ------------------------------------------------------------
# CASE 1 - nums[mid] < nums[right]
# ------------------------------------------------------------
#
# Example:
# nums = [5, 6, 1, 2, 3, 4]
#
# nums[mid]   = 1
# nums[right] = 4
#
# The portion from mid to right is sorted.
# The minimum could be mid itself or somewhere to its left.
#
# Therefore:
# right = mid
#
# ------------------------------------------------------------
# CASE 2 - nums[mid] > nums[right]
# ------------------------------------------------------------
#
# Example:
# nums = [4, 5, 6, 7, 0, 1, 2]
#
# nums[mid]   = 7
# nums[right] = 2
#
# The rotation point exists strictly after mid.
# The middle element cannot be the minimum.
#
# Therefore:
# left = mid + 1
#
# ------------------------------------------------------------
# IMPORTANT OBSERVATIONS
# ------------------------------------------------------------
#
# Why use right = mid instead of right = mid - 1?
#
# The middle element itself could be the minimum.
#
# nums = [5, 6, 1, 2, 3, 4]
#
# mid = 2
# nums[mid] = 1
#
# Using right = mid - 1 would eliminate the correct answer.
#
#
# Why use left = mid + 1?
#
# If nums[mid] > nums[right], a smaller element already
# exists towards the right.
#
# Therefore, mid cannot be the minimum.
#
#
# Why use while left < right?
#
# When left == right, only one candidate remains.
# That candidate must be the minimum.
#
# Using left <= right with this implementation would
# incorrectly move left beyond the final candidate.
#
#
# Why return nums[left]?
#
# When the loop terminates:
#
# left == right
#
# Both pointers represent the minimum element's index.
#
#
# Why compare with nums[right]?
#
# Comparing mid with the right boundary directly tells
# us whether the rotation point exists after mid or
# whether mid can remain a candidate.
#
#
# Why does this work without handling equality?
#
# All elements are unique.
# Since left < right, mid is always strictly less than
# right as an index.
#
# Therefore, nums[mid] cannot equal nums[right].
#
#
# Time Complexity: O(log n)
#
# Every iteration eliminates approximately half
# of the remaining search space.
#
# Space Complexity: O(1)
#
# Only a constant number of variables are maintained.


# ------------------------------------------------------------
# 3. DRY RUN
# ------------------------------------------------------------
#
# EXAMPLE 1 - ROTATED SORTED ARRAY
#
# nums  = [4, 5, 6, 7, 0, 1, 2]
# index = [0, 1, 2, 3, 4, 5, 6]
#
# Initial:
# left = 0
# right = 6
#
# ------------------------------------------------------------
# Left | Right | Mid | nums[mid] | nums[right] | Action
# ------------------------------------------------------------
#  0   |   6   |  3  |     7     |      2      | left = 4
#  4   |   6   |  5  |     1     |      2      | right = 5
#  4   |   5   |  4  |     0     |      1      | right = 4
# ------------------------------------------------------------
#
# Iteration 1:
#
# mid = (0 + 6) // 2 = 3
#
# nums[mid] = 7
# nums[right] = 2
#
# 7 > 2
#
# Minimum exists strictly after mid.
# left = mid + 1 = 4
#
# Remaining search space = [0, 1, 2]
#
#
# Iteration 2:
#
# mid = (4 + 6) // 2 = 5
#
# nums[mid] = 1
# nums[right] = 2
#
# 1 < 2
#
# Minimum exists at mid or before mid.
# right = mid = 5
#
# Remaining search space = [0, 1]
#
#
# Iteration 3:
#
# mid = (4 + 5) // 2 = 4
#
# nums[mid] = 0
# nums[right] = 1
#
# 0 < 1
#
# right = mid = 4
#
# Remaining search space = [0]
#
# left == right == 4
#
# Return nums[4] = 0
#
# Final Output = 0
#
#
# ------------------------------------------------------------
# EXAMPLE 2 - ALREADY SORTED ARRAY
# ------------------------------------------------------------
#
# nums = [11, 13, 15, 17]
#
# ------------------------------------------------------------
# Left | Right | Mid | nums[mid] | nums[right] | Action
# ------------------------------------------------------------
#  0   |   3   |  1  |    13     |     17      | right = 1
#  0   |   1   |  0  |    11     |     13      | right = 0
# ------------------------------------------------------------
#
# left == right == 0
#
# Return nums[0] = 11
#
# Final Output = 11
#
#
# ------------------------------------------------------------
# EXAMPLE 3 - TWO ELEMENTS
# ------------------------------------------------------------
#
# nums = [2, 1]
#
# left = 0
# right = 1
# mid = 0
#
# nums[mid] = 2
# nums[right] = 1
#
# 2 > 1
#
# left = mid + 1 = 1
#
# left == right == 1
#
# Final Output = 1


# ------------------------------------------------------------
# 4. EDGE CASES
# ------------------------------------------------------------
#
# Single element:
# nums = [5]
# Output = 5
#
# Two elements rotated:
# nums = [2, 1]
# Output = 1
#
# Two elements sorted:
# nums = [1, 2]
# Output = 1
#
# Already sorted array:
# nums = [1, 2, 3, 4, 5]
# Output = 1
#
# Minimum at the last index:
# nums = [2, 3, 4, 5, 1]
# Output = 1
#
# Minimum at the second index:
# nums = [5, 1, 2, 3, 4]
# Output = 1
#
# Minimum at the middle index:
# nums = [4, 5, 1, 2, 3]
# Output = 1
#
# Negative numbers:
# nums = [2, 4, 6, -5, -3, -1]
# Output = -5


# ------------------------------------------------------------
# 5. KEY TAKEAWAYS
# ------------------------------------------------------------
#
# Pattern Recognition:
# - Rotated sorted array.
# - Finding the minimum element.
# - Finding the rotation point.
# - Finding the index of the smallest element.
# - Counting right rotations modulo n.
# - O(log n) time complexity requirement.
#
# Important Formulas:
#
# nums[mid] < nums[right]:
#     right = mid
#
# nums[mid] > nums[right]:
#     left = mid + 1
#
# Minimum Element = nums[left]
# Minimum Index   = left
#
# Number of Right Rotations modulo n = left
#
# Number of Left Rotations modulo n = (n - left) % n
#
# Optional Early Exit:
#
# If nums[left] <= nums[right], the current search
# interval is already sorted and nums[left] is the minimum.
#
# Difference Between LC 33 and LC 153:
#
# LC 33 - Search in Rotated Sorted Array:
# Loop Condition = left <= right
# Search Left    = right = mid - 1
# Search Right   = left = mid + 1
# Return         = Target index or -1
#
# LC 153 - Find Minimum in Rotated Sorted Array:
# Loop Condition = left < right
# Search Left    = right = mid
# Search Right   = left = mid + 1
# Return         = nums[left]
#
# Common Mistakes:
# - Using right = mid - 1 and eliminating the minimum.
# - Using left <= right with this convergence template.
# - Using left = mid and causing an infinite loop.
# - Comparing only with the left boundary without
#   accounting for already sorted intervals.
# - Returning the index instead of the minimum value.
# - Applying the same logic blindly when duplicates exist.
#
# Memory Trick:
#
# Mid > Right -> Minimum After Mid
# Mid < Right -> Minimum At Mid or Before
#
# Mid Can Be Answer    -> Keep Mid
# Mid Cannot Be Answer -> Discard Mid
#
# Both Pointers Meet -> Answer Found


# ------------------------------------------------------------
# 6. OPTIMAL IMPLEMENTATION
# ------------------------------------------------------------

class Solution:
    def findMin(self, nums: list[int]) -> int:
        left, right = 0, len(nums) - 1

        while left < right:
            mid = left + (right - left) // 2

            if nums[mid] < nums[right]:
                # Mid itself could be the minimum.
                right = mid
            else:
                # Rotation point lies strictly after mid.
                left = mid + 1

        return nums[left]