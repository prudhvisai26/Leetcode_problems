import heapq

# LeetCode 215 - Kth Largest Element in an Array
# Difficulty: Medium
# Pattern: Heap / Priority Queue - Fixed-Size Min Heap

# ============================================================
# 1. BRUTE FORCE APPROACH - SORTING
# ============================================================
# 1. Sort the entire array in ascending order.
# 2. The largest element will be at index n - 1.
# 3. The second largest element will be at index n - 2.
# 4. Return the element at index n - k.
#
# Example:
# nums = [3,2,1,5,6,4], k = 2
# Sorted = [1,2,3,4,5,6]
# nums[-k] = 5
#
# Time Complexity: O(n log n)
# Space Complexity: O(n) worst case for Python sorting
#
# Drawback:
# Sorting the entire array is unnecessary when we only
# need the kth largest element.

# ============================================================
# 2. OPTIMAL HEAP APPROACH - FIXED-SIZE MIN HEAP
# ============================================================
# 1. Initialize an empty Min Heap.
# 2. Traverse every element in the array.
# 3. Push the current element into the heap.
# 4. Whenever the heap size exceeds k, remove the minimum.
# 5. After traversal, the heap contains the k largest elements.
# 6. Return the root, which is the kth largest element.
#
# Why Min Heap for Kth Largest?
# We want to retain the k largest elements.
# Therefore, whenever the heap exceeds size k,
# we discard the smallest element.
#
# Important Formulas:
# Insert Element     = heapq.heappush(heap, num)
# Remove Minimum     = heapq.heappop(heap)
# Access Minimum     = heap[0]
# Maintain Heap Size = len(heap) > k
# Kth Largest        = heap[0]
#
# Time Complexity: O(n log k) for k >= 2
# Space Complexity: O(k)
#
# Each insertion and removal takes O(log k) time.
# The heap stores at most k + 1 elements temporarily.

# ============================================================
# 3. DRY RUN
# ============================================================
# Input: nums = [3,2,1,5,6,4], k = 2
#
# num | After Push | Removed | Final Heap
# ----|------------|---------|-----------
#  3  | [3]        |    -    | [3]
#  2  | [2,3]      |    -    | [2,3]
#  1  | [1,3,2]    |    1    | [2,3]
#  5  | [2,3,5]    |    2    | [3,5]
#  6  | [3,5,6]    |    3    | [5,6]
#  4  | [4,6,5]    |    4    | [5,6]
#
# Final Heap = [5,6]
# heap[0] = 5
#
# Output: 5

# ============================================================
# 4. EDGE CASES
# ============================================================
# Single element:
# nums = [1], k = 1 -> 1
#
# K equals 1 (largest element):
# nums = [3,2,1,5,6,4], k = 1 -> 6
#
# K equals array length (smallest element):
# nums = [3,2,1,5,6,4], k = 6 -> 1
#
# Duplicate elements:
# nums = [3,2,3,1,2,4,5,5,6], k = 4 -> 4
#
# All elements are equal:
# nums = [5,5,5,5], k = 2 -> 5
#
# Negative elements:
# nums = [-1,-5,-3,-2], k = 2 -> -2

# ============================================================
# 5. KEY TAKEAWAYS
# ============================================================
# - Kth Largest  -> Min Heap of size k.
# - Kth Smallest -> Max Heap of size k.
# - K Largest    -> Remove the smallest whenever size exceeds k.
# - K Smallest   -> Remove the largest whenever size exceeds k.
# - Min Heap stores the smallest element at index 0.
# - Python heapq implements Min Heap by default.
# - A heap is not necessarily a sorted array.
# - Duplicate elements are counted separately.
# - Fixed-size heaps are particularly useful when k << n.
#
# Memory Trick:
# Keep the largest by removing the smallest.
# Keep the smallest by removing the largest.

# ============================================================
# 6. IMPLEMENTATION
# ============================================================

class Solution:
    def findKthLargest(self, nums: list[int], k: int) -> int:
        heap = []

        for num in nums:
            heapq.heappush(heap, num)

            # Retain only the k largest elements
            if len(heap) > k:
                heapq.heappop(heap)

        return heap[0]