import heapq
from collections import defaultdict

# LeetCode 347 - Top K Frequent Elements
# Difficulty: Medium
# Pattern: HashMap + Min Heap / Bucket Sort

# ============================================================
# 1. BRUTE FORCE APPROACH - HASHMAP + SORTING
# ============================================================
# 1. Create a dictionary to store element frequencies.
# 2. Traverse the array and calculate frequencies.
# 3. Sort the dictionary items by frequency in descending order.
# 4. Extract the first k elements.
# 5. Return the result.
#
# Time Complexity: O(n + m log m)
# Space Complexity: O(m)
#
# n = Total number of elements
# m = Number of unique elements
#
# Drawback:
# Sorting all unique elements is unnecessary when we only
# need the k most frequent elements.

# ============================================================
# 2. APPROACH 1 - HASHMAP + FIXED-SIZE MIN HEAP
# ============================================================
# 1. Calculate the frequency of every element.
# 2. Initialize an empty Min Heap.
# 3. Traverse the frequency dictionary.
# 4. Push (frequency, number) into the heap.
# 5. Whenever heap size exceeds k, remove the minimum frequency.
# 6. Extract only the numbers from the remaining tuples.
#
# Why Min Heap?
# We want to retain the k most frequent elements.
# Therefore, we remove the least frequent element whenever
# the heap size exceeds k.
#
# Why (frequency, number)?
# Python compares tuples using the first element.
# Frequency determines the priority.
#
# Important Formulas:
# Insert          = heapq.heappush(heap, (count, num))
# Remove Minimum  = heapq.heappop(heap)
# Heap Condition  = len(heap) > k
# Extract Numbers = [num for count, num in heap]
#
# Time Complexity: O(n + m log(k + 1))
# Space Complexity: O(m + k) = O(m)

# ============================================================
# 3. APPROACH 2 - BUCKET SORT (OPTIMAL)
# ============================================================
# 1. Calculate the frequency of every element.
# 2. Create n + 1 empty buckets.
# 3. Use frequency as the bucket index.
# 4. Store numbers having the same frequency together.
# 5. Traverse the buckets from highest to lowest frequency.
# 6. Append elements to the result.
# 7. Return immediately when the result contains k elements.
#
# Why n + 1 buckets?
# The maximum possible frequency of any element is n.
# We need indices from 0 to n.
#
# Important Formulas:
# Create Buckets = [[] for _ in range(n + 1)]
# Store Element  = buckets[count].append(num)
# Traverse       = range(n, 0, -1)
# Stop Condition = len(res) == k
#
# Time Complexity: O(n)
# Space Complexity: O(n)
#
# Why is the nested loop O(n)?
# The outer loop visits at most n buckets.
# Every unique element appears in exactly one bucket.
# Total operations = O(n + m) = O(n).

# ============================================================
# 4. DRY RUN - BOTH APPROACHES
# ============================================================
# Input: nums = [1,1,1,2,2,3], k = 2
#
# Frequency Dictionary:
# {1:3, 2:2, 3:1}
#
# ------------------------------------------------------------
# APPROACH 1 - MIN HEAP
# ------------------------------------------------------------
#
# Tuple | After Insertion       | Removed | Final Heap
# ------|-----------------------|---------|---------------
# (3,1) | [(3,1)]               |   -     | [(3,1)]
# (2,2) | [(2,2),(3,1)]         |   -     | [(2,2),(3,1)]
# (1,3) | [(1,3),(3,1),(2,2)]   | (1,3)   | [(2,2),(3,1)]
#
# Extract numbers from heap.
# Output: [2,1]
#
# ------------------------------------------------------------
# APPROACH 2 - BUCKET SORT
# ------------------------------------------------------------
#
# Frequency | Bucket
# ----------|--------
#     0     | []
#     1     | [3]
#     2     | [2]
#     3     | [1]
#     4     | []
#     5     | []
#     6     | []
#
# Traverse from highest frequency to lowest.
#
# Index | Bucket | Result
# ------|--------|--------
#   6   | []     | []
#   5   | []     | []
#   4   | []     | []
#   3   | [1]    | [1]
#   2   | [2]    | [1,2]
#
# len(res) == k
# Output: [1,2]
#
# Both outputs are valid because order does not matter.

# ============================================================
# 5. EDGE CASES
# ============================================================
# Single element:
# nums = [1], k = 1 -> [1]
#
# All elements are identical:
# nums = [5,5,5,5], k = 1 -> [5]
#
# Negative elements:
# nums = [-1,-1,-2,-2,-2,3], k = 2 -> [-2,-1]
#
# All unique elements requested:
# nums = [1,2,3], k = 3 -> [1,2,3]
#
# Multiple elements with the same frequency:
# nums = [1,1,2,2,3], k = 2 -> [1,2]
#
# K equals 1:
# nums = [4,4,4,2,2,1], k = 1 -> [4]

# ============================================================
# 6. KEY TAKEAWAYS
# ============================================================
# - Top K problems suggest a fixed-size heap.
# - Frequency-based problems suggest a HashMap.
# - Top K Frequent Elements -> HashMap + Min Heap.
# - Store (frequency, number) to prioritize frequency.
# - Remove the least frequent element when size exceeds k.
# - Bucket Sort works because frequencies are bounded by n.
# - Frequency becomes the index in Bucket Sort.
# - Multiple numbers can have the same frequency.
# - Traverse buckets backwards to obtain highest frequencies.
# - Return immediately after collecting k elements.
# - Bucket Sort satisfies the linear-time follow-up.
#
# Memory Trick:
# Min Heap   -> Keep the most frequent by removing the least.
# Bucket Sort -> Frequency is the index, numbers are the values.

# ============================================================
# 7. IMPLEMENTATION
# ============================================================

# ------------------------------------------------------------
# APPROACH 1 - HASHMAP + MIN HEAP
# Time: O(n + m log(k + 1)) | Space: O(m)
# ------------------------------------------------------------

class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        count = defaultdict(int)
        heap = []

        for num in nums:
            count[num] += 1

        for num, freq in count.items():
            heapq.heappush(heap, (freq, num))

            # Retain only the k most frequent elements
            if len(heap) > k:
                heapq.heappop(heap)

        return [num for freq, num in heap]


# ------------------------------------------------------------
# APPROACH 2 - BUCKET SORT (OPTIMAL)
# Time: O(n) | Space: O(n)
# ------------------------------------------------------------

class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        count = defaultdict(int)
        freq = [[] for _ in range(len(nums) + 1)]
        res = []

        for num in nums:
            count[num] += 1

        # Group numbers using frequency as the bucket index
        for num, c in count.items():
            freq[c].append(num)

        # Traverse from highest to lowest frequency
        for i in range(len(freq) - 1, 0, -1):
            for num in freq[i]:
                res.append(num)

                if len(res) == k:
                    return res

        return res