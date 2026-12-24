"""
LC 252 - Meeting Rooms
Pattern: Merge Intervals
Difficulty: Easy

BRUTE FORCE:
- Compare every pair of meetings.
- Return False if any two meetings overlap.

TC: O(N²)
SC: O(1)

OPTIMAL APPROACH:
- Sort intervals by starting time.
- Compare adjacent meetings.
- Return False if the current meeting starts before
  the previous meeting ends.
- Otherwise, return True.

DRY RUN:
Input = [[7,10], [2,4], [3,6]]
Sorted = [[2,4], [3,6], [7,10]]

i = 1
Current start = 3
Previous end = 4

3 < 4 → True
Return False

KEY TAKEAWAYS:
- intervals.sort() sorts by start, then end.
- Comparing adjacent intervals is sufficient after sorting.
- Use < because touching boundaries are allowed.
- Empty and single-element arrays automatically return True.

TC: O(N log N)
SC: O(N) worst case due to Python sorting.
"""

def canAttendMeetings(intervals):
    # Sort meetings by starting time
    intervals.sort()

    for i in range(1, len(intervals)):
        # Check whether adjacent meetings overlap
        if intervals[i][0] < intervals[i-1][1]:
            return False

    return True
