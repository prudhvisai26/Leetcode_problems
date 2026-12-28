# ============================================================
# 1438. Longest Continuous Subarray With Absolute Diff
#       Less Than or Equal to Limit
# Difficulty: Medium
# Pattern: Variable Sliding Window | Two Monotonic Deques
# ============================================================


# ------------------------------------------------------------
# 1. BRUTE FORCE APPROACH
# ------------------------------------------------------------
#
# Intuition:
# Generate every possible subarray and check whether
# the maximum absolute difference between any two
# elements is less than or equal to the given limit.
#
# We only need the maximum and minimum elements because
# their difference represents the largest absolute
# difference within the subarray.
#
# Approach:
# 1. Initialize maxLength = 0.
# 2. Traverse every possible starting index.
# 3. Use an inner loop to expand the subarray while
#    maintaining the running minimum and maximum.
# 4. If maximum - minimum <= limit, update maxLength.
# 5. Return the maximum valid subarray length.
#
# Example:
#
# nums = [8, 2, 4, 7]
# limit = 4
#
# ------------------------------------------------------------
# Subarray       | Maximum | Minimum | Difference | Valid
# ------------------------------------------------------------
# [8]            |    8    |    8    |     0      | Yes
# [8,2]          |    8    |    2    |     6      | No
# [8,2,4]        |    8    |    2    |     6      | No
# [8,2,4,7]      |    8    |    2    |     6      | No
# [2]            |    2    |    2    |     0      | Yes
# [2,4]          |    4    |    2    |     2      | Yes
# [2,4,7]        |    7    |    2    |     5      | No
# [4]            |    4    |    4    |     0      | Yes
# [4,7]          |    7    |    4    |     3      | Yes
# [7]            |    7    |    7    |     0      | Yes
# ------------------------------------------------------------
#
# Longest Valid Subarrays = [2,4] and [4,7]
#
# Output = 2
#
# Time Complexity: O(n²)
# Space Complexity: O(1)
#
# Bottleneck:
# We repeatedly generate and examine overlapping subarrays.
# Even with running minimum and maximum values, there
# can be O(n²) possible subarrays.


# ------------------------------------------------------------
# 2. OPTIMAL APPROACH - SLIDING WINDOW + TWO MONOTONIC DEQUES
# ------------------------------------------------------------
#
# Intuition:
# Whenever we encounter a problem asking for the longest
# continuous subarray satisfying a condition, consider
# a variable-size sliding window.
#
# The maximum absolute difference between any two
# elements in a window is always:
#
# Maximum Absolute Difference = max(window) - min(window)
#
# Therefore, we need an efficient way to maintain both
# maximum and minimum elements while expanding and
# shrinking the window.
#
# Using max() and min() repeatedly would require O(n)
# time per query in the worst case.
#
# We can optimize this using two monotonic deques.
#
# ------------------------------------------------------------
# DATA STRUCTURES REQUIRED
# ------------------------------------------------------------
#
# maxDeque:
# Stores indices whose corresponding values are in
# non-increasing order.
#
# The front always contains an index of the maximum
# element in the current window.
#
# minDeque:
# Stores indices whose corresponding values are in
# non-decreasing order.
#
# The front always contains an index of the minimum
# element in the current window.
#
# left:
# Represents the beginning of the current window.
#
# right:
# Represents the end of the current window.
#
# maxLength:
# Stores the length of the longest valid window.
#
# ------------------------------------------------------------
# STEP 1 - INITIALIZE VARIABLES
# ------------------------------------------------------------
#
# left = 0
# maxLength = 0
# maxDeque = deque()
# minDeque = deque()
#
# ------------------------------------------------------------
# STEP 2 - EXPAND THE WINDOW
# ------------------------------------------------------------
#
# Traverse the array using the right pointer.
#
# Maintain Maximum Deque:
#
# Remove smaller elements from the rear because the
# current element is greater and will remain inside
# the window longer.
#
# Pop Condition:
# nums[maxDeque[-1]] < nums[right]
#
# Append the current index.
#
# Maintain Minimum Deque:
#
# Remove greater elements from the rear because the
# current element is smaller and will remain inside
# the window longer.
#
# Pop Condition:
# nums[minDeque[-1]] > nums[right]
#
# Append the current index.
#
# ------------------------------------------------------------
# STEP 3 - SHRINK THE WINDOW
# ------------------------------------------------------------
#
# Current Maximum:
# nums[maxDeque[0]]
#
# Current Minimum:
# nums[minDeque[0]]
#
# Invalid Window Condition:
#
# nums[maxDeque[0]] - nums[minDeque[0]] > limit
#
# While the window is invalid:
#
# 1. If maxDeque[0] == left, remove its front index.
# 2. If minDeque[0] == left, remove its front index.
# 3. Increment the left pointer.
# 4. Repeat until the window becomes valid.
#
# ------------------------------------------------------------
# STEP 4 - UPDATE MAXIMUM LENGTH
# ------------------------------------------------------------
#
# Once the window becomes valid:
#
# currentLength = right - left + 1
#
# maxLength = max(maxLength, currentLength)
#
# ------------------------------------------------------------
# STEP 5 - RETURN THE ANSWER
# ------------------------------------------------------------
#
# Return maxLength after processing the entire array.
#
# ------------------------------------------------------------
# IMPORTANT OBSERVATIONS
# ------------------------------------------------------------
#
# Why is this a Sliding Window problem?
#
# - We need the longest continuous subarray.
# - We have a condition that determines window validity.
# - Expanding the window cannot decrease its range.
# - Shrinking the window cannot increase its range.
#
# Therefore, both pointers can move forward without
# revisiting previously discarded starting positions.
#
#
# Why is maximum - minimum sufficient?
#
# Example:
#
# Window = [2, 4, 7, 2]
#
# |2 - 4| = 2
# |2 - 7| = 5
# |4 - 7| = 3
# |7 - 2| = 5
#
# Maximum = 7
# Minimum = 2
#
# Maximum Absolute Difference = 7 - 2 = 5
#
# Every other pair has a difference less than or
# equal to this value.
#
#
# Why do we need two deques?
#
# Example:
#
# nums = [8, 2, 4]
#
# Maximum Deque Values = [8, 4]
# Minimum Deque Values = [2, 4]
#
# The maximum deque removes 2 because 4 dominates it
# as a future maximum candidate.
#
# However, 2 is still required as the minimum.
#
# The minimum deque removes 8 because 2 dominates it
# as a future minimum candidate.
#
# However, 8 is still required as the maximum.
#
# Both properties must be maintained independently.
#
#
# Why use a deque instead of a stack?
#
# We need to perform removals from both ends.
#
# Rear Removal:
# Remove elements that can no longer become the
# maximum or minimum.
#
# Front Removal:
# Remove indices that leave the sliding window.
#
# A deque supports both operations in O(1) time.
#
#
# Why store indices instead of values?
#
# - We can identify expired elements.
# - We can retrieve actual values using indices.
# - We can distinguish duplicate values.
# - We can determine whether an element belongs
#   to the current window.
#
#
# Why is it safe to remove smaller elements from
# the maximum deque?
#
# Example:
#
# nums = [8, 2, 4]
#
# Before inserting 4:
# Maximum Deque Values = [8, 2]
#
# After inserting 4:
# Maximum Deque Values = [8, 4]
#
# Since 4 is greater than 2 and appears later,
# every future window containing 2 will also contain 4
# until 2 leaves the window.
#
# Therefore, 2 can never become the maximum of any
# such future window.
#
# The same reasoning applies in reverse to the
# minimum deque.
#
#
# Why use while instead of if when maintaining deques?
#
# A single incoming element may dominate multiple
# previously stored elements.
#
# Example:
#
# Maximum Deque Values = [8, 6, 4, 2]
#
# Current Value = 10
#
# Remove 2, 4, 6 and 8.
#
# Updated Maximum Deque Values = [10]
#
#
# Why use while instead of if when shrinking?
#
# Removing one element may not restore window validity.
#
# Example:
#
# nums = [1, 2, 3, 10]
# limit = 4
#
# Window = [1, 2, 3, 10]
# Difference = 10 - 1 = 9 -> Invalid
#
# Remove 1:
# Window = [2, 3, 10]
# Difference = 10 - 2 = 8 -> Invalid
#
# Remove 2:
# Window = [3, 10]
# Difference = 10 - 3 = 7 -> Invalid
#
# Remove 3:
# Window = [10]
# Difference = 10 - 10 = 0 -> Valid
#
# Multiple removals may be required.
#
#
# Why remove the front only when its index equals left?
#
# The leftmost element might have already been removed
# from the rear because another element dominated it.
#
# We only remove it when it is still present at the
# front of the corresponding deque.
#
#
# Why update maxLength after shrinking?
#
# Only valid windows should contribute to the answer.
#
#
# Why use > limit instead of >= limit?
#
# The problem allows the maximum absolute difference
# to be exactly equal to the limit.
#
#
# How are duplicate elements handled?
#
# Using strict comparisons while maintaining the deques
# preserves duplicate values at different indices.
#
# Each duplicate is removed when its corresponding
# index leaves the window.
#
# Non-strict comparisons also work when storing indices,
# because a newer equal value can replace an older one.
#
#
# Why is the time complexity O(n)?
#
# Although there are multiple nested while loops,
# each index is inserted into each deque exactly once
# and removed from each deque at most once.
#
# Maximum Deque:
# Total insertions <= n
# Total removals   <= n
#
# Minimum Deque:
# Total insertions <= n
# Total removals   <= n
#
# Left pointer moves at most n times.
# Right pointer moves exactly n times.
#
# Total Time Complexity = O(n)
#
# Space Complexity: O(n)
#
# Both deques can store up to n indices each.
#
# O(n + n) = O(2n) = O(n)


# ------------------------------------------------------------
# 3. DRY RUN
# ------------------------------------------------------------
#
# EXAMPLE 1
#
# nums  = [8, 2, 4, 7]
# index = [0, 1, 2, 3]
# limit = 4
#
# Initial:
#
# left = 0
# maxLength = 0
# maxDeque = []
# minDeque = []
#
# The following table displays deque indices after
# restoring window validity.
#
# ------------------------------------------------------------------
# Right | Value | Left | MaxDeque | MinDeque | Window | MaxLength
# ------------------------------------------------------------------
#   0   |   8   |  0   | [0]      | [0]      | [8]    |    1
#   1   |   2   |  1   | [1]      | [1]      | [2]    |    1
#   2   |   4   |  1   | [2]      | [1,2]    | [2,4]  |    2
#   3   |   7   |  2   | [3]      | [2,3]    | [4,7]  |    2
# ------------------------------------------------------------------
#
# ------------------------------------------------------------
# ITERATION 1 - INSERT 8
# ------------------------------------------------------------
#
# right = 0
# nums[right] = 8
#
# Maximum Deque:
# Append index 0.
#
# Minimum Deque:
# Append index 0.
#
# maxDeque = [0] -> Values = [8]
# minDeque = [0] -> Values = [8]
#
# Maximum = 8
# Minimum = 8
#
# Difference = 8 - 8 = 0
#
# 0 <= 4 -> Valid
#
# Window = [8]
#
# maxLength = max(0, 0 - 0 + 1)
#           = 1
#
# ------------------------------------------------------------
# ITERATION 2 - INSERT 2
# ------------------------------------------------------------
#
# right = 1
# nums[right] = 2
#
# Maximum Deque:
# 8 < 2 -> False
# Append index 1.
#
# maxDeque = [0, 1] -> Values = [8, 2]
#
# Minimum Deque:
# 8 > 2 -> True
# Remove index 0.
# Append index 1.
#
# minDeque = [1] -> Values = [2]
#
# Maximum = 8
# Minimum = 2
#
# Difference = 8 - 2 = 6
#
# 6 > 4 -> Invalid
#
# Shrink the window:
#
# maxDeque[0] == left
# 0 == 0 -> Remove index 0.
#
# minDeque[0] != left
# 1 != 0 -> No removal.
#
# left = 1
#
# maxDeque = [1] -> Values = [2]
# minDeque = [1] -> Values = [2]
#
# Difference = 2 - 2 = 0 -> Valid
#
# Window = [2]
#
# maxLength = max(1, 1 - 1 + 1)
#           = 1
#
# ------------------------------------------------------------
# ITERATION 3 - INSERT 4
# ------------------------------------------------------------
#
# right = 2
# nums[right] = 4
#
# Maximum Deque:
# 2 < 4 -> True
# Remove index 1.
# Append index 2.
#
# maxDeque = [2] -> Values = [4]
#
# Minimum Deque:
# 2 > 4 -> False
# Append index 2.
#
# minDeque = [1, 2] -> Values = [2, 4]
#
# Maximum = 4
# Minimum = 2
#
# Difference = 4 - 2 = 2
#
# 2 <= 4 -> Valid
#
# Window = [2, 4]
#
# maxLength = max(1, 2 - 1 + 1)
#           = 2
#
# ------------------------------------------------------------
# ITERATION 4 - INSERT 7
# ------------------------------------------------------------
#
# right = 3
# nums[right] = 7
#
# Maximum Deque:
# 4 < 7 -> True
# Remove index 2.
# Append index 3.
#
# maxDeque = [3] -> Values = [7]
#
# Minimum Deque:
# 4 > 7 -> False
# Append index 3.
#
# minDeque = [1, 2, 3] -> Values = [2, 4, 7]
#
# Maximum = 7
# Minimum = 2
#
# Difference = 7 - 2 = 5
#
# 5 > 4 -> Invalid
#
# Shrink the window:
#
# maxDeque[0] != left
# 3 != 1 -> No removal.
#
# minDeque[0] == left
# 1 == 1 -> Remove index 1.
#
# left = 2
#
# maxDeque = [3]    -> Values = [7]
# minDeque = [2,3]  -> Values = [4,7]
#
# Difference = 7 - 4 = 3 -> Valid
#
# Window = [4, 7]
#
# maxLength = max(2, 3 - 2 + 1)
#           = 2
#
# Final Output = 2
#
#
# ------------------------------------------------------------
# EXAMPLE 2
# ------------------------------------------------------------
#
# nums  = [10, 1, 2, 4, 7, 2]
# index = [ 0, 1, 2, 3, 4, 5]
# limit = 5
#
# The following table displays deque values after
# restoring window validity.
#
# ------------------------------------------------------------------
# Right | Value | Left | MaxDeque | MinDeque | Diff | MaxLength
# ------------------------------------------------------------------
#   0   |   10  |  0   | [10]     | [10]     |  0   |    1
#   1   |    1  |  1   | [1]      | [1]      |  0   |    1
#   2   |    2  |  1   | [2]      | [1,2]    |  1   |    2
#   3   |    4  |  1   | [4]      | [1,2,4]  |  3   |    3
#   4   |    7  |  2   | [7]      | [2,4,7]  |  5   |    3
#   5   |    2  |  2   | [7,2]    | [2,2]    |  5   |    4
# ------------------------------------------------------------------
#
# Longest Valid Window = [2, 4, 7, 2]
#
# Maximum = 7
# Minimum = 2
#
# Difference = 7 - 2 = 5
#
# 5 <= 5 -> Valid
#
# Final Output = 4


# ------------------------------------------------------------
# 4. EDGE CASES
# ------------------------------------------------------------
#
# Single element:
# nums = [5], limit = 0
# Output = 1
#
# All elements equal:
# nums = [4, 4, 4, 4], limit = 0
# Output = 4
#
# Strictly increasing array:
# nums = [1, 2, 3, 4, 5], limit = 2
# Output = 3
#
# Strictly decreasing array:
# nums = [5, 4, 3, 2, 1], limit = 2
# Output = 3
#
# Zero limit:
# nums = [4, 2, 2, 2, 4, 4, 2, 2], limit = 0
# Output = 3
#
# Entire array is valid:
# nums = [1, 2, 3, 4, 5], limit = 10
# Output = 5
#
# Only individual elements are valid:
# nums = [1, 10, 20, 30], limit = 2
# Output = 1
#
# Difference exactly equals the limit:
# nums = [2, 4, 7, 2], limit = 5
# Output = 4
#
# Multiple removals required:
# nums = [1, 2, 3, 10], limit = 4
# Output = 3
#
# Duplicate maximum and minimum values:
# nums = [2, 2, 5, 5, 2], limit = 3
# Output = 5


# ------------------------------------------------------------
# 5. KEY TAKEAWAYS
# ------------------------------------------------------------
#
# Pattern Recognition:
# - Longest continuous subarray.
# - Variable-size sliding window.
# - Maximum absolute difference.
# - Maintain minimum and maximum dynamically.
# - Remove expired elements from the front.
# - Remove dominated elements from the rear.
#
# Important Formulas:
#
# Maximum Absolute Difference:
# max(window) - min(window)
#
# Maximum Element:
# nums[maxDeque[0]]
#
# Minimum Element:
# nums[minDeque[0]]
#
# Maximum Deque Pop Condition:
# nums[maxDeque[-1]] < nums[right]
#
# Minimum Deque Pop Condition:
# nums[minDeque[-1]] > nums[right]
#
# Invalid Window:
# nums[maxDeque[0]] - nums[minDeque[0]] > limit
#
# Valid Window:
# nums[maxDeque[0]] - nums[minDeque[0]] <= limit
#
# Window Length:
# right - left + 1
#
# Maximum Length:
# maxLength = max(maxLength, right - left + 1)
#
# ------------------------------------------------------------
# MONOTONIC DEQUE MASTER RULES
# ------------------------------------------------------------
#
# Window Maximum:
# Maintain a decreasing deque.
# Remove smaller elements from the rear.
#
# Window Minimum:
# Maintain an increasing deque.
# Remove greater elements from the rear.
#
# Expired Elements:
# Remove from the front.
#
# Dominated Elements:
# Remove from the rear.
#
# Current Maximum and Minimum:
# Always available at the corresponding deque fronts.
#
# ------------------------------------------------------------
# CONNECTION WITH PREVIOUS PROBLEMS
# ------------------------------------------------------------
#
# LC 739 - Daily Temperatures:
# Monotonic Decreasing Stack
# Find the next greater element.
#
# LC 901 - Online Stock Span:
# Monotonic Decreasing Stack
# Find the previous greater element.
#
# LC 1438 - Longest Continuous Subarray:
# Two Monotonic Deques
# Maintain both maximum and minimum inside a window.
#
# LC 239 - Sliding Window Maximum:
# One Monotonic Decreasing Deque
# Maintain only the maximum inside a fixed-size window.
#
# ------------------------------------------------------------
# COMMON MISTAKES
# ------------------------------------------------------------
#
# - Comparing every pair of elements unnecessarily.
# - Comparing only adjacent elements.
# - Using max() and min() repeatedly on the entire window.
# - Using a normal list with pop(0).
# - Maintaining only one monotonic deque.
# - Confusing increasing and decreasing deque conditions.
# - Removing dominated elements from the front.
# - Removing expired elements from the rear.
# - Forgetting to append the current index to both deques.
# - Using >= limit instead of > limit.
# - Using if instead of while to restore window validity.
# - Updating maxLength before restoring window validity.
# - Forgetting +1 while calculating window length.
#
# ------------------------------------------------------------
# MEMORY TRICKS
# ------------------------------------------------------------
#
# Longest Continuous Subarray -> Variable Sliding Window
#
# Maximum Difference -> Maximum - Minimum
#
# Maintain Maximum -> Decreasing Deque
#
# Maintain Minimum -> Increasing Deque
#
# Remove Dominated Elements -> Rear -> pop()
#
# Remove Expired Elements -> Front -> popleft()
#
# Expand Window -> Move Right
#
# Invalid Window -> Move Left Until Valid
#
# Valid Window -> Update Answer
#
# Only Maximum Required -> One Deque
#
# Only Minimum Required -> One Deque
#
# Both Maximum and Minimum Required -> Two Deques
#
# Push Once and Remove At Most Once -> O(n)


# ------------------------------------------------------------
# 6. OPTIMAL IMPLEMENTATION
# ------------------------------------------------------------

from collections import deque


class Solution:
    def longestSubarray(self, nums: list[int], limit: int) -> int:
        maxDeque = deque()
        minDeque = deque()

        left = 0
        maxLength = 0

        for right in range(len(nums)):

            # Maintain decreasing order for window maximum.
            while maxDeque and nums[maxDeque[-1]] < nums[right]:
                maxDeque.pop()

            maxDeque.append(right)

            # Maintain increasing order for window minimum.
            while minDeque and nums[minDeque[-1]] > nums[right]:
                minDeque.pop()

            minDeque.append(right)

            # Shrink the window until the difference is valid.
            while nums[maxDeque[0]] - nums[minDeque[0]] > limit:

                # Remove expired indices from the front.
                if maxDeque[0] == left:
                    maxDeque.popleft()

                if minDeque[0] == left:
                    minDeque.popleft()

                left += 1

            maxLength = max(maxLength, right - left + 1)

        return maxLength