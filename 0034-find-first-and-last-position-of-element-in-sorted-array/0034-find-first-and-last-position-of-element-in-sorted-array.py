# ============================================================
# 34. Find First and Last Position of Element in Sorted Array
# Difficulty: Medium
# Pattern: Modified Binary Search | Boundary Search
# ============================================================


# ------------------------------------------------------------
# 1. BRUTE FORCE APPROACH
# ------------------------------------------------------------
#
# Approach:
# 1. Initialize first and last occurrence indices to -1.
# 2. Traverse the array from left to right.
# 3. When the target is encountered for the first time,
#    store its index as the first occurrence.
# 4. Update the last occurrence whenever the target is found.
# 5. Return both indices as a list.
#
# Example:
#
# nums = [5, 7, 7, 8, 8, 10]
# target = 8
#
# First occurrence = 3
# Last occurrence  = 4
#
# Output = [3, 4]
#
# Time Complexity: O(n)
# Space Complexity: O(1)
#
# Bottleneck:
# We traverse the array linearly even though it is sorted.
# The problem specifically requires O(log n) time.


# ------------------------------------------------------------
# 2. OPTIMAL APPROACH - TWO MODIFIED BINARY SEARCHES
# ------------------------------------------------------------
#
# Intuition:
# Since the array is sorted, we can eliminate half of
# the search space during every iteration.
#
# Normal binary search returns immediately after finding
# the target.
#
# To find the first and last occurrences, we store the
# matching index and continue searching in the required
# direction.
#
# Approach:
# 1. Create a reusable binary search helper function
#    that accepts a boolean parameter findFirst.
# 2. Initialize left = 0, right = n - 1 and result = -1.
# 3. Perform binary search until left exceeds right.
# 4. Whenever the target is found, store its index and
#    continue searching towards the required boundary.
# 5. Call the helper twice and return both results.
#
# Important Formulas:
#
# mid = left + (right - left) // 2
#
# If nums[mid] < target:
#     left = mid + 1
#
# If nums[mid] > target:
#     right = mid - 1
#
# If nums[mid] == target:
#     result = mid
#
#     First Occurrence:
#         right = mid - 1
#
#     Last Occurrence:
#         left = mid + 1
#
# Why initialize result with -1?
# - If the target does not exist, the result remains -1.
#
# Why store mid before continuing the search?
# - The current index is already a valid answer.
# - A better boundary may exist in the remaining half.
# - If no better boundary exists, we retain the saved index.
#
# Why use left <= right?
# - We are using an inclusive search interval [left, right].
# - When left equals right, one element remains to be checked.
#
# Why use a helper function?
# - Both searches follow almost identical logic.
# - Only the direction after finding the target changes.
# - A boolean parameter eliminates duplicate code.
#
# Why can't we find the target and expand both directions?
#
# nums = [8, 8, 8, 8, 8, 8, 8]
#
# Finding the target takes O(log n).
# Expanding towards both boundaries can take O(n).
# The overall time complexity becomes O(n).
#
# Time Complexity:
# First Binary Search  = O(log n)
# Second Binary Search = O(log n)
#
# Total = O(log n + log n)
#       = O(2 log n)
#       = O(log n)
#
# Space Complexity: O(1)
# - Only a constant number of variables are maintained.
# - Both binary searches are iterative.


# ------------------------------------------------------------
# 3. DRY RUN
# ------------------------------------------------------------
#
# Input:
#
# nums   = [5, 7, 7, 8, 8, 10]
# index  = [0, 1, 2, 3, 4,  5]
# target = 8
#
# ------------------------------------------------------------
# FIRST BINARY SEARCH - findFirst = True
# ------------------------------------------------------------
#
# Initial:
# left = 0, right = 5, result = -1
#
# ------------------------------------------------------------
# Left | Right | Mid | nums[mid] | Action          | Result
# ------------------------------------------------------------
#  0   |   5   |  2  |     7     | left = 3        |  -1
#  3   |   5   |  4  |     8     | right = 3       |   4
#  3   |   3   |  3  |     8     | right = 2       |   3
# ------------------------------------------------------------
#
# Iteration 1:
# mid = (0 + 5) // 2 = 2
# nums[2] = 7
# 7 < 8
# Search towards the right.
# left = 3
#
# Iteration 2:
# mid = (3 + 5) // 2 = 4
# nums[4] = 8
# Target found.
# result = 4
# Continue searching towards the left.
# right = 3
#
# Iteration 3:
# mid = (3 + 3) // 2 = 3
# nums[3] = 8
# Target found.
# result = 3
# Continue searching towards the left.
# right = 2
#
# left > right, stop searching.
#
# First Occurrence = 3
#
#
# ------------------------------------------------------------
# SECOND BINARY SEARCH - findFirst = False
# ------------------------------------------------------------
#
# Initial:
# left = 0, right = 5, result = -1
#
# ------------------------------------------------------------
# Left | Right | Mid | nums[mid] | Action          | Result
# ------------------------------------------------------------
#  0   |   5   |  2  |     7     | left = 3        |  -1
#  3   |   5   |  4  |     8     | left = 5        |   4
#  5   |   5   |  5  |    10     | right = 4       |   4
# ------------------------------------------------------------
#
# Iteration 1:
# mid = (0 + 5) // 2 = 2
# nums[2] = 7
# 7 < 8
# left = 3
#
# Iteration 2:
# mid = (3 + 5) // 2 = 4
# nums[4] = 8
# Target found.
# result = 4
# Continue searching towards the right.
# left = 5
#
# Iteration 3:
# mid = (5 + 5) // 2 = 5
# nums[5] = 10
# 10 > 8
# right = 4
#
# left > right, stop searching.
#
# Last Occurrence = 4
#
# Final Output = [3, 4]


# ------------------------------------------------------------
# 4. EDGE CASES
# ------------------------------------------------------------
#
# Empty array:
# nums = [], target = 5
# Output = [-1, -1]
#
# Single element present:
# nums = [5], target = 5
# Output = [0, 0]
#
# Single element absent:
# nums = [5], target = 3
# Output = [-1, -1]
#
# All elements equal:
# nums = [8, 8, 8, 8, 8], target = 8
# Output = [0, 4]
#
# Target occurs only once:
# nums = [1, 2, 3, 4, 5], target = 3
# Output = [2, 2]
#
# Target at the beginning:
# nums = [2, 2, 2, 3, 4], target = 2
# Output = [0, 2]
#
# Target at the end:
# nums = [1, 2, 3, 3, 3], target = 3
# Output = [2, 4]
#
# Target does not exist:
# nums = [5, 7, 7, 8, 8, 10], target = 6
# Output = [-1, -1]
#
# Negative numbers:
# nums = [-5, -3, -3, -1, 0], target = -3
# Output = [1, 2]


# ------------------------------------------------------------
# 5. KEY TAKEAWAYS
# ------------------------------------------------------------
#
# Pattern Recognition:
# - Sorted array.
# - First occurrence.
# - Last occurrence.
# - Starting and ending positions.
# - Duplicate elements.
# - O(log n) time complexity requirement.
#
# Important Binary Search Formulas:
#
# Midpoint:
# mid = left + (right - left) // 2
#
# Search Left Half:
# right = mid - 1
#
# Search Right Half:
# left = mid + 1
#
# Lower Bound:
# First index where nums[i] >= target.
#
# Upper Bound:
# First index where nums[i] > target.
#
# If the target exists:
#
# First Occurrence = Lower Bound
# Last Occurrence  = Upper Bound - 1
#
# Frequency of Target:
# frequency = last - first + 1
#
# If the target is absent:
# frequency = 0
#
# Alternative Frequency Formula:
# frequency = upperBound - lowerBound
#
# Common Mistakes:
# - Returning immediately when the target is found.
# - Forgetting to store mid before continuing the search.
# - Using left < right with this inclusive-boundary template.
# - Expanding linearly after finding the target.
# - Updating the wrong search boundary.
# - Forgetting to initialize result with -1.
# - Writing duplicate binary search implementations.
#
# Memory Trick:
#
# Normal Binary Search:
# Find Target -> Return
#
# First Occurrence:
# Find Target -> Store -> Go Left
#
# Last Occurrence:
# Find Target -> Store -> Go Right
#
# Frequency:
# Last - First + 1


# ------------------------------------------------------------
# 6. OPTIMAL IMPLEMENTATION
# ------------------------------------------------------------

class Solution:
    def searchRange(self, nums: list[int], target: int) -> list[int]:

        # Reuse the same binary search for both occurrences.
        # True -> First occurrence, False -> Last occurrence.
        def binarySearch(findFirst: bool) -> int:
            left, right = 0, len(nums) - 1

            # Default result if the target does not exist.
            result = -1

            # Inclusive search interval to check every candidate.
            while left <= right:

                # Calculate the middle index.
                mid = left + (right - left) // 2

                # Target can only exist in the right half.
                if nums[mid] < target:
                    left = mid + 1

                # Target can only exist in the left half.
                elif nums[mid] > target:
                    right = mid - 1

                else:
                    # Store the current valid occurrence before
                    # searching for a better boundary.
                    result = mid

                    if findFirst:
                        # Search left for an earlier occurrence.
                        right = mid - 1
                    else:
                        # Search right for a later occurrence.
                        left = mid + 1

            # Return the best occurrence found.
            return result

        # Find the leftmost occurrence of the target.
        first = binarySearch(True)

        # Find the rightmost occurrence of the target.
        last = binarySearch(False)

        return [first, last]