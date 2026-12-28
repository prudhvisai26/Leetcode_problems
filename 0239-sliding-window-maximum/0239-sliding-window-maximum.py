# ============================================================
# 239. Sliding Window Maximum
# Difficulty: Hard
# Pattern: Fixed Sliding Window | Monotonic Decreasing Deque
# ============================================================


# ------------------------------------------------------------
# 1. BRUTE FORCE APPROACH
# ------------------------------------------------------------
#
# Intuition:
# Generate every possible window of size k and calculate
# the maximum element within each window.
#
# Approach:
# 1. Initialize an empty answer array.
# 2. Traverse every possible starting index from 0 to n - k.
# 3. Use an inner loop to traverse the next k elements
#    and maintain the maximum value.
# 4. Append the maximum value to the answer array.
# 5. Return the answer array.
#
# Example:
#
# nums = [1, 3, -1, -3, 5, 3, 6, 7]
# k = 3
#
# ------------------------------------------------------------
# Window Index | Window Elements | Maximum
# ------------------------------------------------------------
#    0 - 2     | [1, 3, -1]      |    3
#    1 - 3     | [3, -1, -3]     |    3
#    2 - 4     | [-1, -3, 5]     |    5
#    3 - 5     | [-3, 5, 3]      |    5
#    4 - 6     | [5, 3, 6]       |    6
#    5 - 7     | [3, 6, 7]       |    7
# ------------------------------------------------------------
#
# Output = [3, 3, 5, 5, 6, 7]
#
# Total Windows = n - k + 1
#
# Time Complexity: O((n - k + 1) * k)
# Upper Bound: O(n * k)
#
# Auxiliary Space: O(1), when using an inner loop.
# Output Space: O(n - k + 1)
#
# Bottleneck:
# We repeatedly calculate the maximum for overlapping
# windows even though most elements remain unchanged.
#
# Using max(nums[i:i+k]) also creates a temporary
# array of size k during each iteration.


# ------------------------------------------------------------
# 2. OPTIMAL APPROACH - MONOTONIC DECREASING DEQUE
# ------------------------------------------------------------
#
# Intuition:
# Whenever a new element enters the sliding window,
# all smaller elements appearing before it can be
# eliminated as potential maximum candidates.
#
# The new element is greater and will remain inside
# the window longer than those previous elements.
#
# Maintain a deque containing indices whose corresponding
# values are in non-increasing order.
#
# The front of the deque always represents an index
# of the maximum element in the current window.
#
# ------------------------------------------------------------
# STEP 1 - INITIALIZE VARIABLES
# ------------------------------------------------------------
#
# ans = []
# Stores the maximum element of each complete window.
#
# maxDeque = deque()
# Stores indices of potential maximum candidates.
#
# ------------------------------------------------------------
# STEP 2 - MAINTAIN THE MONOTONIC DECREASING DEQUE
# ------------------------------------------------------------
#
# Traverse the array from left to right.
#
# Remove smaller elements from the rear of the deque
# because they cannot become future maximum elements
# while the current element remains in the window.
#
# Pop Condition:
#
# nums[maxDeque[-1]] < nums[i]
#
# After removing smaller elements, append the
# current index to the deque.
#
# ------------------------------------------------------------
# STEP 3 - REMOVE EXPIRED INDICES
# ------------------------------------------------------------
#
# The current window contains indices from:
#
# [i - k + 1, i]
#
# Any index smaller than the starting position
# is outside the current window.
#
# Expiration Condition:
#
# maxDeque[0] < i - k + 1
#
# Equivalent Conditions:
#
# maxDeque[0] <= i - k
#
# i - maxDeque[0] >= k
#
# Remove the expired index from the front.
#
# ------------------------------------------------------------
# STEP 4 - STORE THE WINDOW MAXIMUM
# ------------------------------------------------------------
#
# The first complete window is formed when:
#
# i >= k - 1
#
# Retrieve the maximum from the front of the deque.
#
# ans.append(nums[maxDeque[0]])
#
# ------------------------------------------------------------
# STEP 5 - RETURN THE ANSWER
# ------------------------------------------------------------
#
# Return the answer array containing the maximum
# element of every window of size k.
#
# ------------------------------------------------------------
# IMPORTANT FORMULAS
# ------------------------------------------------------------
#
# Window Start = i - k + 1
#
# Window End = i
#
# Window Size = right - left + 1
#
# First Complete Window = i >= k - 1
#
# Total Windows = n - k + 1
#
# Expired Index = i - k
#
# Current Maximum = nums[maxDeque[0]]
#
# ------------------------------------------------------------
# IMPORTANT OBSERVATIONS
# ------------------------------------------------------------
#
# How do we identify this pattern?
#
# - The problem requires a fixed-size sliding window.
# - We repeatedly need the maximum element.
# - Elements enter from the right.
# - Elements expire from the left.
# - We need efficient insertion and removal from both ends.
#
# These observations indicate a Monotonic Deque.
#
#
# Why use a decreasing deque?
#
# Maintaining elements in non-increasing order ensures
# that the largest candidate is always at the front.
#
# Therefore, retrieving the maximum takes O(1) time.
#
#
# Why use a deque instead of a stack?
#
# We need to remove elements from both ends.
#
# Rear Removal:
# Remove smaller elements dominated by a newer element.
#
# Front Removal:
# Remove indices that have expired from the window.
#
# A deque efficiently supports both operations.
#
#
# Why store indices instead of values?
#
# - Identify expired elements.
# - Retrieve original values.
# - Distinguish duplicate elements.
# - Track whether an element belongs to the current window.
#
#
# Why is it safe to permanently remove smaller elements?
#
# Example:
#
# nums = [1, 3, -1]
#
# Before inserting 3:
#
# Deque Indices = [0]
# Deque Values  = [1]
#
# Since 3 > 1, remove index 0.
#
# After inserting 3:
#
# Deque Indices = [1]
# Deque Values  = [3]
#
# The element 3 is greater than 1 and appears later.
#
# Every future window containing 1 will also contain 3
# until index 0 expires.
#
# Therefore, 1 can never become the maximum of any
# future complete window.
#
#
# Why use while when removing smaller elements?
#
# A single incoming element may dominate multiple
# previously stored elements.
#
# Example:
#
# Deque Values = [8, 6, 4, 2]
#
# Current Value = 10
#
# Remove 2
# Remove 4
# Remove 6
# Remove 8
#
# Updated Deque Values = [10]
#
#
# Why is if sufficient for removing expired indices?
#
# The window has a fixed size and moves exactly one
# position during each iteration.
#
# Therefore, at most one new index expires per iteration.
#
# In variable sliding window problems such as LC 1438,
# multiple elements may need to leave the window before
# the condition becomes valid again.
#
#
# Why use i >= k - 1?
#
# Array indexing starts from zero.
#
# Example:
#
# k = 3
#
# i = 0 -> Window size = 1
# i = 1 -> Window size = 2
# i = 2 -> Window size = 3
#
# The first complete window ends at index 2.
#
# Therefore:
# i >= k - 1
#
#
# Why initialize ans = [] instead of [0] * n?
#
# We append one maximum value for each complete window.
#
# The total number of answers is n - k + 1.
#
# Initializing with n zeros and using append() would
# introduce unnecessary elements into the result.
#
#
# How do we handle duplicate values?
#
# Using < while removing smaller elements preserves
# duplicate maximum candidates at different indices.
#
# Using <= is also valid when storing indices because
# a newer equal element remains in the window longer.
#
# Example:
#
# nums = [5, 5, 5]
# k = 2
#
# Using <  -> Preserves equal candidates.
# Using <= -> Keeps the newest equal candidate.
#
# Both approaches return [5, 5].
#
#
# Why is the time complexity O(n)?
#
# Although we have a while loop inside a for loop,
# each index is inserted into the deque exactly once
# and removed at most once.
#
# An index can be removed from either:
#
# 1. The rear when a greater element arrives.
# 2. The front when the index expires.
#
# Each index can experience only one removal.
#
# Total Insertions <= n
# Total Removals   <= n
#
# Total Operations = O(2n) = O(n)
#
# This is known as Amortized Analysis.
#
#
# Why is the auxiliary space O(k)?
#
# The deque maintains candidates belonging to the
# current sliding window after expired indices are removed.
#
# In the worst case, the array is strictly decreasing
# and all k elements remain potential maximum candidates.
#
# Example:
#
# nums = [9, 8, 7, 6, 5]
# k = 3
#
# Deque Values = [9, 8, 7]
#
# The deque temporarily holds at most k + 1 indices
# when insertion happens before expiration.
#
# Time Complexity: O(n)
# Auxiliary Space: O(k)
# Output Space: O(n - k + 1)


# ------------------------------------------------------------
# 3. DRY RUN
# ------------------------------------------------------------
#
# Input:
#
# nums  = [1, 3, -1, -3, 5, 3, 6, 7]
# index = [0, 1,  2,  3, 4, 5, 6, 7]
#
# k = 3
#
# Initial:
#
# maxDeque = []
# ans = []
#
# --------------------------------------------------------------------
# i | Num | Rear Pops | Expired | Indices | Values     | Answer
# --------------------------------------------------------------------
# 0 |  1  | None      | None    | [0]     | [1]        | []
# 1 |  3  | 0         | None    | [1]     | [3]        | []
# 2 | -1  | None      | None    | [1,2]   | [3,-1]     | [3]
# 3 | -3  | None      | None    | [1,2,3] | [3,-1,-3]  | [3,3]
# 4 |  5  | 3,2,1     | None    | [4]     | [5]        | [3,3,5]
# 5 |  3  | None      | None    | [4,5]   | [5,3]      | [3,3,5,5]
# 6 |  6  | 5,4       | None    | [6]     | [6]        | [3,3,5,5,6]
# 7 |  7  | 6         | None    | [7]     | [7]        | [3,3,5,5,6,7]
# --------------------------------------------------------------------
#
# ------------------------------------------------------------
# ITERATION 1 - INSERT 1
# ------------------------------------------------------------
#
# i = 0
# num = 1
#
# Deque is empty.
# Append index 0.
#
# Deque Indices = [0]
# Deque Values  = [1]
#
# Window size = 1
#
# The window is not complete.
#
# ans = []
#
# ------------------------------------------------------------
# ITERATION 2 - INSERT 3
# ------------------------------------------------------------
#
# i = 1
# num = 3
#
# 1 < 3 -> Remove index 0 from the rear.
#
# Append index 1.
#
# Deque Indices = [1]
# Deque Values  = [3]
#
# Window size = 2
#
# The window is not complete.
#
# ans = []
#
# ------------------------------------------------------------
# ITERATION 3 - INSERT -1
# ------------------------------------------------------------
#
# i = 2
# num = -1
#
# 3 < -1 -> False
#
# Append index 2.
#
# Deque Indices = [1, 2]
# Deque Values  = [3, -1]
#
# Current Window = [1, 3, -1]
#
# i >= k - 1
# 2 >= 2 -> True
#
# Maximum = nums[1] = 3
#
# ans = [3]
#
# ------------------------------------------------------------
# ITERATION 4 - INSERT -3
# ------------------------------------------------------------
#
# i = 3
# num = -3
#
# -1 < -3 -> False
#
# Append index 3.
#
# Deque Indices = [1, 2, 3]
# Deque Values  = [3, -1, -3]
#
# Expiration Check:
#
# i - maxDeque[0] = 3 - 1 = 2
#
# 2 >= 3 -> False
#
# Current Window = [3, -1, -3]
#
# Maximum = nums[1] = 3
#
# ans = [3, 3]
#
# ------------------------------------------------------------
# ITERATION 5 - INSERT 5
# ------------------------------------------------------------
#
# i = 4
# num = 5
#
# Current Deque Values = [3, -1, -3]
#
# -3 < 5 -> Remove index 3
# -1 < 5 -> Remove index 2
#  3 < 5 -> Remove index 1
#
# Append index 4.
#
# Deque Indices = [4]
# Deque Values  = [5]
#
# Index 1 was also outside the new window, but it
# was already removed during the rear-pop operation.
#
# Current Window = [-1, -3, 5]
#
# Maximum = nums[4] = 5
#
# ans = [3, 3, 5]
#
# ------------------------------------------------------------
# ITERATION 6 - INSERT 3
# ------------------------------------------------------------
#
# i = 5
# num = 3
#
# 5 < 3 -> False
#
# Append index 5.
#
# Deque Indices = [4, 5]
# Deque Values  = [5, 3]
#
# Current Window = [-3, 5, 3]
#
# Maximum = nums[4] = 5
#
# ans = [3, 3, 5, 5]
#
# ------------------------------------------------------------
# ITERATION 7 - INSERT 6
# ------------------------------------------------------------
#
# i = 6
# num = 6
#
# 3 < 6 -> Remove index 5
# 5 < 6 -> Remove index 4
#
# Append index 6.
#
# Deque Indices = [6]
# Deque Values  = [6]
#
# Current Window = [5, 3, 6]
#
# Maximum = nums[6] = 6
#
# ans = [3, 3, 5, 5, 6]
#
# ------------------------------------------------------------
# ITERATION 8 - INSERT 7
# ------------------------------------------------------------
#
# i = 7
# num = 7
#
# 6 < 7 -> Remove index 6
#
# Append index 7.
#
# Deque Indices = [7]
# Deque Values  = [7]
#
# Current Window = [3, 6, 7]
#
# Maximum = nums[7] = 7
#
# ans = [3, 3, 5, 5, 6, 7]
#
# Final Output = [3, 3, 5, 5, 6, 7]
#
#
# ------------------------------------------------------------
# EXAMPLE 2 - UNDERSTANDING EXPIRED INDICES
# ------------------------------------------------------------
#
# nums  = [9, 7, 5, 3, 1]
# index = [0, 1, 2, 3, 4]
#
# k = 3
#
# ----------------------------------------------------------------
# i | Num | Expired Index | Deque Indices | Values   | Answer
# ----------------------------------------------------------------
# 0 |  9  | None          | [0]           | [9]      | []
# 1 |  7  | None          | [0,1]         | [9,7]    | []
# 2 |  5  | None          | [0,1,2]       | [9,7,5]  | [9]
# 3 |  3  | 0             | [1,2,3]       | [7,5,3]  | [9,7]
# 4 |  1  | 1             | [2,3,4]       | [5,3,1]  | [9,7,5]
# ----------------------------------------------------------------
#
# Detailed Explanation at index 3:
#
# Before inserting 3:
#
# Deque Indices = [0, 1, 2]
# Deque Values  = [9, 7, 5]
#
# After inserting 3:
#
# Deque Indices = [0, 1, 2, 3]
# Deque Values  = [9, 7, 5, 3]
#
# Expiration Check:
#
# i - maxDeque[0] >= k
#
# 3 - 0 >= 3 -> True
#
# Remove index 0 from the front.
#
# Updated Deque Indices = [1, 2, 3]
# Updated Deque Values  = [7, 5, 3]
#
# Current Window Maximum = 7
#
# Final Output = [9, 7, 5]


# ------------------------------------------------------------
# 4. EDGE CASES
# ------------------------------------------------------------
#
# Single element:
# nums = [1], k = 1
# Output = [1]
#
# Window size equals one:
# nums = [4, 2, 7, 1], k = 1
# Output = [4, 2, 7, 1]
#
# Window size equals array length:
# nums = [4, 2, 7, 1], k = 4
# Output = [7]
#
# Strictly increasing array:
# nums = [1, 2, 3, 4, 5], k = 3
# Output = [3, 4, 5]
#
# Strictly decreasing array:
# nums = [9, 7, 5, 3, 1], k = 3
# Output = [9, 7, 5]
#
# All equal elements:
# nums = [5, 5, 5, 5], k = 2
# Output = [5, 5, 5]
#
# All negative elements:
# nums = [-4, -2, -5, -1], k = 2
# Output = [-2, -2, -1]
#
# Duplicate maximum elements:
# nums = [4, 4, 2, 4, 1], k = 3
# Output = [4, 4, 4]
#
# Maximum element expires:
# nums = [10, 2, 3, 4], k = 3
# Output = [10, 4]
#
# Multiple rear removals:
# nums = [8, 6, 4, 2, 10], k = 4
# Output = [8, 10]


# ------------------------------------------------------------
# 5. KEY TAKEAWAYS
# ------------------------------------------------------------
#
# Pattern Recognition:
# - Fixed-size sliding window.
# - Maximum element in every window.
# - Minimum element in every window.
# - Efficiently maintain extreme values.
# - Remove expired elements.
# - Avoid repeatedly traversing overlapping windows.
#
# Important Formulas:
#
# Window Start:
# i - k + 1
#
# Window End:
# i
#
# First Complete Window:
# i >= k - 1
#
# Total Number of Windows:
# n - k + 1
#
# Expired Index Condition:
# maxDeque[0] <= i - k
#
# Equivalent Expiration Condition:
# i - maxDeque[0] >= k
#
# Maximum Deque Pop Condition:
# nums[maxDeque[-1]] < nums[i]
#
# Minimum Deque Pop Condition:
# nums[minDeque[-1]] > nums[i]
#
# Current Window Maximum:
# nums[maxDeque[0]]
#
# Current Window Minimum:
# nums[minDeque[0]]
#
# ------------------------------------------------------------
# MONOTONIC DEQUE MASTER RULES
# ------------------------------------------------------------
#
# Sliding Window Maximum:
# Maintain a decreasing deque.
# Remove smaller values from the rear.
#
# Sliding Window Minimum:
# Maintain an increasing deque.
# Remove greater values from the rear.
#
# Maintain Both Maximum and Minimum:
# Use two monotonic deques.
#
# Rear Removal:
# Remove dominated candidates using pop().
#
# Front Removal:
# Remove expired indices using popleft().
#
# ------------------------------------------------------------
# CONNECTION WITH PREVIOUS PROBLEMS
# ------------------------------------------------------------
#
# LC 739 - Daily Temperatures:
#
# Pattern = Monotonic Decreasing Stack
# Objective = Nearest greater element
# Removal = Stack top
#
# LC 1438 - Longest Continuous Subarray:
#
# Pattern = Variable Sliding Window + Two Deques
# Objective = Maximum valid window length
# Shrink Condition = Maximum - Minimum > limit
#
# LC 239 - Sliding Window Maximum:
#
# Pattern = Fixed Sliding Window + One Deque
# Objective = Maximum of every window
# Expiration Condition = i - deque[0] >= k
#
# ------------------------------------------------------------
# COMMON MISTAKES
# ------------------------------------------------------------
#
# - Initializing ans = [0] * n and also using append().
# - Using a normal list with pop(0).
# - Calculating max() for every window.
# - Storing values without tracking expiration correctly.
# - Maintaining an increasing deque for window maximum.
# - Removing expired indices from the rear.
# - Removing dominated elements from the front.
# - Forgetting to append the current index.
# - Using if instead of while for dominated elements.
# - Using i > k - 1 instead of i >= k - 1.
# - Appending answers before the first complete window.
# - Forgetting to remove expired indices.
# - Appending the index instead of its corresponding value.
#
# ------------------------------------------------------------
# MEMORY TRICKS
# ------------------------------------------------------------
#
# Fixed Window Maximum -> Decreasing Deque
#
# Fixed Window Minimum -> Increasing Deque
#
# Both Maximum and Minimum -> Two Deques
#
# Smaller Elements -> Remove From Rear
#
# Expired Elements -> Remove From Front
#
# Current Maximum -> Front Element
#
# First Complete Window -> k - 1
#
# Total Answers -> n - k + 1
#
# Push Once and Remove At Most Once -> O(n)
#
# Remember the Four Steps:
#
# 1. Remove dominated elements.
# 2. Insert the current index.
# 3. Remove expired indices.
# 4. Store the maximum for complete windows.


# ------------------------------------------------------------
# 6. OPTIMAL IMPLEMENTATION
# ------------------------------------------------------------

from collections import deque


class Solution:
    def maxSlidingWindow(self, nums: list[int], k: int) -> list[int]:
        ans = []
        maxDeque = deque()

        for i, num in enumerate(nums):

            # Maintain decreasing order of maximum candidates.
            while maxDeque and nums[maxDeque[-1]] < num:
                maxDeque.pop()

            maxDeque.append(i)

            # Remove the index outside the current window.
            if i - maxDeque[0] >= k:
                maxDeque.popleft()

            # Store the maximum once the window is complete.
            if i >= k - 1:
                ans.append(nums[maxDeque[0]])

        return ans