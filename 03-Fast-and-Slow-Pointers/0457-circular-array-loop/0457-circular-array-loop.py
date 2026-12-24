"""
BRUTE FORCE:
- Start from every index.
- Maintain a visited set for each traversal.
- Check for repeated indices, consistent direction and cycle length > 1.

TC: O(N²)
SC: O(N)

OPTIMAL APPROACH:
- Use Floyd's Fast and Slow Pointer algorithm.
- Maintain the original direction throughout traversal.
- Move slow one step and fast two steps.
- If pointers meet, reject self-loops and return True otherwise.
- Mark unsuccessful paths as zero to avoid repeated traversal.

DRY RUN:
nums = [2, -1, 1, 2, 2]
n = 5

Index:  0   1   2   3   4
Value:  2  -1   1   2   2

Starting index = 0

Iteration     Slow     Fast
Initial         0        0
1               2        3
2               3        2
3               0        0

Cycle: 0 → 2 → 3 → 0

All positive directions.
Cycle length = 3.
Return True.

KEY TAKEAWAYS:
- Circular index = (i + nums[i]) % n
- Same direction = d * nums[i] > 0
- Opposite direction = d * nums[i] < 0
- Already visited = nums[i] == 0
- Self-loop = i == help(i)
- Validate both steps of fast pointer.
- Save next index before marking current index as zero.
- Marking visited elements prevents O(N²) traversal.

TC: O(N)
SC: O(1)
"""


class Solution:
    def circularArrayLoop(self, nums: list[int]) -> bool:
        n = len(nums)

        # Calculate next index using circular traversal
        def help(i):
            return (i + nums[i]) % n

        for i in range(n):
            if nums[i] == 0:
                continue

            slow = i
            fast = i
            d = nums[i]  # Original direction

            while True:
                # Check direction and previously visited elements
                if d * nums[slow] <= 0:
                    break
                if d * nums[fast] <= 0:
                    break
                if d * nums[help(fast)] <= 0:
                    break

                slow = help(slow)
                fast = help(help(fast))

                if slow == fast:
                    # Reject single-element cycles
                    if slow == help(slow):
                        break
                    return True

            # Mark unsuccessful path as visited
            curr = i
            while d * nums[curr] > 0:
                nxt = help(curr)
                nums[curr] = 0
                curr = nxt

        return False


