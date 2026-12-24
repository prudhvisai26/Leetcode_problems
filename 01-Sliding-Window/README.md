# 01 — Sliding Window

## 1. Pattern Identification

Sliding Window is useful when dealing with contiguous elements in
an array or string where previous computations can be reused.

| Keywords / Clues | Pattern |
|---|---|
| Contiguous subarray | Sliding Window candidate |
| Substring | Sliding Window candidate |
| Exactly K elements | Fixed-size Window |
| Longest valid substring | Variable-size Window |
| Shortest valid subarray | Variable-size Window |
| Without repeating characters | Window + HashSet / HashMap |
| At most K distinct characters | Window + Frequency Map |
| At most K replacements | Window + Frequency Map |
| Maximum in every window | Window + Monotonic Deque |

---

## 2. Golden Rule

> Expand → Check → Shrink → Update

Before implementing, ask yourself:

1. What information should I maintain?
2. What happens when I expand the window?
3. What makes my window invalid?
4. What happens when I shrink the window?
5. What should I return?

### Important Formulas

```python
window_length = right - left + 1

window_start = right - k + 1

new_sum = previous_sum - outgoing + incoming

replacements = window_length - max_frequency
```

---

## 3. Fixed-Size Sliding Window

### Identification

- Window size K is given.
- Calculate something for every K consecutive elements.
- Previous computations can be reused.

### Approach

1. Add the incoming element.
2. Wait until the window reaches size K.
3. Update the result.
4. Remove the outgoing element.
5. Move the left pointer forward.

### Python Template

```python
left = 0
window_sum = 0
result = float("-inf")

for right in range(len(nums)):
    window_sum += nums[right]

    if right - left + 1 == k:
        result = max(result, window_sum)

        window_sum -= nums[left]
        left += 1

return result
```

### Complexity

- Time: O(N)
- Space: O(1)

### Practice Problems

- [643. Maximum Average Subarray I](https://leetcode.com/problems/maximum-average-subarray-i/)
- [1456. Maximum Number of Vowels](https://leetcode.com/problems/maximum-number-of-vowels-in-a-substring-of-given-length/)
- [567. Permutation in String](https://leetcode.com/problems/permutation-in-string/)
- [438. Find All Anagrams in a String](https://leetcode.com/problems/find-all-anagrams-in-a-string/)

---

## 4. Variable-Size Sliding Window — Longest

### Identification

- Window size is not given.
- Find the longest or maximum-length valid substring.
- Window validity depends on a condition.

### Golden Rule

> Expand right → Shrink while invalid → Update maximum

### Python Template (Pseudocode)

```python
left = 0
result = 0

for right in range(len(s)):

    # Add incoming element

    while window_is_invalid:

        # Remove outgoing element
        left += 1

    result = max(result, right - left + 1)

return result
```

### Practice Problems

- [3. Longest Substring Without Repeating Characters](https://leetcode.com/problems/longest-substring-without-repeating-characters/)
- [424. Longest Repeating Character Replacement](https://leetcode.com/problems/longest-repeating-character-replacement/)
- [904. Fruit Into Baskets](https://leetcode.com/problems/fruit-into-baskets/)
- [1004. Max Consecutive Ones III](https://leetcode.com/problems/max-consecutive-ones-iii/)

---

## 5. Variable-Size Sliding Window — Shortest

### Identification

- Find the minimum-length valid subarray or substring.
- Continue shrinking as long as the window remains valid.

### Golden Rule

> Expand right → Update minimum while valid → Shrink

### Python Template (Pseudocode)

```python
left = 0
result = float("inf")

for right in range(len(nums)):

    # Add incoming element

    while window_is_valid:

        result = min(result, right - left + 1)

        # Remove outgoing element
        left += 1

return result if result != float("inf") else 0
```

### Practice Problems

- [209. Minimum Size Subarray Sum](https://leetcode.com/problems/minimum-size-subarray-sum/)
- [76. Minimum Window Substring](https://leetcode.com/problems/minimum-window-substring/)

---

## 6. Longest vs Shortest

| Property | Longest | Shortest |
|---|---|---|
| Initialize result | 0 | infinity |
| Expand | Right pointer | Right pointer |
| Shrink | While invalid | While valid |
| Update result | After shrinking | Before each removal |
| Function | max() | min() |

---

## 7. How to Identify the Shrinking Condition

The most important question:

> What makes my current window invalid?

| Problem | What to Track | Invalid Condition |
|---|---|---|
| Fixed window of size K | Length | length > k |
| No repeating characters | Frequency | freq[incoming] > 1 |
| At most K distinct characters | Distinct count | distinct > k |
| At most K replacements | Maximum frequency | length - max_freq > k |
| At most K zeros | Zero count | zeros > k |
| Sum at most K (nonnegative) | Running sum | window_sum > k |
| Two types of fruits | Distinct count | distinct > 2 |

---

## 8. How to Derive Formulas

### LC 643 — Maximum Average Subarray

What makes the window complete?

Exactly K elements.

```python
right - left + 1 == k
```

### LC 3 — Longest Substring Without Repeating Characters

What makes the window invalid?

A character appears more than once.

```python
frequency[char] > 1
```

Using a last-seen index dictionary, we can jump directly
past the previous duplicate.

```python
left = max(left, last_seen[char] + 1)
```

Why max()?

To prevent the left pointer from moving backward.

### LC 424 — Longest Repeating Character Replacement

What is the minimum number of replacements required?

```python
s = "AAABBC"

frequency = {
    "A": 3,
    "B": 2,
    "C": 1
}

window_length = 6
max_frequency = 3

replacements = 6 - 3  # 3
```

Keep the most frequent character and replace everything else.

```python
replacements = window_length - max_frequency
```

Invalid condition:

```python
window_length - max_frequency > k
```

### LC 1004 — Max Consecutive Ones III

What makes the window invalid?

More zeros than we are allowed to flip.

```python
zero_count > k
```

### LC 904 — Fruit Into Baskets

What makes the window invalid?

More than two distinct fruit types.

```python
distinct_count > 2
```

---

## 9. Which Data Structure Should I Use?

| Requirement | Data Structure |
|---|---|
| Sum or average | Running sum |
| Unique elements | HashSet |
| Character frequencies | HashMap |
| Last occurrence index | HashMap |
| Count zeros or ones | Integer counter |
| Maximum or minimum in window | Monotonic deque |
| Median in window | Two heaps with deletion handling |

---

## 10. Important Python Operations

### Frequency Map

```python
d = {}

# Add incoming character
d[s[right]] = d.get(s[right], 0) + 1

# Remove outgoing character
d[s[left]] -= 1

# Remove zero-frequency keys when tracking distinct count
if d[s[left]] == 0:
    del d[s[left]]

# Maximum frequency
max_freq = max(d.values(), default=0)

# Number of distinct characters
distinct = len(d)
```

### HashSet

```python
seen = set()

seen.add(s[right])
seen.remove(s[left])

if s[right] in seen:
    pass
```

### Last Seen Dictionary

```python
last_seen = {}

if s[right] in last_seen:
    left = max(left, last_seen[s[right]] + 1)

last_seen[s[right]] = right
```

---

## 11. When to Avoid Standard Sliding Window

| Problem | Consider Instead |
|---|---|
| Subarray Sum Equals K with negative numbers | Prefix Sum + HashMap |
| Shortest subarray with sum ≥ K and negatives | Prefix Sum + Monotonic Deque |
| Longest Increasing Subsequence | DP / Binary Search |
| Generate all subsets | Backtracking |
| Two Sum in an unsorted array | HashMap |
| Shortest path in an unweighted graph | BFS |

Negative numbers do not invalidate every sliding window problem.
They can break sum-based variable windows because expanding
or shrinking may no longer change the sum predictably.

---

## 12. Time and Space Complexity

### Why O(N) despite a nested while loop?

- Right pointer moves forward at most N times.
- Left pointer moves forward at most N times.
- Neither pointer moves backward.

Total pointer movements:

O(N + N) = O(N)

This assumes constant-time window updates and validity checks.

| Approach | Time | Space |
|---|---|---|
| Fixed-size running sum | O(N) | O(1) |
| Sliding Window + HashSet | O(N) average | O(N) |
| Sliding Window + HashMap | O(N) average | O(N) |
| Frequency scan over 26 letters | O(26N) = O(N) | O(26) = O(1) |
| Sliding Window + Monotonic Deque | O(N) | O(K) |

---

## 13. Common Mistakes

- Forgetting +1 in window length.
- Moving the left pointer backward.
- Clearing the entire window when finding a duplicate.
- Using if when repeated shrinking is required.
- Forgetting to decrement outgoing character frequency.
- Counting zero-frequency dictionary keys as distinct.
- Confusing maximum frequency with maximum window length.
- Using max(d) instead of max(d.values()).
- Updating the answer at the wrong time.
- Initializing maximum sum to zero for all-negative arrays.
- Assuming every substring problem requires sliding window.

---

## 14. Interview Explanation Template

"I notice that the problem involves a contiguous portion of
the input. Since consecutive windows share overlapping elements,
I can reuse the previous computation.

I'll maintain two pointers representing the current window.
As I expand the right pointer, I'll update the information
required to determine window validity.

Whenever the window becomes invalid, I'll move the left pointer
forward until validity is restored. Then I'll update the
maximum valid window length.

Since both pointers move forward at most N times and each
update takes constant time, the overall time complexity is O(N)."

---

## 15. Practice Tracker

### Fixed Sliding Window

- [x] LC 643 — Maximum Average Subarray I
- [ ] LC 1456 — Maximum Number of Vowels
- [ ] LC 567 — Permutation in String
- [ ] LC 438 — Find All Anagrams in a String

### Variable Sliding Window

- [x] LC 3 — Longest Substring Without Repeating Characters
- [ ] LC 424 — Longest Repeating Character Replacement (In Progress)
- [ ] LC 904 — Fruit Into Baskets
- [ ] LC 1004 — Max Consecutive Ones III
- [ ] LC 209 — Minimum Size Subarray Sum

### Advanced Sliding Window

- [ ] LC 76 — Minimum Window Substring
- [ ] LC 239 — Sliding Window Maximum
- [ ] LC 480 — Sliding Window Median

---

## Quick Revision — 30 Seconds

- Contiguous elements → Consider Sliding Window.
- Fixed K → Maintain constant window size.
- Longest → Shrink while invalid.
- Shortest → Shrink while valid.
- Duplicates → HashSet or HashMap.
- Replacements → Window length - Maximum frequency.
- Distinct elements → Frequency map with positive counts.
- Window length → Right - Left + 1.
- Both pointers only move forward.
- Always derive the validity condition before coding.

**Remember: Expand → Check → Shrink → Update.**
