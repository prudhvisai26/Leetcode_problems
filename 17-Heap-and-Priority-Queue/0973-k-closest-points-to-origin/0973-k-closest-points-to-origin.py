import heapq

# LeetCode 973 - K Closest Points to Origin
# Difficulty: Medium
# Pattern: Heap / Priority Queue - Fixed-Size Max Heap

# ============================================================
# 1. BRUTE FORCE APPROACH - SORTING
# ============================================================
# 1. Traverse every point in the input array.
# 2. Calculate the squared distance from the origin.
# 3. Sort all points based on their squared distances.
# 4. Return the first k points.
#
# Distance Formula:
# distance = sqrt(x² + y²)
#
# Since we only need to compare distances, we can ignore
# the square root and directly use x² + y².
#
# Time Complexity: O(n log n)
# Space Complexity: O(n) worst case for Python sorting
#
# Drawback:
# Sorting all points is unnecessary when we only need
# the k closest points.

# ============================================================
# 2. OPTIMAL HEAP APPROACH - FIXED-SIZE MAX HEAP
# ============================================================
# 1. Initialize an empty heap.
# 2. Traverse every point and extract x and y coordinates.
# 3. Calculate the squared distance using x*x + y*y.
# 4. Push (-distance, x, y) into the heap.
# 5. Whenever the heap size exceeds k, remove the farthest point.
# 6. Extract the original coordinates from the remaining heap.
#
# Why Max Heap?
# We want to retain the k smallest distances.
# Therefore, whenever the heap exceeds size k,
# we discard the point with the largest distance.
#
# Why Negative Distance?
# Python's standard heapq operations implement a Min Heap.
# Negating the distance simulates a Max Heap.
#
# Important Formulas:
# Squared Distance = x*x + y*y
# Insert Point     = heapq.heappush(heap, (-distance, x, y))
# Remove Farthest  = heapq.heappop(heap)
# Heap Condition   = len(heap) > k
# Extract Points   = [[x, y] for _, x, y in heap]
#
# Time Complexity: O(n log(k + 1))
# Space Complexity: O(k)

# ============================================================
# 3. DRY RUN
# ============================================================
# Input: points = [[3,3],[5,-1],[-2,4]], k = 2
#
# Point   | Calculation | Distance² | Heap Entry
# --------|-------------|-----------|-------------
# [3,3]   | 9 + 9       |    18     | (-18,3,3)
# [5,-1]  | 25 + 1      |    26     | (-26,5,-1)
# [-2,4]  | 4 + 16      |    20     | (-20,-2,4)
#
# Iteration 1:
# Insert (-18,3,3)
# Heap = [(-18,3,3)]
#
# Iteration 2:
# Insert (-26,5,-1)
# Heap = [(-26,5,-1), (-18,3,3)]
#
# Iteration 3:
# Insert (-20,-2,4)
# Heap = [(-26,5,-1), (-18,3,3), (-20,-2,4)]
#
# len(heap) > k
# Remove (-26,5,-1) because it is the farthest point.
#
# Final Heap = [(-20,-2,4), (-18,3,3)]
#
# Output: [[-2,4],[3,3]]

# ============================================================
# 4. EDGE CASES
# ============================================================
# Single point:
# points = [[1,2]], k = 1 -> [[1,2]]
#
# Point at origin:
# points = [[0,0],[3,4]], k = 1 -> [[0,0]]
#
# Negative coordinates:
# points = [[-2,-3],[4,5]], k = 1 -> [[-2,-3]]
#
# K equals number of points:
# points = [[1,2],[3,4]], k = 2 -> [[1,2],[3,4]]
#
# Equal distances among selected points:
# points = [[1,1],[-1,-1],[5,5]], k = 2
# Output: [[1,1],[-1,-1]]
#
# Large coordinates:
# points = [[10000,10000],[1,1]], k = 1 -> [[1,1]]

# ============================================================
# 5. KEY TAKEAWAYS
# ============================================================
# - K closest points -> K smallest distances -> Max Heap.
# - Calculate squared distance to avoid unnecessary square roots.
# - Negate only the distance, not the coordinates.
# - Store (-distance, x, y) to preserve original coordinates.
# - Remove the farthest point whenever heap size exceeds k.
# - Use tuple unpacking to extract the original coordinates.
# - The final heap does not need to be sorted.
# - The answer can be returned in any order.
#
# Memory Trick:
# K Largest  -> Min Heap -> Remove the smallest.
# K Smallest -> Max Heap -> Remove the largest.
# K Closest  -> Max Heap -> Remove the farthest.

# ============================================================
# 6. IMPLEMENTATION
# ============================================================

class Solution:
    def kClosest(self, points: list[list[int]], k: int) -> list[list[int]]:
        heap = []

        for x, y in points:
            distance = x * x + y * y

            # Negate distance to simulate a Max Heap
            heapq.heappush(heap, (-distance, x, y))

            if len(heap) > k:
                heapq.heappop(heap)

        return [[x, y] for _, x, y in heap]