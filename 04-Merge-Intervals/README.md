# Pattern 04 — Merge Intervals

## 1. What is the Merge Intervals Pattern?

The Merge Intervals pattern deals with problems involving
overlapping ranges, scheduling, intersections and interval
management.

An interval represents a range between two points.

```python
interval = [start, end]
```

Example:

```python
intervals = [[1,3], [2,6], [8,10], [15,18]]
```

Here, [1,3] and [2,6] overlap and can be merged.

```python
Output = [[1,6], [8,10], [15,18]]
```

### Real-World Applications

- Google Calendar scheduling
- Meeting room allocation
- Employee availability
- Hotel reservations
- CPU scheduling
- Server maintenance windows
- Resource allocation
- Train arrival and departure schedules

---

## 2. How to Identify This Pattern?

Whenever you encounter ranges containing start and end
values, consider interval-based techniques.

| Problem Statement / Keyword | Technique |
|----------------------------|-----------|
| Merge overlapping intervals | Sorting + Merging |
| Conflicting appointments | Overlap Detection |
| Insert a new interval | Three-phase Traversal |
| Common availability | Interval Intersection |
| Minimum meeting rooms | Min Heap / Sweep Line |
| Maximum simultaneous events | Sweep Line |
| Minimum intervals to remove | Greedy |
| Maximum non-overlapping intervals | Greedy |
| Employee free time | Merge Intervals / Heap |
| Calendar booking | Binary Search / Ordered Set |
| Minimum arrows to burst balloons | Greedy |

### Questions to Ask the Interviewer

- Are the intervals already sorted?
- Are existing intervals non-overlapping?
- Are touching boundaries considered overlapping?
- Can intervals contain negative values?
- Can intervals have identical start and end values?
- Can I modify the original input?
- Do I need to return intervals or just a count?
- Can the input be empty?

---

# 3. Types of Interval Relationships

Consider two intervals:

```python
A = [a_start, a_end]
B = [b_start, b_end]
```

## Case 1 — No Overlap

```python
A = [1,3]
B = [5,7]

Output = [[1,3], [5,7]]
```

| Interval | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|----------|---|---|---|---|---|---|---|
| A | 🟦 | 🟦 | 🟦 | | | | |
| B | | | | | 🟩 | 🟩 | 🟩 |

---

## Case 2 — Partial Overlap

```python
A = [1,4]
B = [3,6]

Merged = [1,6]
Intersection = [3,4]
```

| Interval | 1 | 2 | 3 | 4 | 5 | 6 |
|----------|---|---|---|---|---|---|
| A | 🟦 | 🟦 | 🟦 | 🟦 | | |
| B | | | 🟩 | 🟩 | 🟩 | 🟩 |

---

## Case 3 — Complete Containment

```python
A = [1,6]
B = [2,4]

Merged = [1,6]
Intersection = [2,4]
```

| Interval | 1 | 2 | 3 | 4 | 5 | 6 |
|----------|---|---|---|---|---|---|
| A | 🟦 | 🟦 | 🟦 | 🟦 | 🟦 | 🟦 |
| B | | 🟩 | 🟩 | 🟩 | | |

Always use max() when updating the ending of
a merged interval to handle containment.

---

## Case 4 — Touching Boundaries

```python
A = [1,3]
B = [3,5]
```

| Interval | 1 | 2 | 3 | 4 | 5 |
|----------|---|---|---|---|---|
| A | 🟦 | 🟦 | 🟦 | | |
| B | | | 🟩 | 🟩 | 🟩 |

Whether these intervals overlap depends on the problem.

| Problem | Touching Means Overlap? |
|---------|-------------------------|
| LC 252 — Meeting Rooms | No |
| LC 56 — Merge Intervals | Yes |
| LC 57 — Insert Interval | Yes |
| LC 986 — Interval Intersections | Yes |
| LC 435 — Non-overlapping Intervals | No |

---

## Case 5 — Identical Intervals

```python
A = [1,5]
B = [1,5]

Merged = [1,5]
Intersection = [1,5]
```

---

## Case 6 — Chain Overlapping

```python
Input = [[1,3], [2,5], [4,7], [6,9]]

Output = [[1,9]]
```

| Interval | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|----------|---|---|---|---|---|---|---|---|---|
| [1,3] | 🟦 | 🟦 | 🟦 | | | | | | |
| [2,5] | | 🟩 | 🟩 | 🟩 | 🟩 | | | | |
| [4,7] | | | | 🟨 | 🟨 | 🟨 | 🟨 | | |
| [6,9] | | | | | | 🟪 | 🟪 | 🟪 | 🟪 |

Even if the first and last intervals do not directly
overlap, intermediate intervals can connect them.

---

# 4. Important Formulas

## Formula 1 — General Overlap Condition

For closed intervals in any order:

```python
max(a_start, b_start) <= min(a_end, b_end)
```

Alternatively:

```python
a_start <= b_end and b_start <= a_end
```

If touching boundaries are allowed without conflict:

```python
a_start < b_end and b_start < a_end
```

---

## Formula 2 — Overlap After Sorting by Start

When touching boundaries count as overlapping:

```python
current_start <= previous_end
```

When touching boundaries do not count as overlapping:

```python
current_start < previous_end
```

---

## Formula 3 — Merge Two Overlapping Intervals

Take the outer boundaries.

```python
merged_start = min(a_start, b_start)
merged_end = max(a_end, b_end)
```

Example:

```python
A = [1,5]
B = [3,8]

Merged = [1,8]
```

When sorted by starting time, the previous start
is already the smaller starting value.

```python
merged_end = max(previous_end, current_end)
```

---

## Formula 4 — Intersection of Two Intervals

Take the inner boundaries.

```python
intersection_start = max(a_start, b_start)
intersection_end = min(a_end, b_end)

if intersection_start <= intersection_end:
    result.append([intersection_start, intersection_end])
```

Example:

```python
A = [1,5]
B = [3,8]

Intersection = [3,5]
```

---

## Formula 5 — Gap Between Intervals

For sorted, separated intervals:

```python
gap = current_start - previous_end
```

Example:

```python
A = [1,4]
B = [7,9]

gap = 7 - 4
gap = 3
```

For integer-only ranges, the number of missing integers
strictly between the endpoints is gap - 1.

---

## Formula 6 — Minimum Removal

When intervals are sorted by starting time and overlap:

```python
count += 1
previous_end = min(previous_end, current_end)
```

Keep the interval that ends earlier to leave more
room for future intervals.

---

# 5. Formula Cheat Sheet

| Requirement | Formula |
|-------------|---------|
| General closed overlap | max(starts) <= min(ends) |
| Sorted closed overlap | curr_start <= prev_end |
| Meeting conflict | curr_start < prev_end |
| Merge start | min(start1, start2) |
| Merge end | max(end1, end2) |
| Intersection start | max(start1, start2) |
| Intersection end | min(end1, end2) |
| Completely before | curr_end < new_start |
| Completely after | curr_start > new_end |
| Minimum removal | min(prev_end, curr_end) |
| Gap duration | curr_start - prev_end |

### Memory Trick

- Merge → Minimum start and maximum end.
- Intersection → Maximum start and minimum end.
- Remove overlap → Minimum ending.
- Insert interval → Before, Merge, After.
- Scheduling conflict → Compare adjacent intervals after sorting.

---

# 6. Sorting Intervals in Python

## Sort by Starting Time

```python
intervals.sort()
```

Python sorts nested lists lexicographically by default.

```python
intervals = [[7,10], [2,5], [2,4], [1,3]]

intervals.sort()

# [[1,3], [2,4], [2,5], [7,10]]
```

## Sort Only by Starting Time

```python
intervals.sort(key=lambda x: x[0])
```

## Sort by Ending Time

```python
intervals.sort(key=lambda x: x[1])
```

## Sort Without Modifying Original List Order

```python
sorted_intervals = sorted(intervals)
```

This creates a shallow copy of the outer list.

## When to Sort by Start or End?

| Problem | Sorting Preference |
|---------|--------------------|
| Merge Intervals | Start |
| Meeting Rooms | Start |
| Insert Interval | Already sorted |
| Interval Intersection | Already sorted |
| Employee Free Time | Start / Heap |
| Meeting Rooms II | Start |
| Maximum Non-overlapping Meetings | End |
| Minimum Intervals Removal | End or Start with Greedy |
| Minimum Arrows | End |

### Sorting Complexity

- Time Complexity: O(N log N)
- Python sorting auxiliary space: O(N) worst case
- Linear traversal after sorting: O(N)

---

# 7. Important Templates

## Template 1 — Detect Overlapping Intervals

```python
intervals.sort()

for i in range(1, len(intervals)):
    if intervals[i][0] < intervals[i-1][1]:
        return False

return True
```

Use when touching boundaries are allowed without conflict.

---

## Template 2 — Merge Overlapping Intervals

```python
if not intervals:
    return []

intervals.sort()
result = [intervals[0]]

for i in range(1, len(intervals)):
    start, end = intervals[i]

    if start <= result[-1][1]:
        result[-1] = [
            result[-1][0],
            max(result[-1][1], end)
        ]
    else:
        result.append(intervals[i])

return result
```

Always compare with the last merged interval.

---

## Template 3 — Insert Interval

```python
result = []
i = 0
n = len(intervals)

# Before
while i < n and intervals[i][1] < newInterval[0]:
    result.append(intervals[i])
    i += 1

# Merge
while i < n and intervals[i][0] <= newInterval[1]:
    newInterval[0] = min(newInterval[0], intervals[i][0])
    newInterval[1] = max(newInterval[1], intervals[i][1])
    i += 1

result.append(newInterval)

# After
while i < n:
    result.append(intervals[i])
    i += 1

return result
```

This version modifies newInterval.

---

## Template 4 — Interval Intersection

```python
i, j = 0, 0
result = []

while i < len(firstList) and j < len(secondList):
    start = max(firstList[i][0], secondList[j][0])
    end = min(firstList[i][1], secondList[j][1])

    if start <= end:
        result.append([start, end])

    if firstList[i][1] <= secondList[j][1]:
        i += 1
    else:
        j += 1

return result
```

Move the pointer with the smaller ending.

---

## Template 5 — Minimum Interval Removal

```python
if not intervals:
    return 0

intervals.sort()

count = 0
prev_end = intervals[0][1]

for i in range(1, len(intervals)):

    if intervals[i][0] < prev_end:
        count += 1
        prev_end = min(prev_end, intervals[i][1])

    else:
        prev_end = intervals[i][1]

return count
```

Keep the interval with the earlier ending.

---

# 8. Problems Practiced

## Problem 1 — LC 252: Meeting Rooms

**Difficulty:** Easy

[LeetCode Link](https://leetcode.com/problems/meeting-rooms/)

### Problem

Determine whether a person can attend all meetings
without scheduling conflicts.

### Brute Force

- Compare every pair of meetings.
- Return False if any pair overlaps.

TC: O(N²)  
SC: O(1)

### Optimal Approach

- Sort intervals by starting time.
- Compare adjacent meetings.
- Return False if the current meeting starts before
  the previous meeting ends.
- Otherwise, return True.

### Dry Run

```python
Input = [[7,10], [2,4], [3,6]]

Sorted = [[2,4], [3,6], [7,10]]

i = 1
Current start = 3
Previous end = 4

3 < 4 → True

Output = False
```

### Key Takeaways

- Compare adjacent intervals after sorting.
- Touching boundaries are allowed.
- No additional result array is required.
- Empty and single-element arrays return True.

### Code

```python
def canAttendMeetings(intervals):
    # Sort meetings by starting time
    intervals.sort()

    for i in range(1, len(intervals)):

        # Check whether adjacent meetings overlap
        if intervals[i][0] < intervals[i-1][1]:
            return False

    return True
```

TC: O(N log N)  
SC: O(N) worst case due to Python sorting.

---

## Problem 2 — LC 56: Merge Intervals

**Difficulty:** Medium

[LeetCode Link](https://leetcode.com/problems/merge-intervals/)

### Problem

Merge all overlapping intervals and return
the resulting non-overlapping intervals.

### Brute Force

- Compare every pair of intervals.
- Build a graph connecting overlapping intervals.
- Find connected components using DFS or BFS.
- Merge each component using minimum start and maximum end.

TC: O(N²)  
SC: O(N²)

### Optimal Approach

- Sort intervals by starting time.
- Initialize result with the first interval.
- Compare each current interval with the last merged interval.
- If they overlap, update the maximum ending.
- Otherwise, append the current interval.

### Dry Run

```python
Input = [[1,3], [2,6], [8,10], [9,12]]
```

| Current | Comparison | Result |
|---------|------------|--------|
| [1,3] | Initialize | [[1,3]] |
| [2,6] | 2 <= 3 | [[1,6]] |
| [8,10] | 8 > 6 | [[1,6],[8,10]] |
| [9,12] | 9 <= 10 | [[1,6],[8,12]] |

### Why Compare With result[-1]?

```python
intervals = [[1,10], [2,3], [4,5]]
```

After merging the first two intervals:

```python
result = [[1,10]]
```

Comparing [4,5] with [2,3] would incorrectly
indicate no overlap.

Comparing [4,5] with [1,10] correctly identifies
complete containment.

### Key Takeaways

- Compare with the last merged interval.
- Use <= because touching boundaries overlap.
- Use max() to handle complete containment.
- Sorting guarantees the previous start is smaller or equal.

### Code

```python
class Solution:
    def merge(self, intervals: list[list[int]]) -> list[list[int]]:
        # Sort intervals by starting time
        intervals.sort(key=lambda x: x[0])

        result = [intervals[0]]

        for i in range(1, len(intervals)):
            curr_start, curr_end = intervals[i]

            # Merge overlapping intervals
            if curr_start <= result[-1][1]:
                result[-1] = [
                    result[-1][0],
                    max(result[-1][1], curr_end)
                ]

            # Append non-overlapping intervals
            else:
                result.append(intervals[i])

        return result
```

TC: O(N log N)  
SC: O(N) including output and Python sorting.

---

## Problem 3 — LC 57: Insert Interval

**Difficulty:** Medium

[LeetCode Link](https://leetcode.com/problems/insert-interval/)

### Problem

Insert a new interval into an already sorted,
non-overlapping list of intervals.

Merge overlapping intervals whenever necessary.

### Brute Force

- Append newInterval.
- Sort all intervals.
- Apply LC 56 merging logic.

TC: O(N log N) general sorting bound  
SC: O(N)

### Optimal Approach

#### Phase 1 — Before

Append intervals that end before newInterval starts.

```python
intervals[i][1] < newInterval[0]
```

#### Phase 2 — Merge

Merge all overlapping intervals.

```python
intervals[i][0] <= newInterval[1]
```

Update both boundaries using min() and max().

Append newInterval exactly once after merging.

#### Phase 3 — After

Append all remaining intervals directly.

### Dry Run

```python
intervals = [[1,2], [3,5], [6,7], [8,10], [12,16]]
newInterval = [4,8]
```

| Current | Action | newInterval |
|---------|--------|-------------|
| [1,2] | Append directly | [4,8] |
| [3,5] | Merge | [3,8] |
| [6,7] | Merge | [3,8] |
| [8,10] | Merge | [3,10] |
| [12,16] | Append after merged interval | [3,10] |

```python
Output = [[1,2], [3,10], [12,16]]
```

### Why Only One Condition in Phase 2?

The general overlap condition is:

```python
current_start <= new_end and current_end >= new_start
```

Phase 1 already eliminates all intervals satisfying:

```python
current_end < new_start
```

Since existing intervals are sorted and non-overlapping,
the remaining intervals satisfy the other required condition.

Therefore, Phase 2 only needs to check:

```python
current_start <= new_end
```

### Key Takeaways

- Remember: Before, Merge, After.
- No sorting is required.
- Append newInterval outside the second loop.
- All three loops share the same index.
- Each existing interval is processed only once.
- This implementation modifies newInterval.

### Code

```python
class Solution:
    def insert(self, intervals: list[list[int]],
               newInterval: list[int]) -> list[list[int]]:

        result = []
        i = 0
        n = len(intervals)

        # Phase 1: Intervals completely before newInterval
        while i < n and intervals[i][1] < newInterval[0]:
            result.append(intervals[i])
            i += 1

        # Phase 2: Merge overlapping intervals
        while i < n and intervals[i][0] <= newInterval[1]:
            newInterval[0] = min(newInterval[0], intervals[i][0])
            newInterval[1] = max(newInterval[1], intervals[i][1])
            i += 1

        # Append merged interval exactly once
        result.append(newInterval)

        # Phase 3: Append remaining intervals
        while i < n:
            result.append(intervals[i])
            i += 1

        return result
```

TC: O(N)  
SC: O(1) excluding output, O(N) including output.

---

## Problem 4 — LC 986: Interval List Intersections

**Difficulty:** Medium

[LeetCode Link](https://leetcode.com/problems/interval-list-intersections/)

### Problem

Find all intersections between two sorted lists
of closed intervals.

Each list is internally non-overlapping.

### Brute Force

- Compare every interval in the first list with
  every interval in the second list.
- Append valid intersections.

TC: O(M × N)  
SC: O(1) excluding output.

### Optimal Approach

- Initialize two pointers.
- Calculate maximum start and minimum end.
- If start <= end, append the intersection.
- Move the pointer whose interval ends earlier.
- Continue until either list is exhausted.

### Dry Run

```python
firstList = [[1,5], [7,10]]
secondList = [[2,8]]
```

| First | Second | Intersection | Move |
|-------|--------|--------------|------|
| [1,5] | [2,8] | [2,5] | i |
| [7,10] | [2,8] | [7,8] | j |

```python
Output = [[2,5], [7,8]]
```

### Why Move the Smaller Ending?

The interval that ends earlier cannot intersect
any future interval in the opposite list.

The interval that ends later might still intersect
the next interval.

### Key Takeaways

- Intersection uses maximum start and minimum end.
- Touching boundaries are valid intersections.
- Move the pointer with the smaller ending.
- If endings are equal, either pointer or both can move.
- Move pointers even when no intersection exists.
- Stop when either list is exhausted.

### Code

```python
class Solution:
    def intervalIntersection(self, firstList: list[list[int]],
                             secondList: list[list[int]]) -> list[list[int]]:
        i, j = 0, 0
        result = []

        while i < len(firstList) and j < len(secondList):

            # Check whether the intervals overlap
            if (firstList[i][1] >= secondList[j][0] and
                secondList[j][1] >= firstList[i][0]):

                # Calculate common boundaries
                A = max(firstList[i][0], secondList[j][0])
                B = min(firstList[i][1], secondList[j][1])

                result.append([A, B])

            # Move the pointer with the earlier ending
            if firstList[i][1] <= secondList[j][1]:
                i += 1
            else:
                j += 1

        return result
```

### Simplified Intersection Check

```python
start = max(firstList[i][0], secondList[j][0])
end = min(firstList[i][1], secondList[j][1])

if start <= end:
    result.append([start, end])
```

TC: O(M + N)  
SC: O(1) excluding output, O(M + N) including output.

---

## Problem 5 — LC 435: Non-overlapping Intervals

**Difficulty:** Medium

[LeetCode Link](https://leetcode.com/problems/non-overlapping-intervals/)

### Problem

Find the minimum number of intervals to remove
so that all remaining intervals are non-overlapping.

### Brute Force

- Generate all possible subsets after sorting.
- Check which subsets contain non-overlapping intervals.
- Find the maximum number of intervals that can be kept.
- Subtract that count from the total.

TC: O(N × 2^N)  
SC: O(N) using recursion without storing all subsets.

### Optimal Approach — Greedy

- Sort intervals by starting time.
- Initialize prev_end with the first interval's ending.
- If current_start < prev_end, an overlap exists.
- Increment the removal count.
- Keep the interval with the smaller ending.
- Otherwise, update prev_end to the current ending.

### Why Keep the Smaller Ending?

```python
intervals = [[1,10], [2,3], [3,4], [4,5]]
```

#### Choice 1 — Keep [1,10]

```python
Remove [2,3]
Remove [3,4]
Remove [4,5]

Total removals = 3
```

#### Choice 2 — Keep [2,3]

```python
Remove [1,10]

Remaining = [[2,3], [3,4], [4,5]]

Total removals = 1
```

Keeping the interval that ends earlier leaves more
room for future intervals.

### Dry Run

```python
intervals = [[1,10], [2,3], [3,4], [4,5]]
```

| Current | prev_end Before | Overlap | prev_end After | Count |
|---------|-----------------|---------|----------------|-------|
| [1,10] | - | Initialize | 10 | 0 |
| [2,3] | 10 | Yes | 3 | 1 |
| [3,4] | 3 | No | 4 | 1 |
| [4,5] | 4 | No | 5 | 1 |

```python
Output = 1
```

### Key Takeaways

- Use < because touching boundaries are allowed.
- prev_end represents the last kept interval's ending.
- Overlap means one interval must be removed.
- Keep the earlier ending using min().
- No overlap means accepting the current interval.
- No need to physically remove intervals.
- This is a Greedy problem.

### Code — Sort by Starting Time

```python
class Solution:
    def eraseOverlapIntervals(self, intervals: list[list[int]]) -> int:
        # Sort by starting time
        intervals.sort()

        count = 0
        prev_end = intervals[0][1]

        for i in range(1, len(intervals)):

            # Remove one interval and keep the earlier ending
            if intervals[i][0] < prev_end:
                count += 1
                prev_end = min(prev_end, intervals[i][1])

            # Accept the current interval
            else:
                prev_end = intervals[i][1]

        return count
```

### Alternative Approach — Sort by Ending Time

```python
class Solution:
    def eraseOverlapIntervals(self, intervals: list[list[int]]) -> int:
        # Prioritize intervals that finish earlier
        intervals.sort(key=lambda x: x[1])

        prev_end = float("-inf")
        count = 0

        for start, end in intervals:
            if start < prev_end:
                count += 1
            else:
                prev_end = end

        return count
```

TC: O(N log N)  
SC: O(N) worst case due to Python sorting.

---

# 9. Important Python Tricks

## Accessing Interval Boundaries

```python
intervals[i][0]  # Current start
intervals[i][1]  # Current end
```

## Accessing Previous Interval

```python
intervals[i-1][0]  # Previous start
intervals[i-1][1]  # Previous end
```

## Accessing Last Merged Interval

```python
result[-1][0]  # Last merged start
result[-1][1]  # Last merged end
```

## Tuple Unpacking

```python
start, end = intervals[i]
```

## Traversing Intervals Directly

```python
for start, end in intervals:
    print(start, end)
```

## Initializing Result

```python
result = [intervals[0]]
```

Use this only when the input is guaranteed to be non-empty.

## Handling Empty Input

```python
if not intervals:
    return []
```

## Avoiding Unintentional Input Modification

```python
result.append(intervals[i].copy())
```

Appending the original inner list creates a shared reference.

---

# 10. Common Mistakes

| Mistake | Correct Approach |
|---------|------------------|
| Forgetting to sort unsorted intervals | Sort before traversal when required |
| Using <= for Meeting Rooms | Use < |
| Using < for Merge Intervals | Use <= |
| Comparing with previous input in LC 56 | Compare with result[-1] |
| Directly replacing merged end | Use max() |
| Using max() for minimum removals | Use min() |
| Sorting an already sorted input unnecessarily | Use existing order |
| Appending newInterval inside the merging loop | Append once after merging |
| Forgetting remaining intervals in LC 57 | Process Phase 3 |
| Moving the larger ending pointer in LC 986 | Move smaller ending pointer |
| Forgetting to move pointers when no intersection exists | Always advance a pointer |
| Assuming merging and intersection use the same formula | Outer vs inner boundaries |
| Assuming Python sort uses O(1) memory | O(N) worst-case auxiliary space |
| Forgetting that inner lists are mutable | Copy when required |
| Forgetting negative values | Initialize boundaries carefully |

---

# 11. Edge Cases Checklist

- [ ] Empty interval list
- [ ] Single interval
- [ ] Identical intervals
- [ ] Completely overlapping intervals
- [ ] Completely non-overlapping intervals
- [ ] Partially overlapping intervals
- [ ] Touching boundaries
- [ ] Complete containment
- [ ] Chain overlapping
- [ ] Same starting times
- [ ] Same ending times
- [ ] Negative boundaries
- [ ] Zero-length intervals when allowed
- [ ] Unsorted input
- [ ] Already sorted input
- [ ] Insert at beginning
- [ ] Insert at end
- [ ] New interval covers every existing interval
- [ ] One interval intersects multiple intervals
- [ ] One empty list during intersection

---

# 12. Complexity Cheat Sheet

| Problem | Time | Auxiliary Space | Output Space |
|---------|------|-----------------|--------------|
| LC 252 — Meeting Rooms | O(N log N) | O(N) | O(1) |
| LC 56 — Merge Intervals | O(N log N) | O(N) | O(N) |
| LC 57 — Insert Interval | O(N) | O(1) | O(N) |
| LC 986 — Interval Intersections | O(M + N) | O(1) | O(M + N) |
| LC 435 — Non-overlapping Intervals | O(N log N) | O(N) | O(1) |

Auxiliary space includes Python's worst-case sorting memory.

---

# 13. When to Use Which Pattern?

| Requirement | Pattern |
|-------------|---------|
| Detect whether meetings conflict | Sorting + Adjacent Comparison |
| Combine overlapping ranges | Merge Intervals |
| Insert into sorted ranges | Three-phase Traversal |
| Find common ranges between two lists | Two Pointers |
| Minimize intervals removed | Greedy |
| Maximize number of meetings attended | Greedy |
| Find minimum meeting rooms | Min Heap / Sweep Line |
| Find maximum concurrent events | Sweep Line |
| Find employee free time | Merge Intervals / Heap |
| Find smallest interval containing queries | Sorting + Min Heap |
| Handle repeated calendar bookings | Ordered Set / Binary Search |
| Track changes in capacity over time | Difference Array / Prefix Sum |

---

# 14. Interview Follow-Up Questions

1. Why is sorting necessary for merging intervals?
2. Can you merge intervals without additional output storage?
3. What changes if intervals are already sorted?
4. How do you handle touching boundaries?
5. Why do we compare with the last merged interval?
6. Why does max() handle complete containment?
7. Why does LC 57 require only one overlap condition in Phase 2?
8. Why do three while loops in LC 57 still take O(N)?
9. Why move the smaller ending pointer in LC 986?
10. What happens when both ending values are equal?
11. Why is keeping the earlier ending optimal in LC 435?
12. Can we solve LC 435 by sorting by ending time?
13. How would you return the actual removed intervals?
14. How would you calculate the minimum meeting rooms required?
15. How would you find free time across multiple calendars?
16. How would you support intervals arriving as a stream?

---

# 15. Practice Tracker

## Completed Problems

- [x] [LC 252 — Meeting Rooms](https://leetcode.com/problems/meeting-rooms/) — Easy
- [x] [LC 56 — Merge Intervals](https://leetcode.com/problems/merge-intervals/) — Medium
- [x] [LC 57 — Insert Interval](https://leetcode.com/problems/insert-interval/) — Medium
- [x] [LC 986 — Interval List Intersections](https://leetcode.com/problems/interval-list-intersections/) — Medium
- [x] [LC 435 — Non-overlapping Intervals](https://leetcode.com/problems/non-overlapping-intervals/) — Medium

## Additional Problems for Revision

| Problem | Difficulty | Additional Concept |
|---------|------------|--------------------|
| [LC 253 — Meeting Rooms II](https://leetcode.com/problems/meeting-rooms-ii/) | Medium | Min Heap |
| [LC 759 — Employee Free Time](https://leetcode.com/problems/employee-free-time/) | Hard | Merge + Heap |
| [LC 729 — My Calendar I](https://leetcode.com/problems/my-calendar-i/) | Medium | Binary Search |
| [LC 731 — My Calendar II](https://leetcode.com/problems/my-calendar-ii/) | Medium | Overlap Tracking |
| [LC 732 — My Calendar III](https://leetcode.com/problems/my-calendar-iii/) | Hard | Sweep Line |
| [LC 452 — Minimum Number of Arrows](https://leetcode.com/problems/minimum-number-of-arrows-to-burst-balloons/) | Medium | Greedy |
| [LC 1094 — Car Pooling](https://leetcode.com/problems/car-pooling/) | Medium | Difference Array |
| [LC 1851 — Minimum Interval to Include Each Query](https://leetcode.com/problems/minimum-interval-to-include-each-query/) | Hard | Heap + Offline Queries |
| [LC 1288 — Remove Covered Intervals](https://leetcode.com/problems/remove-covered-intervals/) | Medium | Sorting |
| [LC 2406 — Divide Intervals Into Minimum Number of Groups](https://leetcode.com/problems/divide-intervals-into-minimum-number-of-groups/) | Medium | Heap / Sweep Line |

---

# 16. Final Revision Before Interview

| Problem | Compare With | Condition | Action |
|---------|--------------|-----------|--------|
| Meeting Rooms | Previous interval | start < prev_end | Return False |
| Merge Intervals | Last merged interval | start <= last_end | Update maximum end |
| Insert Interval | New interval | start <= new_end after Phase 1 | Update min and max |
| Interval Intersection | Two current intervals | max(starts) <= min(ends) | Append intersection |
| Non-overlapping Intervals | Last kept ending | start < prev_end | Increment count and keep minimum end |

---

# 17. Final Memory Trick

## Merge Intervals

- Sort by start.
- Compare with the last merged interval.
- Keep the maximum ending.

## Insert Interval

- Before.
- Merge.
- After.

## Interval Intersection

- Maximum start.
- Minimum end.
- Move the smaller ending.

## Meeting Rooms

- Sort.
- Compare adjacent intervals.
- Return False on conflict.

## Non-overlapping Intervals

- Sort.
- Count conflicts.
- Keep the smaller ending.

---

> Merge takes outer boundaries.
>
> Intersection takes inner boundaries.
>
> Greedy removal keeps the earlier ending.
>
> Insertion follows Before, Merge, After.
>
> Always clarify whether touching boundaries overlap.
