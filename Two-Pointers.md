# 02 — Two Pointers

## 1. Pattern Identification

Two Pointers is a technique where we maintain two indices and move
them strategically to eliminate unnecessary comparisons.

| Keywords / Clues | Approach |
|---|---|
| Sorted array + target sum | Opposite pointers |
| Palindrome checking | Opposite pointers |
| Finding pairs or triplets | Sorting + Two Pointers |
| Remove duplicates in-place | Same-direction pointers |
| Move zeros | Read and write pointers |
| Reverse an array | Opposite pointers |
| Merge sorted arrays | Parallel pointers |
| Three distinct categories | Three-way partitioning |
| Maximum container area | Greedy elimination |
| Trapping water | Running maximums |
| Linked list cycle | Fast and slow pointers |

---

## 2. Golden Rule

> Initialize → Compare → Eliminate → Move → Repeat

Before implementing, ask yourself:

1. Where should my pointers start?
2. What information am I comparing?
3. Which pointer should move?
4. Why is it safe to eliminate that element?
5. When should the loop terminate?
6. Does sorting affect the original problem?

---

## 3. Types of Two Pointers

| Type | Initialization | Example |
|---|---|---|
| Opposite Direction | left=0, right=n-1 | Valid Palindrome |
| Same Direction | read=0, write=0 | Remove Duplicates |
| Fast and Slow | slow=head, fast=head | Linked List Cycle |
| Parallel Pointers | i=0, j=0 | Merge Sorted Arrays |
| Three Pointers | low=0, mid=0, high=n-1 | Sort Colors |
| Fixed + Two Pointers | i, left=i+1, right=n-1 | 3Sum |

---

## 4. Sliding Window vs Two Pointers

| Sliding Window | Two Pointers |
|---|---|
| Maintains a contiguous range | Often compares individual elements |
| Tracks sum, frequency or count | Tracks relationships between elements |
| Both pointers usually move forward | Pointers can move in different directions |
| Expand and shrink based on validity | Move based on comparisons |
| Longest substring | Palindrome |
| Maximum average subarray | Two Sum II |

### Recognition Trick

- Need information about the entire range? Consider Sliding Window.
- Need to compare two elements? Consider Two Pointers.
- Can I eliminate candidates based on a comparison? Consider Two Pointers.
- Sliding Window is a specialized form of Two Pointers.

---

## 5. Opposite Direction — Valid Palindrome

### Identification

- Compare characters from both ends.
- Check symmetry.
- Reverse or validate a sequence.

### Approach

1. Initialize left and right at opposite ends.
2. Skip unwanted characters.
3. Compare valid characters.
4. Return False immediately if a mismatch occurs.
5. Move both pointers inward.

### Python Template

```python
def isPalindrome(s):
    left, right = 0, len(s) - 1

    while left < right:

        if not s[left].isalnum():
            left += 1

        elif not s[right].isalnum():
            right -= 1

        elif s[left].lower() != s[right].lower():
            return False

        else:
            left += 1
            right -= 1

    return True
```

### Important Takeaways

- `isalnum()` checks letters and digits.
- `lower()` handles case-insensitive comparison.
- Avoid creating an additional cleaned string.
- Stop when both pointers meet.
- The middle character always matches itself.

**TC:** O(N)  
**SC:** O(1)

### Practice

- [125. Valid Palindrome](https://leetcode.com/problems/valid-palindrome/)

---

## 6. Sorted Array + Target Sum

### Identification

- Sorted array.
- Find a pair satisfying a target.
- Constant extra space required.

### Pointer Movement

| Condition | Action |
|---|---|
| total < target | Increment left |
| total > target | Decrement right |
| total == target | Found answer |

### Python Template

```python
def twoSum(numbers, target):

    left, right = 0, len(numbers) - 1

    while left < right:

        total = numbers[left] + numbers[right]

        if total == target:
            return [left + 1, right + 1]

        elif total < target:
            left += 1

        else:
            right -= 1

    return []
```

### Dry Run

```python
numbers = [1, 2, 4, 6, 8, 9]
target = 12
```

| Left | Right | Sum | Action |
|---:|---:|---:|---|
| 1 | 9 | 10 | left++ |
| 2 | 9 | 11 | left++ |
| 4 | 9 | 13 | right-- |
| 4 | 8 | 12 | Found |

### Why Does This Work?

If the sum is smaller than the target, even pairing the leftmost
element with the largest remaining element is insufficient.

Therefore, the current left element can safely be eliminated.

The opposite reasoning applies when the sum is greater than the target.

**TC:** O(N)  
**SC:** O(1)

### Practice

- [167. Two Sum II](https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/)

---

## 7. Sorting + Two Pointers — 3Sum

### Identification

- Find unique triplets.
- Three elements should satisfy a target.
- Duplicate combinations must be avoided.

### Mathematical Intuition

```python
nums[i] + nums[left] + nums[right] == 0

# Rearranging

nums[left] + nums[right] == -nums[i]
```

Fix one element and reduce 3Sum to Two Sum II.

### Python Template

```python
def threeSum(nums):

    result = []
    nums.sort()

    for i in range(len(nums) - 2):

        if nums[i] > 0:
            break

        # Skip duplicate fixed elements
        if i > 0 and nums[i] == nums[i - 1]:
            continue

        left, right = i + 1, len(nums) - 1

        while left < right:

            total = nums[i] + nums[left] + nums[right]

            if total == 0:

                result.append(
                    [nums[i], nums[left], nums[right]]
                )

                left += 1
                right -= 1

                # Skip duplicate left elements
                while left < right and nums[left] == nums[left - 1]:
                    left += 1

                # Skip duplicate right elements
                while left < right and nums[right] == nums[right + 1]:
                    right -= 1

            elif total > 0:
                right -= 1

            else:
                left += 1

    return result
```

### Duplicate Handling Cheat Sheet

| Pointer | Condition | Action |
|---|---|---|
| i | `i > 0 and nums[i] == nums[i-1]` | continue |
| left | `nums[left] == nums[left-1]` | left++ |
| right | `nums[right] == nums[right+1]` | right-- |

### Important Takeaways

- Sort the array first.
- Fix one element using the outer loop.
- Use two pointers for remaining elements.
- Move both pointers after finding a valid triplet.
- Use while loops to skip consecutive duplicates.
- Always check `left < right` before accessing pointers.
- Break when `nums[i] > 0` for a zero target.
- Do not break at `nums[i] == 0` because `[0,0,0]` is valid.

### K-Sum Relationship

| Problem | Fixed Elements | Remaining Approach | Time |
|---|---:|---|---|
| Two Sum II | 0 | Two Pointers | O(N) |
| 3Sum | 1 | Two Pointers | O(N²) |
| 4Sum | 2 | Two Pointers | O(N³) |
| K-Sum | K-2 | Two Pointers | O(N^(K-1)) |

**TC:** O(N²)  
**SC:** O(N) worst case for Python sorting, excluding output.

### Practice

- [15. 3Sum](https://leetcode.com/problems/3sum/)
- [16. 3Sum Closest](https://leetcode.com/problems/3sum-closest/)
- [18. 4Sum](https://leetcode.com/problems/4sum/)

---

## 8. Same Direction — Read and Write Pointers

### Identification

- Remove elements in-place.
- Remove duplicates.
- Move zeros.
- Maintain relative ordering.

### Approach

- Read pointer examines every element.
- Write pointer determines where the next valid element belongs.
- Increment write only when an element is accepted.

### Python Template

```python
def removeDuplicates(nums):

    write = 0

    for read in range(len(nums)):

        if write == 0 or nums[read] != nums[write - 1]:

            nums[write] = nums[read]
            write += 1

    return write
```

### Dry Run

```python
Input: [1, 1, 2, 2, 3]

Read 1 → Write 1
Read 1 → Skip
Read 2 → Write 2
Read 2 → Skip
Read 3 → Write 3

Valid portion: [1, 2, 3]
Return: 3
```

**TC:** O(N)  
**SC:** O(1)

### Practice

- [26. Remove Duplicates from Sorted Array](https://leetcode.com/problems/remove-duplicates-from-sorted-array/)
- [27. Remove Element](https://leetcode.com/problems/remove-element/)
- [283. Move Zeroes](https://leetcode.com/problems/move-zeroes/)

---

## 9. Three Pointers — Dutch National Flag

### Identification

- Three distinct categories.
- In-place sorting.
- One-pass partitioning.
- Elements belong at the beginning, middle or end.

### Pointer Responsibilities

| Pointer | Responsibility |
|---|---|
| low | Next position for 0 |
| mid | Current unexplored element |
| high | Next position for 2 |

### Maintaining Regions

| Region | Contains |
|---|---|
| Before low | All 0s |
| low to mid-1 | All 1s |
| mid to high | Unexplored elements |
| After high | All 2s |

### Golden Rule

| Condition | Swap | Movement |
|---|---|---|
| nums[mid] == 0 | low ↔ mid | low++, mid++ |
| nums[mid] == 1 | None | mid++ |
| nums[mid] == 2 | mid ↔ high | high-- |

### Python Template

```python
def sortColors(nums):

    low, mid, high = 0, 0, len(nums) - 1

    while mid <= high:

        if nums[mid] == 0:

            nums[low], nums[mid] = nums[mid], nums[low]

            low += 1
            mid += 1

        elif nums[mid] == 1:

            mid += 1

        else:

            nums[mid], nums[high] = nums[high], nums[mid]

            high -= 1
```

### Why Don't We Increment Mid After Swapping With High?

The incoming element from high has not been examined yet.
It could be 0, 1 or 2.

```python
Input: [1, 2, 0]

After swapping mid and high:
[1, 0, 2]

We must examine the incoming 0 again.

Final:
[0, 1, 2]
```

### Why mid <= high?

When mid equals high, one unexplored element still remains.

### Important Takeaways

- Every iteration reduces the unexplored region by one.
- Moving mid after swapping with high may skip an element.
- No additional array is required.
- No explicit return is required for LC 75.

**TC:** O(N)  
**SC:** O(1)

### Practice

- [75. Sort Colors](https://leetcode.com/problems/sort-colors/)

---

## 10. Greedy Two Pointers — Container With Most Water

### Identification

- Maximum area between two boundaries.
- Original positions matter.
- Smaller boundary limits the result.

### Formula

```python
width = right - left

minimum_height = min(height[left], height[right])

area = width * minimum_height
```

### Python Template

```python
def maxArea(height):

    left, right = 0, len(height) - 1
    max_area = 0

    while left < right:

        area = (right - left) * min(
            height[left], height[right]
        )

        max_area = max(max_area, area)

        if height[left] < height[right]:
            left += 1
        else:
            right -= 1

    return max_area
```

### Dry Run

```python
height = [1,8,6,2,5,4,8,3,7]
```

| Left | Right | Minimum Height | Width | Area | Maximum |
|---:|---:|---:|---:|---:|---:|
| 0 | 8 | 1 | 8 | 8 | 8 |
| 1 | 8 | 7 | 7 | 49 | 49 |
| 1 | 7 | 3 | 6 | 18 | 49 |
| 1 | 6 | 8 | 5 | 40 | 49 |
| 1 | 5 | 4 | 4 | 16 | 49 |
| 1 | 4 | 5 | 3 | 15 | 49 |
| 1 | 3 | 2 | 2 | 4 | 49 |
| 1 | 2 | 6 | 1 | 6 | 49 |

**Output:** 49

### Why Move the Shorter Pointer?

- Moving either pointer reduces width.
- Keeping the shorter wall limits the maximum possible height.
- Moving the taller wall cannot improve the current area.
- Moving the shorter wall gives us a chance to increase height.
- When heights are equal, either pointer can move.

### Important Takeaways

- Width = `right - left`.
- Start with maximum possible width.
- Always eliminate the shorter boundary.
- Never sort because original positions determine width.

**TC:** O(N)  
**SC:** O(1)

### Practice

- [11. Container With Most Water](https://leetcode.com/problems/container-with-most-water/)

---

## 11. Running Maximum — Trapping Rain Water

### Identification

- Water trapped between elevations.
- Maximum boundary on both sides.
- Accumulation of water at individual positions.

### Core Formula

```python
water_at_i = min(left_max, right_max) - height[i]
```

Here, both maximums include the current bar.

### Approaches

| Approach | Time | Space |
|---|---|---|
| Brute Force | O(N²) | O(1) |
| Prefix and Suffix Maximums | O(N) | O(N) |
| Two Pointers | O(N) | O(1) |

### Python Template

```python
def trap(height):

    left, right = 0, len(height) - 1
    left_max, right_max = 0, 0
    water = 0

    while left < right:

        if height[left] < height[right]:

            left_max = max(left_max, height[left])

            water += left_max - height[left]

            left += 1

        else:

            right_max = max(right_max, height[right])

            water += right_max - height[right]

            right -= 1

    return water
```

### Dry Run

```python
height = [4, 2, 0, 3, 2, 5]
```

🟫 Building | 🟦 Water | ⬜ Empty

| Height | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|---|
| 5 | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | 🟫 |
| 4 | 🟫 | 🟦 | 🟦 | 🟦 | 🟦 | 🟫 |
| 3 | 🟫 | 🟦 | 🟦 | 🟫 | 🟦 | 🟫 |
| 2 | 🟫 | 🟫 | 🟦 | 🟫 | 🟫 | 🟫 |
| 1 | 🟫 | 🟫 | 🟦 | 🟫 | 🟫 | 🟫 |
| Water | 0 | 2 | 4 | 1 | 2 | 0 |

```python
Total Water = 0 + 2 + 4 + 1 + 2 + 0

Output = 9
```

### Important Takeaways

- Maintain left_max and right_max.
- Process the shorter current boundary.
- Update the maximum before calculating water.
- Accumulate water instead of maintaining maximum area.
- Increasing or decreasing arrays trap zero water.
- Never sort the input array.

**TC:** O(N)  
**SC:** O(1)

### Practice

- [42. Trapping Rain Water](https://leetcode.com/problems/trapping-rain-water/)

---

## 12. Container With Most Water vs Trapping Rain Water

| Property | LC 11 | LC 42 |
|---|---|---|
| Objective | Maximum area | Total trapped water |
| Tracking | Maximum area | Running maximum heights |
| Formula | min(height) × width | min(left_max,right_max) - height[i] |
| Update | max() | += |
| Movement | Shorter boundary | Shorter boundary |
| Time | O(N) | O(N) |
| Space | O(1) | O(1) |

---

## 13. Important Python Operations

### Swapping Elements

```python
nums[left], nums[right] = nums[right], nums[left]
```

### Checking Alphanumeric Characters

```python
s[left].isalnum()
```

### Case-Insensitive Comparison

```python
s[left].lower() == s[right].lower()
```

### Skipping Duplicate Fixed Elements

```python
if i > 0 and nums[i] == nums[i - 1]:
    continue
```

### Skipping Left Duplicates After Moving Left

```python
while left < right and nums[left] == nums[left - 1]:
    left += 1
```

### Skipping Right Duplicates After Moving Right

```python
while left < right and nums[right] == nums[right + 1]:
    right -= 1
```

### Maximum and Minimum Initialization

```python
max_length = 0
min_length = float("inf")

max_sum = float("-inf")
min_sum = float("inf")
```

---

## 14. When to Use < vs <=

| Problem | Condition | Reason |
|---|---|---|
| Valid Palindrome | left < right | Middle character matches itself |
| Two Sum II | left < right | Cannot reuse same element |
| 3Sum | left < right | Requires distinct indices |
| Container With Most Water | left < right | Requires two boundaries |
| Trapping Rain Water | left < right | Last remaining peak traps no water |
| Sort Colors | mid <= high | Last unexplored element must be processed |

---

## 15. Time and Space Complexity

| Problem | Time | Auxiliary Space |
|---|---|---|
| Valid Palindrome | O(N) | O(1) |
| Two Sum II | O(N) | O(1) |
| 3Sum | O(N²) | O(N) |
| 4Sum | O(N³) | O(N) |
| Remove Duplicates | O(N) | O(1) |
| Move Zeroes | O(N) | O(1) |
| Sort Colors | O(N) | O(1) |
| Container With Most Water | O(N) | O(1) |
| Trapping Rain Water | O(N) | O(1) |

Space complexities exclude output storage and include Python's
worst-case auxiliary sorting space.

### Why are most Two Pointer problems O(N)?

- Each pointer moves in only one direction.
- Each pointer moves at most N times per traversal.
- Each comparison takes constant time.

```text
O(N + N) = O(N)
```

For 3Sum, the traversal repeats for every fixed element.

```text
O(N log N) + O(N × N) = O(N²)
```

---

## 16. Common Mistakes

- Forgetting to move pointers after finding a valid pair.
- Using left <= right when distinct elements are required.
- Using mid < high instead of mid <= high in Sort Colors.
- Forgetting to skip duplicate elements in 3Sum.
- Moving both pointers without justification.
- Sorting when original positions matter.
- Confusing distance with window length.
- Incrementing mid after swapping with high.
- Forgetting to update running maximums before calculating water.
- Assuming every Two Pointers problem is O(N).
- Forgetting Python sorting's auxiliary space complexity.
- Forgetting 1-based indexing in Two Sum II.

---

## 17. Interview Explanation Template

"I notice that I can maintain pointers to represent the remaining
candidates and use comparisons to eliminate unnecessary possibilities.

At each step, I'll determine which pointer can safely move without
discarding a potentially better solution.

I'll continue until the pointers meet or the required condition
is satisfied.

Since each pointer moves in one direction and each comparison
takes constant time, a single traversal takes O(N) time and
O(1) auxiliary space."

### Questions to Expect

1. Why did you choose Two Pointers?
2. Why is it safe to move this particular pointer?
3. Can we sort the input array?
4. How do you handle duplicates?
5. What happens when both pointers meet?
6. Can you solve it without additional space?
7. What happens if the input contains negative numbers?
8. What changes if the input is unsorted?
9. What invariant does your algorithm maintain?
10. Can you explain why your solution is correct?

---

## 18. Practice Tracker

### Core Problems

- [x] [125. Valid Palindrome](https://leetcode.com/problems/valid-palindrome/) — Easy
- [x] [167. Two Sum II](https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/) — Medium
- [x] [15. 3Sum](https://leetcode.com/problems/3sum/) — Medium
- [x] [11. Container With Most Water](https://leetcode.com/problems/container-with-most-water/) — Medium
- [x] [75. Sort Colors](https://leetcode.com/problems/sort-colors/) — Medium
- [ ] [18. 4Sum](https://leetcode.com/problems/4sum/) — Medium (Skipped)
- [x] [42. Trapping Rain Water](https://leetcode.com/problems/trapping-rain-water/) — Hard

### Additional Variations

- [ ] [26. Remove Duplicates from Sorted Array](https://leetcode.com/problems/remove-duplicates-from-sorted-array/)
- [ ] [27. Remove Element](https://leetcode.com/problems/remove-element/)
- [ ] [977. Squares of a Sorted Array](https://leetcode.com/problems/squares-of-a-sorted-array/)
- [ ] [16. 3Sum Closest](https://leetcode.com/problems/3sum-closest/)
- [ ] [259. 3Sum Smaller](https://leetcode.com/problems/3sum-smaller/)
- [ ] [713. Subarray Product Less Than K](https://leetcode.com/problems/subarray-product-less-than-k/)
- [ ] [283. Move Zeroes](https://leetcode.com/problems/move-zeroes/)
- [ ] [680. Valid Palindrome II](https://leetcode.com/problems/valid-palindrome-ii/)
- [ ] [881. Boats to Save People](https://leetcode.com/problems/boats-to-save-people/)

---

## Quick Revision — 30 Seconds

| Recognition | Remember |
|---|---|
| Palindrome | Compare opposite ends |
| Sorted pair sum | Smaller sum → left++, larger sum → right-- |
| Unique triplets | Sort + Fix one + Two Pointers |
| Unique quadruplets | Sort + Fix two + Two Pointers |
| Remove duplicates | Read and write pointers |
| Three categories | low, mid, high |
| Maximum container area | Move shorter wall |
| Trapped water | Maintain running maximums |
| Pair distance | right - left |
| Window length | right - left + 1 |
| Duplicate fixed elements | continue |
| Consecutive duplicates | while |
| Original positions matter | Avoid sorting |

---

> **Golden Rule: Initialize → Compare → Eliminate → Move → Repeat**

> **The most important interview question: Why is it safe to move this pointer?**
