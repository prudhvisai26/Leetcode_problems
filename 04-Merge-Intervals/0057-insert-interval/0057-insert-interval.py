"""
LC 57 - Insert Interval
Pattern: Merge Intervals
Difficulty: Medium

BRUTE FORCE:
- Append newInterval to the existing intervals.
- Sort intervals by starting time.
- Apply the same merging logic as LC 56.

TC: O(N log N) general sorting bound
SC: O(N)

OPTIMAL APPROACH:
- Since intervals are already sorted and non-overlapping,
  we can process them in a single traversal.

Phase 1 - Before:
- Append all intervals ending before newInterval starts.

Phase 2 - Merge:
- Merge overlapping intervals by updating newInterval
  using the minimum start and maximum end.
- Append the updated newInterval only once.

Phase 3 - After:
- Append all remaining intervals directly.

DRY RUN:
intervals = [[1,2], [3,5], [6,7], [8,10], [12,16]]
newInterval = [4,8]

Phase 1:
[1,2] → 2 < 4 → Append
result = [[1,2]]

Phase 2:
[3,5]  → 3 <= 8 → newInterval = [3,8]
[6,7]  → 6 <= 8 → newInterval = [3,8]
[8,10] → 8 <= 8 → newInterval = [3,10]
[12,16] → 12 <= 10 → False, exit loop

Append newInterval:
result = [[1,2], [3,10]]

Phase 3:
Append [12,16]

Output = [[1,2], [3,10], [12,16]]

KEY TAKEAWAYS:
- Remember: Before → Merge → After.
- No sorting is required because input is already sorted.
- Phase 1 eliminates intervals completely before newInterval.
- Phase 2 only needs to check current_start <= new_end
  because Phase 1 already handles the other condition.
- Use min() for start and max() for end.
- Append newInterval outside the second while loop.
- All three loops share the same index, so each interval
  is processed only once.
- This implementation modifies the original newInterval.

TC: O(N)
SC: O(1) auxiliary space, O(N) including output.
"""

class Solution:
    def insert(self, intervals: list[list[int]], newInterval: list[int]) -> list[list[int]]:
        result = []
        i = 0
        n = len(intervals)

        # Phase 1: Append intervals completely before newInterval
        while i < n and intervals[i][1] < newInterval[0]:
            result.append(intervals[i])
            i += 1

        # Phase 2: Merge all overlapping intervals
        while i < n and intervals[i][0] <= newInterval[1]:
            newInterval[0] = min(newInterval[0], intervals[i][0])
            newInterval[1] = max(newInterval[1], intervals[i][1])
            i += 1

        # Append the merged interval only once
        result.append(newInterval)

        # Phase 3: Append remaining intervals
        while i < n:
            result.append(intervals[i])
            i += 1

        return result