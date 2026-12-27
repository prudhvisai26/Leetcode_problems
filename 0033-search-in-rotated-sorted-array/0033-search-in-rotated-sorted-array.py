# ============================================================
# 33. Search in Rotated Sorted Array
# Difficulty: Medium
# Pattern: Modified Binary Search | Rotated Sorted Array
# ============================================================


# ------------------------------------------------------------
# 1. BRUTE FORCE APPROACH
# ------------------------------------------------------------
#
# Approach:
# 1. Traverse the array from left to right.
# 2. Compare every element with the target.
# 3. If the current element equals the target,
#    return its index immediately.
# 4. If the target is not found, return -1.
#
# Example:
#
# nums = [4, 5, 6, 7, 0, 1, 2]
# target = 0
#
# Index 0 -> 4 != 0
# Index 1 -> 5 != 0
# Index 2 -> 6 != 0
# Index 3 -> 7 != 0
# Index 4 -> 0 == 0
#
# Output = 4
#
# Time Complexity: O(n)
# Space Complexity: O(1)
#
# Bottleneck:
# We traverse the array linearly without utilizing the
# sorted portions of the rotated array.
# The problem specifically requires O(log n) time.


# ------------------------------------------------------------
# 2. OPTIMAL APPROACH - MODIFIED BINARY SEARCH
# ------------------------------------------------------------
#
# Intuition:
# In a rotated sorted array containing distinct elements,
# at least one half of the current search space is
# guaranteed to be sorted.
#
# We can identify the sorted half and determine whether
# the target belongs to that range.
#
# Based on this observation, we can eliminate half of
# the search space during every iteration.
#
# Approach:
# 1. Initialize left = 0 and right = n - 1.
# 2. Calculate the middle index and check whether the
#    middle element equals the target.
# 3. Identify whether the left or right half is sorted.
# 4. Check whether the target belongs to the sorted half
#    and update the search boundaries accordingly.
# 5. Repeat until the target is found or return -1
#    when the search space becomes empty.
#
# Important Formulas:
#
# Midpoint:
# mid = left + (right - left) // 2
#
# ------------------------------------------------------------
# CASE 1 - LEFT HALF IS SORTED
# ------------------------------------------------------------
#
# Condition:
# nums[left] <= nums[mid]
#
# If target belongs to the sorted left half:
# nums[left] <= target < nums[mid]
#
#     right = mid - 1
#
# Otherwise:
#     left = mid + 1
#
# ------------------------------------------------------------
# CASE 2 - RIGHT HALF IS SORTED
# ------------------------------------------------------------
#
# If the left half is not sorted, the right half
# must be sorted.
#
# If target belongs to the sorted right half:
# nums[mid] < target <= nums[right]
#
#     left = mid + 1
#
# Otherwise:
#     right = mid - 1
#
# ------------------------------------------------------------
# IMPORTANT OBSERVATIONS
# ------------------------------------------------------------
#
# Why does normal binary search fail?
#
# nums = [4, 5, 6, 7, 0, 1, 2]
# target = 0
#
# nums[mid] = 7
#
# Normal binary search would move towards the left
# because 0 < 7.
#
# However, the target exists in the right half due
# to the rotation.
#
# Therefore, we must identify the sorted half before
# deciding which direction to search.
#
#
# Why is at least one half always sorted?
#
# A rotated sorted array has at most one point where
# the ascending order breaks.
#
# The rotation point cannot exist inside both halves
# simultaneously.
#
# Therefore, at least one half remains sorted.
#
#
# Why use nums[left] <= nums[mid] instead of <?
#
# Consider:
#
# nums = [3, 1]
# target = 1
#
# left = 0
# right = 1
# mid = 0
#
# nums[left] = 3
# nums[mid] = 3
#
# Since left and mid refer to the same index,
# the left half contains a single element.
#
# A single-element array is always sorted.
#
# Using <= correctly identifies the sorted half.
# Using < could incorrectly eliminate the target.
#
#
# Why exclude mid while checking the target range?
#
# We already checked nums[mid] == target.
#
# Therefore, the middle element can safely be excluded
# from all subsequent comparisons.
#
#
# Why do we use left <= right?
#
# We are using an inclusive search interval [left, right].
# When left equals right, one candidate remains to check.
#
#
# Why does this approach work with distinct elements?
#
# Distinct elements allow us to determine which half
# is sorted using boundary comparisons.
#
# Duplicate elements can make this identification ambiguous.
# That variation is covered in LeetCode 81.
#
#
# Time Complexity: O(log n)
#
# Every iteration eliminates approximately half
# of the remaining search space.
#
# n -> n/2 -> n/4 -> n/8 -> ... -> 1
#
# Space Complexity: O(1)
#
# Only a constant number of variables are maintained.
# No additional array or recursion is required.


# ------------------------------------------------------------
# 3. DRY RUN
# ------------------------------------------------------------
#
# EXAMPLE 1 - LEFT HALF IS SORTED
#
# nums   = [4, 5, 6, 7, 0, 1, 2]
# index  = [0, 1, 2, 3, 4, 5, 6]
# target = 0
#
# Initial:
# left = 0
# right = 6
#
# ------------------------------------------------------------
# Left | Right | Mid | nums[mid] | Sorted Half | Action
# ------------------------------------------------------------
#  0   |   6   |  3  |     7     | Left        | left = 4
#  4   |   6   |  5  |     1     | Left        | right = 4
#  4   |   4   |  4  |     0     | Target      | Return 4
# ------------------------------------------------------------
#
# Iteration 1:
#
# left = 0, right = 6
# mid = (0 + 6) // 2 = 3
#
# nums[left]  = 4
# nums[mid]   = 7
# nums[right] = 2
#
# 7 != 0
#
# Check whether the left half is sorted:
# 4 <= 7 -> True
#
# Check whether the target belongs to the left half:
# 4 <= 0 < 7 -> False
#
# Eliminate the left half.
# left = mid + 1 = 4
#
# Remaining search space = [0, 1, 2]
#
#
# Iteration 2:
#
# left = 4, right = 6
# mid = (4 + 6) // 2 = 5
#
# nums[left]  = 0
# nums[mid]   = 1
# nums[right] = 2
#
# 1 != 0
#
# Check whether the left half is sorted:
# 0 <= 1 -> True
#
# Check whether the target belongs to the left half:
# 0 <= 0 < 1 -> True
#
# Eliminate the right half.
# right = mid - 1 = 4
#
# Remaining search space = [0]
#
#
# Iteration 3:
#
# left = 4, right = 4
# mid = (4 + 4) // 2 = 4
#
# nums[mid] = 0
#
# Target found.
#
# Return 4
#
# Final Output = 4
#
#
# ------------------------------------------------------------
# EXAMPLE 2 - RIGHT HALF IS SORTED
# ------------------------------------------------------------
#
# nums   = [6, 7, 0, 1, 2, 4, 5]
# index  = [0, 1, 2, 3, 4, 5, 6]
# target = 4
#
# ------------------------------------------------------------
# Left | Right | Mid | nums[mid] | Sorted Half | Action
# ------------------------------------------------------------
#  0   |   6   |  3  |     1     | Right       | left = 4
#  4   |   6   |  5  |     4     | Target      | Return 5
# ------------------------------------------------------------
#
# Iteration 1:
#
# left = 0, right = 6
# mid = 3
#
# nums[left]  = 6
# nums[mid]   = 1
# nums[right] = 5
#
# Check whether the left half is sorted:
# 6 <= 1 -> False
#
# Therefore, the right half is sorted.
#
# Check whether the target belongs to the right half:
# 1 < 4 <= 5 -> True
#
# Search towards the right.
# left = mid + 1 = 4
#
# Remaining search space = [2, 4, 5]
#
#
# Iteration 2:
#
# left = 4, right = 6
# mid = 5
#
# nums[mid] = 4
#
# Target found.
#
# Final Output = 5


# ------------------------------------------------------------
# 4. EDGE CASES
# ------------------------------------------------------------
#
# Single element present:
# nums = [1], target = 1
# Output = 0
#
# Single element absent:
# nums = [1], target = 0
# Output = -1
#
# Two elements rotated:
# nums = [3, 1], target = 1
# Output = 1
#
# Two elements sorted:
# nums = [1, 3], target = 1
# Output = 0
#
# Array without rotation:
# nums = [1, 2, 3, 4, 5], target = 4
# Output = 3
#
# Target at the beginning:
# nums = [4, 5, 6, 7, 0, 1, 2], target = 4
# Output = 0
#
# Target at the end:
# nums = [4, 5, 6, 7, 0, 1, 2], target = 2
# Output = 6
#
# Target at the rotation point:
# nums = [4, 5, 6, 7, 0, 1, 2], target = 0
# Output = 4
#
# Target does not exist:
# nums = [4, 5, 6, 7, 0, 1, 2], target = 3
# Output = -1
#
# Negative numbers:
# nums = [2, 4, 6, -5, -3, -1], target = -3
# Output = 4


# ------------------------------------------------------------
# 5. KEY TAKEAWAYS
# ------------------------------------------------------------
#
# Pattern Recognition:
# - Rotated sorted array.
# - Searching for a target.
# - Distinct elements.
# - Partially sorted search space.
# - O(log n) time complexity requirement.
#
# Important Conditions:
#
# Identify Sorted Half:
#
# nums[left] <= nums[mid] -> Left half sorted
# Otherwise               -> Right half sorted
#
# Target Within Sorted Left Half:
#
# nums[left] <= target < nums[mid]
#
# Target Within Sorted Right Half:
#
# nums[mid] < target <= nums[right]
#
# Boundary Updates:
#
# Search Left  -> right = mid - 1
# Search Right -> left = mid + 1
#
# Common Mistakes:
# - Applying normal binary search directly.
# - Comparing only nums[mid] with the target.
# - Forgetting to identify the sorted half first.
# - Using < instead of <= when checking the left half.
# - Excluding left or right boundary values accidentally.
# - Forgetting to check nums[mid] == target.
# - Updating the wrong search boundary.
# - Applying the same logic blindly when duplicates exist.
# - Accidentally using num[right] instead of nums[right].
#
# Memory Trick:
#
# Step 1 -> Check Middle Element.
# Step 2 -> Identify Sorted Half.
# Step 3 -> Check Target Within Sorted Range.
# Step 4 -> Eliminate Unnecessary Half.
#
# Normal Binary Search:
# Compare Target -> Eliminate Half
#
# Rotated Binary Search:
# Identify Sorted Half -> Compare Target -> Eliminate Half


# ------------------------------------------------------------
# 6. OPTIMAL IMPLEMENTATION
# ------------------------------------------------------------

class Solution:
    def search(self, nums: list[int], target: int) -> int:
        left, right = 0, len(nums) - 1

        # Continue until the search space becomes empty.
        while left <= right:

            # Calculate the middle index.
            mid = left + (right - left) // 2

            # Return immediately if the target is found.
            if nums[mid] == target:
                return mid

            # Case 1: The left half is sorted.
            elif nums[left] <= nums[mid]:

                # Check whether the target belongs to
                # the sorted left half.
                if nums[left] <= target < nums[mid]:

                    # Target can only exist in the left half.
                    right = mid - 1

                else:
                    # Target is outside the sorted left range.
                    # Eliminate the left half.
                    left = mid + 1

            # Case 2: The right half must be sorted.
            else:

                # Check whether the target belongs to
                # the sorted right half.
                if nums[mid] < target <= nums[right]:

                    # Target can only exist in the right half.
                    left = mid + 1

                else:
                    # Target is outside the sorted right range.
                    # Eliminate the right half.
                    right = mid - 1

        # Search space exhausted without finding the target.
        return -1