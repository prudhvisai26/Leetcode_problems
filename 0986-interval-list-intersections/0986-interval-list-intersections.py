"""
LC 986 - Interval List Intersections
Pattern: Merge Intervals + Two Pointers
Difficulty: Medium

BRUTE FORCE:
- Compare every interval in firstList with every
  interval in secondList.
- Calculate the common boundaries for each pair.
- Append valid intersections to the result.

TC: O(M * N)
SC: O(1) excluding output

OPTIMAL APPROACH:
- Since both lists are already sorted, use two pointers.
- Calculate the intersection using maximum start
  and minimum end.
- If start <= end, append the intersection.
- Move the pointer whose interval ends earlier.
- Continue until either list is exhausted.

DRY RUN:
firstList  = [[1,5], [7,10]]
secondList = [[2,8]]

Initially:
i = 0, j = 0
result = []

Iteration 1:
A = max(1,2) = 2
B = min(5,8) = 5

2 <= 5 → Valid intersection
result = [[2,5]]

5 <= 8 → Increment i

Iteration 2:
A = max(7,2) = 7
B = min(10,8) = 8

7 <= 8 → Valid intersection
result = [[2,5], [7,8]]

10 > 8 → Increment j

secondList exhausted.

Output = [[2,5], [7,8]]

KEY TAKEAWAYS:
- No sorting required.
- Intersection start = max(start1, start2).
- Intersection end = min(end1, end2).
- Valid intersection exists when start <= end.
- Touching boundaries are valid intersections.
- Always move the pointer with the smaller ending.
- If endings are equal, either pointer or both can move.
- Move pointers even when no intersection exists.
- Stop when either list is exhausted.

TC: O(M + N)
SC: O(1) excluding output, O(M + N) including output.
"""

class Solution:
    def intervalIntersection(self, firstList: list[list[int]],
                             secondList: list[list[int]]) -> list[list[int]]:
        i, j = 0, 0
        result = []

        while i < len(firstList) and j < len(secondList):

            # Check whether both intervals overlap
            if (firstList[i][1] >= secondList[j][0] and
                secondList[j][1] >= firstList[i][0]):

                # Calculate common boundaries
                A = max(firstList[i][0], secondList[j][0])
                B = min(firstList[i][1], secondList[j][1])

                result.append([A, B])

            # Move the pointer whose interval ends earlier
            if firstList[i][1] <= secondList[j][1]:
                i += 1
            else:
                j += 1

        return result