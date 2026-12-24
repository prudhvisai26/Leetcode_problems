# Pattern 05 — Arrays and Strings

## 📚 Table of Contents

- [Part 1 — Arrays and Hashing](#part-1--arrays-and-hashing)
- Part 2 — Prefix Sum and Difference Array
- Part 3 — Kadane's Algorithm
- Part 4 — Matrix Manipulation
- Part 5 — String Manipulation and Parsing

---

# Part 1 — Arrays and Hashing

## 🎯 Concepts Covered

- [x] Array Fundamentals
- [x] HashMap and HashSet
- [x] Frequency Counting
- [x] Complement Lookup
- [x] Grouping Using Custom Keys
- [x] Hashable and Immutable Keys
- [x] Duplicate Detection
- [x] Longest Consecutive Sequence
- [x] Prefix and Suffix Products
- [x] Python Counter and defaultdict
- [x] Constraint Tracking Using HashSets
- [x] Composite Keys Using Tuples
- [x] Matrix Sub-box Identification
- [x] Swap and Pop Technique
- [x] Randomized Set Design

---

## 1. What is Hashing?

Hashing is a technique used to efficiently store and retrieve
information using keys.

It is particularly useful when repeated searching, counting,
grouping or duplicate detection is required.

### Example

```python
nums = [10, 20, 30, 40, 50]
```

Searching in a list:

```python
40 in nums  # O(N)
```

Searching in a HashSet:

```python
seen = set(nums)

40 in seen  # O(1) average
```

Creating the HashSet takes O(N) average time and O(N) space.

### Core Intuition

Whenever we repeatedly search for previously encountered
information, consider storing that information in a HashMap
or HashSet.

---

## 2. Array vs HashMap vs HashSet

| Operation | List | HashMap | HashSet |
|-----------|------|---------|---------|
| Access by index | O(1) | N/A | N/A |
| Search by value | O(N) | O(N) | O(1) avg |
| Search by key | N/A | O(1) avg | N/A |
| Insert | O(1) amortized append | O(1) avg | O(1) avg |
| Delete arbitrary element by value/key | O(N) | O(1) avg | O(1) avg |
| Remove last list element | O(1) amortized | N/A | N/A |
| Allows duplicates | Yes | Unique keys | No |
| Stores key-value pairs | No | Yes | No |
| Random access by position | Yes | No | No |

### When to Use Which?

| Requirement | Data Structure |
|-------------|----------------|
| Check whether an element exists | HashSet |
| Count occurrences | HashMap |
| Store element indices | HashMap |
| Group similar elements | HashMap of Lists |
| Store unique elements | HashSet |
| Access elements by position | List |
| Maintain multiple constraints | HashSet of Tuples |
| Fixed lowercase alphabet | Frequency Array |
| Fast lookup and random access | HashMap + List |

---

## 3. How to Identify the Hashing Pattern

| Problem Statement / Keyword | Technique |
|----------------------------|-----------|
| Find duplicate elements | HashSet |
| Count occurrences | Frequency Map |
| Find unique elements | HashSet |
| Find a pair with target sum | Complement Lookup |
| Group similar elements | Custom HashMap Keys |
| Find anagrams | Character Frequency |
| First non-repeating character | Frequency Map |
| Find consecutive elements | HashSet |
| Find last occurrence | Index Mapping |
| Subarray sum equals K | Prefix Sum + HashMap |
| Most frequent elements | HashMap + Heap / Bucket Sort |
| One-to-one relationships | Bidirectional Mapping |
| Validate multiple constraints | Composite Keys |
| Constant-time random access and deletion | HashMap + List |

### Questions to Ask Yourself

- Am I repeatedly searching through the array?
- Can I eliminate a nested loop?
- Can I store previously encountered information?
- Do I need frequency, index or existence?
- Can multiple elements be represented by a common key?
- Does the order of elements matter?
- Can I trade extra space for faster execution?
- Can I reuse previously calculated information?

---

# 4. Important Hashing Variations

## Variation 1 — Existence Checking

Use a HashSet when only the existence of an element matters.

### Template

```python
seen = set()

for num in nums:
    if num in seen:
        return True

    seen.add(num)

return False
```

### Example

```python
nums = [1, 2, 3, 2, 4]
```

| Current | Already Present | Seen |
|---------|-----------------|------|
| 1 | No | {1} |
| 2 | No | {1,2} |
| 3 | No | {1,2,3} |
| 2 | Yes | Return True |

### Shortcut

```python
len(nums) != len(set(nums))
```

TC: O(N) average  
SC: O(N)

---

## Variation 2 — Frequency Counting

Use a HashMap when the number of occurrences matters.

### Method 1 — Normal Dictionary

```python
d = {}

for num in nums:
    d[num] = d.get(num, 0) + 1
```

### Method 2 — defaultdict

```python
from collections import defaultdict

d = defaultdict(int)

for num in nums:
    d[num] += 1
```

### Method 3 — Counter

```python
from collections import Counter

d = Counter(nums)
```

### Example

```python
s = "aabbacc"

# Output
{'a': 3, 'b': 2, 'c': 2}
```

### Important Formula

```python
frequency[x] = frequency.get(x, 0) + 1
```

### Understanding get()

```python
d.get(key, default_value)
```

- Returns the existing value if the key exists.
- Returns the default value if the key is absent.
- Does not automatically insert a missing key.

TC: O(N) average  
SC: O(K), where K is the number of distinct elements.

---

## Variation 3 — Complement Lookup

Use this technique when two elements must satisfy
a mathematical relationship.

### Example

```python
nums = [2, 7, 11, 15]
target = 9
```

### Mathematical Intuition

```text
a + b = target

b = target - a
```

### Formula

```python
complement = target - current
```

### Template

```python
d = {}

for i, num in enumerate(nums):
    complement = target - num

    if complement in d:
        return [d[complement], i]

    d[num] = i
```

### Dry Run

| Index | Number | Complement | Dictionary Before Lookup |
|-------|--------|------------|--------------------------|
| 0 | 2 | 7 | {} |
| 1 | 7 | 2 | {2:0} |

```python
Output = [0, 1]
```

### Why Check Before Inserting?

```python
nums = [3, 3]
target = 6
```

Inserting before checking could incorrectly use
the same index twice.

### Other Complement Formulas

| Relationship | Required Lookup |
|--------------|-----------------|
| a + b = k | k - a |
| a - b = k | a - k |
| a XOR b = k | a ^ k |
| a * b = k | k // a with zero and divisibility checks |

TC: O(N) average  
SC: O(N)

---

## Variation 4 — Index Mapping

Use a dictionary to remember where an element occurred.

### Store Last Occurrence

```python
d = {}

for i, char in enumerate(s):
    d[char] = i
```

### Store First Occurrence

```python
d = {}

for i, char in enumerate(s):
    if char not in d:
        d[char] = i
```

### Store All Occurrences

```python
from collections import defaultdict

d = defaultdict(list)

for i, char in enumerate(s):
    d[char].append(i)
```

### Example

```python
s = "abcabc"

# Output
{
    'a': [0, 3],
    'b': [1, 4],
    'c': [2, 5]
}
```

### Memory Trick

| Requirement | Technique |
|-------------|-----------|
| First occurrence | Insert only if absent |
| Last occurrence | Always overwrite |
| All occurrences | Append index to list |
| Distance between occurrences | current_index - previous_index |

---

## Variation 5 — Grouping Using Custom Keys

Use a common property to group equivalent elements.

### Example

```python
words = ["apple", "ant", "ball", "bat", "cat"]
```

Group words by their first character.

```python
from collections import defaultdict

groups = defaultdict(list)

for word in words:
    key = word[0]
    groups[key].append(word)
```

### Output

```python
{
    'a': ['apple', 'ant'],
    'b': ['ball', 'bat'],
    'c': ['cat']
}
```

### Different Grouping Keys

| Requirement | Key |
|-------------|-----|
| Group by first character | word[0] |
| Group by length | len(word) |
| Group by remainder | num % k |
| Group anagrams | tuple(freq) |
| Group by sorted characters | ''.join(sorted(word)) |
| Group by multiple attributes | (attribute1, attribute2) |

### Important Intuition

Identify the property that is identical for all elements
belonging to the same group.

Use that property as the dictionary key.

---

## Variation 6 — Fixed-Size Frequency Array

When the input contains only lowercase English letters,
use a frequency array of size 26.

```python
freq = [0] * 26
```

### Character to Index Formula

```python
index = ord(char) - ord('a')
```

| Character | Unicode Value | Calculation | Index |
|-----------|---------------|-------------|-------|
| a | 97 | 97 - 97 | 0 |
| b | 98 | 98 - 97 | 1 |
| c | 99 | 99 - 97 | 2 |
| e | 101 | 101 - 97 | 4 |
| t | 116 | 116 - 97 | 19 |
| z | 122 | 122 - 97 | 25 |

### Template

```python
freq = [0] * 26

for char in s:
    freq[ord(char) - ord('a')] += 1
```

### Example

```python
s = "aabcc"
```

| Character | a | b | c | d | ... | z |
|-----------|---|---|---|---|-----|---|
| Index | 0 | 1 | 2 | 3 | ... | 25 |
| Frequency | 2 | 1 | 2 | 0 | ... | 0 |

### Important Character Formulas

```python
# Lowercase letters
ord(char) - ord('a')

# Uppercase letters
ord(char) - ord('A')

# Numerical digits
ord(char) - ord('0')

# Convert index back into lowercase character
chr(index + ord('a'))
```

TC: O(N)  
SC: O(26) = O(1)

---

## Variation 7 — Consecutive Sequence Detection

Use a HashSet to identify the beginning of a sequence.

### Example

```python
nums = [8, 2, 5, 7, 4, 6, 1]

seen = {1, 2, 4, 5, 6, 7, 8}
```

Sequences:

```python
[1, 2]
[4, 5, 6, 7, 8]
```

### Starting Point

```python
num - 1 not in seen
```

### Ending Point

```python
num + 1 not in seen
```

### Template

```python
seen = set(nums)

for num in seen:

    # Start only at the beginning of a sequence
    if num - 1 not in seen:
        curr = num
        length = 1

        while curr + 1 in seen:
            curr += 1
            length += 1
```

### Generalized Formulas

| Requirement | Condition |
|-------------|-----------|
| Sequence beginning | num - 1 not in seen |
| Sequence ending | num + 1 not in seen |
| Expand forward | num + 1 in seen |
| Expand backward | num - 1 in seen |
| Beginning with fixed step k > 0 | num - k not in seen |
| Expand with fixed step k > 0 | num + k in seen |

### Important Intuition

Process each sequence only from its starting point
to avoid redundant traversal.

---

## Variation 8 — Prefix and Suffix Products

Use previously calculated products to avoid repeated
multiplication.

### Example

```python
nums = [1, 2, 3, 4]
```

### Inclusive Prefix Product

Includes the current element.

```python
prefix = [1, 2, 6, 24]
```

### Exclusive Prefix Product

Excludes the current element.

```python
prefix = [1, 1, 2, 6]
```

### Inclusive Suffix Product

```python
suffix = [24, 24, 12, 4]
```

### Exclusive Suffix Product

```python
suffix = [24, 12, 4, 1]
```

### Formula Cheat Sheet

| Requirement | Formula |
|-------------|---------|
| Inclusive Prefix | prefix[i-1] * nums[i] |
| Exclusive Prefix | prefix[i-1] * nums[i-1] |
| Inclusive Suffix | suffix[i+1] * nums[i] |
| Exclusive Suffix | suffix[i+1] * nums[i+1] |
| Product Except Self | leftProduct * rightProduct |

Initialize the appropriate boundary before applying
each recurrence.

### Visual Understanding

| Index | 0 | 1 | 2 | 3 | 4 |
|-------|---|---|---|---|---|
| Value | 🟦 1 | 🟦 2 | 🟥 3 | 🟩 4 | 🟩 5 |
| Position | Left | Left | Current | Right | Right |

```python
Left Product = 1 * 2      # 2
Right Product = 4 * 5     # 20

Product Except Self = 2 * 20

Output = 40
```

### Memory Trick

- Prefix → Traverse from left to right.
- Suffix → Traverse from right to left.
- Inclusive → Process current element, then store.
- Exclusive → Store accumulated value, then process current element.

### Identity Values

| Operation | Initial Value |
|-----------|---------------|
| Sum | 0 |
| Product | 1 |
| Maximum | float("-inf") |
| Minimum | float("inf") |
| XOR | 0 |

---

## Variation 9 — Composite Keys and Constraint Tracking

Use tuples to represent multiple attributes as a single
dictionary or set key.

### Examples

```python
# Matrix position
(row, col)

# Sudoku row constraint
("row", row, num)

# Sudoku column constraint
("col", col, num)

# Sudoku sub-box constraint
("box", row // 3, col // 3, num)

# Graph state
(node, remaining_resources)

# Grid state
(row, col, remaining_obstacles)

# Character frequency signature
tuple(freq)
```

### Integer Division Trick

```python
box_row = row // 3
box_col = col // 3
```

| Index | Index // 3 |
|-------|------------|
| 0, 1, 2 | 0 |
| 3, 4, 5 | 1 |
| 6, 7, 8 | 2 |

### Sudoku Sub-box Mapping

| Row / Column | 0–2 | 3–5 | 6–8 |
|--------------|-----|-----|-----|
| 0–2 | (0,0) | (0,1) | (0,2) |
| 3–5 | (1,0) | (1,1) | (1,2) |
| 6–8 | (2,0) | (2,1) | (2,2) |

### Generalized Formula

For a grid containing blocks of height H and width W:

```python
block = (row // H, col // W)
```

### Alternative Single-Integer Sudoku Box ID

```python
box_id = (row // 3) * 3 + (col // 3)
```

| | Columns 0–2 | Columns 3–5 | Columns 6–8 |
|-|-------------|-------------|-------------|
| Rows 0–2 | 0 | 1 | 2 |
| Rows 3–5 | 3 | 4 | 5 |
| Rows 6–8 | 6 | 7 | 8 |

---

## Variation 10 — Swap and Pop Technique

Use this technique when:

- An arbitrary element must be removed.
- The order of elements does not matter.
- Constant average removal time is required.

### Example

```python
nums = [10, 20, 30, 40]

d = {
    10: 0,
    20: 1,
    30: 2,
    40: 3
}
```

Remove 20.

### Step 1 — Retrieve Index

```python
index = d[20]  # 1
last = nums[-1]  # 40
```

### Step 2 — Replace With Last Element

```python
nums[index] = last

# [10, 40, 30, 40]
```

### Step 3 — Update Dictionary

```python
d[last] = index
```

### Step 4 — Pop and Delete

```python
nums.pop()
del d[20]
```

### Final State

```python
nums = [10, 40, 30]

d = {
    10: 0,
    40: 1,
    30: 2
}
```

### Important Invariant

```python
d[nums[i]] == i
```

Every value must map to its correct current index.

### Memory Trick

Find Index → Replace With Last → Update Index → Pop → Delete Key

---

# 5. Important Python Concepts

## Hashable vs Unhashable Objects

Dictionary keys and set elements must be hashable.

| Data Type | Hashable |
|-----------|----------|
| int | Yes |
| float | Yes |
| str | Yes |
| bool | Yes |
| tuple of hashable values | Yes |
| frozenset | Yes |
| list | No |
| dict | No |
| set | No |

### Incorrect

```python
d = {}

d[[1, 2, 3]] = "hello"

# TypeError: unhashable type: 'list'
```

### Correct

```python
d = {}

d[tuple([1, 2, 3])] = "hello"

# {(1, 2, 3): 'hello'}
```

---

## set vs frozenset

| Property | set | frozenset |
|----------|-----|-----------|
| Removes duplicates | Yes | Yes |
| Mutable | Yes | No |
| Supports add() | Yes | No |
| Supports remove() | Yes | No |
| Dictionary key | No | Yes |
| Preserves frequency | No | No |

### Example

```python
a = frozenset("aab")
b = frozenset("abb")

print(a == b)

# True
```

Both contain the same unique characters.

However, these strings are not anagrams because
their character frequencies differ.

### Preserve Frequency Information

```python
from collections import Counter

a = frozenset(Counter("aab").items())
b = frozenset(Counter("abb").items())

print(a == b)

# False
```

### Remember

- set → Unique elements.
- frozenset → Immutable collection of unique elements.
- tuple(freq) → Immutable frequency representation.
- frozenset(Counter(s).items()) → Hashable frequency mapping.

---

## defaultdict

A defaultdict automatically creates a default value
when a missing key is accessed using d[key].

### Normal Dictionary

```python
d = {}

if "apple" not in d:
    d["apple"] = []

d["apple"].append(10)
```

### Using defaultdict

```python
from collections import defaultdict

d = defaultdict(list)

d["apple"].append(10)
d["apple"].append(20)
d["banana"].append(30)
```

### Output

```python
{
    "apple": [10, 20],
    "banana": [30]
}
```

### Important Variations

| Declaration | Default Value | Use Case |
|-------------|---------------|----------|
| defaultdict(int) | 0 | Frequency counting |
| defaultdict(list) | [] | Grouping |
| defaultdict(set) | set() | Unique grouping |
| defaultdict(str) | "" | String accumulation |
| defaultdict(dict) | {} | Nested dictionaries |

### Memory Trick

- Counting → defaultdict(int)
- Grouping → defaultdict(list)
- Unique grouping → defaultdict(set)

---

## Counter

```python
from collections import Counter

freq = Counter("banana")

# Counter({'a': 3, 'n': 2, 'b': 1})
```

### Useful Operations

```python
freq["a"]             # 3
freq["z"]             # 0
freq.most_common(2)   # [('a', 3), ('n', 2)]
sum(freq.values())    # 6
```

---

## Set Operations

```python
A = {1, 2, 3}
B = {3, 4, 5}
```

| Operation | Python | Result |
|-----------|--------|--------|
| Union | A.union(B) | {1,2,3,4,5} |
| Intersection | A & B | {3} |
| Difference | A - B | {1,2} |
| Symmetric Difference | A ^ B | {1,2,4,5} |
| Subset | A <= B | False |
| Superset | A >= B | False |

### remove() vs discard()

```python
seen = {1, 2, 3}

seen.discard(5)  # No error
seen.remove(5)   # Raises KeyError
```

---

# 6. Problems Practiced

## Problem 1 — LC 49: Group Anagrams

**Difficulty:** Medium

[LeetCode Link](https://leetcode.com/problems/group-anagrams/)

### Problem

Group strings containing identical character frequencies.

### Brute Force

- Compare every ungrouped string with remaining strings.
- Check character frequencies.
- Group matching strings together.

TC: O(N² × (K + 26))  
SC: O(N) for visited tracking.

### Sorting Approach

Sort every word and use the sorted string as a key.

```python
key = "".join(sorted(word))
```

| Word | Sorted Key |
|------|------------|
| eat | aet |
| tea | aet |
| ate | aet |
| tan | ant |
| nat | ant |
| bat | abt |

TC: O(N × K log K)  
SC: O(N × K) worst case.

### Optimal Approach

- Initialize defaultdict(list).
- Create a frequency array for each word.
- Convert the frequency array into a tuple.
- Use the tuple as the dictionary key.
- Append the original word.
- Return all grouped values.

### Dry Run

```python
Input = ["eat", "tea", "tan", "ate", "nat", "bat"]
```

Showing only non-zero frequencies:

| Word | Frequency Signature | Group |
|------|---------------------|-------|
| eat | a:1, e:1, t:1 | [eat] |
| tea | a:1, e:1, t:1 | [eat,tea] |
| tan | a:1, n:1, t:1 | [tan] |
| ate | a:1, e:1, t:1 | [eat,tea,ate] |
| nat | a:1, n:1, t:1 | [tan,nat] |
| bat | a:1, b:1, t:1 | [bat] |

```python
Output = [
    ["eat", "tea", "ate"],
    ["tan", "nat"],
    ["bat"]
]
```

### Key Takeaways

- Anagrams have identical character frequencies.
- Initialize freq inside the outer loop.
- Convert frequency lists into tuples.
- defaultdict(list) simplifies grouping.
- frozenset(word) loses frequency information.
- Empty strings produce an all-zero frequency tuple.

### Code

```python
from collections import defaultdict

class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        res = defaultdict(list)

        for s in strs:
            # Create a separate frequency array for each word
            freq = [0] * 26

            for c in s:
                freq[ord(c) - ord('a')] += 1

            # Use immutable frequency tuple as the grouping key
            res[tuple(freq)].append(s)

        return list(res.values())
```

N = Number of strings.  
K = Maximum string length.

TC: O(N × (K + 26)) average  
SC: O(N × 26) worst case, including grouped references.

---

## Problem 2 — LC 128: Longest Consecutive Sequence

**Difficulty:** Medium

[LeetCode Link](https://leetcode.com/problems/longest-consecutive-sequence/)

### Problem

Find the length of the longest consecutive sequence
in an unsorted integer array.

### Brute Force

- Sort the array.
- Count consecutive elements.
- Skip duplicates.
- Reset the counter whenever a sequence breaks.

TC: O(N log N)  
SC: O(N) worst case due to Python sorting.

### Optimal Approach

- Convert the array into a HashSet.
- Iterate over unique elements.
- Start counting only when num - 1 is absent.
- Continue expanding while num + 1 exists.
- Maintain the maximum sequence length.

### Dry Run

```python
nums = [8, 2, 5, 7, 4, 6, 1]

seen = {1, 2, 4, 5, 6, 7, 8}
```

Illustrative traversal order:

| Number | Previous Exists? | Action | Max Length |
|--------|------------------|--------|------------|
| 1 | No | Count [1,2] | 2 |
| 2 | Yes | Skip | 2 |
| 4 | No | Count [4,5,6,7,8] | 5 |
| 5 | Yes | Skip | 5 |
| 6 | Yes | Skip | 5 |
| 7 | Yes | Skip | 5 |
| 8 | Yes | Skip | 5 |

```python
Output = 5
```

### Why O(N) Despite Nested Loops?

Without checking the starting point:

```text
[1,2,3,4,5] → 5 elements
[2,3,4,5]   → 4 elements
[3,4,5]     → 3 elements
[4,5]       → 2 elements
[5]         → 1 element

Total = N(N+1)/2

TC = O(N²)
```

With the starting-point condition, each sequence
is expanded only once.

Every unique number belongs to exactly one sequence.

```text
Set construction = O(N)
Outer traversal  = O(N)
Total expansions = O(N)

Overall = O(N) average
```

### Why Iterate Over seen Instead of nums?

```python
nums = [1, 1, 1, 1, 2, 3, 4, 5]
```

Iterating over nums would repeatedly expand the same
sequence for every occurrence of 1.

Iterating over the set eliminates duplicate starting points.

### Key Takeaways

- Use HashSet for average O(1) lookups.
- Start only when num - 1 is absent.
- Iterate over the set to avoid duplicate work.
- Set traversal order does not affect correctness.
- Analyze total operations across nested loops.

### Code

```python
class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        # Remove duplicates and enable fast lookups
        seen = set(nums)
        maxLength = 0

        for s in seen:

            # Start only from the beginning of a sequence
            if s - 1 not in seen:
                curr_num = s
                curr_len = 1

                # Expand the consecutive sequence
                while curr_num + 1 in seen:
                    curr_num += 1
                    curr_len += 1

                maxLength = max(maxLength, curr_len)

        return maxLength
```

TC: O(N) average  
SC: O(N)

---

## Problem 3 — LC 238: Product of Array Except Self

**Difficulty:** Medium

[LeetCode Link](https://leetcode.com/problems/product-of-array-except-self/)

### Problem

Return the product of all elements except the
element at the current index without using division.

### Brute Force

- For every index, iterate through the entire array.
- Multiply all elements except the current element.

TC: O(N²)  
SC: O(1) excluding output.

### Better Approach

Maintain separate prefix and suffix product arrays.

```python
nums   = [1, 2, 3, 4]
prefix = [1, 1, 2, 6]
suffix = [24, 12, 4, 1]
result = [24, 12, 8, 6]
```

TC: O(N)  
SC: O(N)

### Optimal Approach

- Initialize result with ones.
- Store exclusive prefix products directly in result.
- Maintain one variable for the suffix product.
- Traverse backwards and multiply the suffix product
  into the result array.

### Dry Run

```python
nums = [1, 2, 3, 4]
```

#### First Pass — Prefix Products

| Index | Calculation | Result |
|-------|-------------|--------|
| Initial | Initialize | [1,1,1,1] |
| 1 | 1 × 1 | [1,1,1,1] |
| 2 | 1 × 2 | [1,1,2,1] |
| 3 | 2 × 3 | [1,1,2,6] |

#### Second Pass — Suffix Products

| Index | rightProduct | Result |
|-------|--------------|--------|
| Initial | 1 | [1,1,2,6] |
| 2 | 4 | [1,1,8,6] |
| 1 | 12 | [1,12,8,6] |
| 0 | 24 | [24,12,8,6] |

```python
Output = [24, 12, 8, 6]
```

### Key Takeaways

- Product except self = Left product × Right product.
- Use exclusive prefix and suffix products.
- Initialize products with 1.
- Prefix traversal starts from index 1.
- Suffix traversal starts from index N-2.
- Reuse the output array to optimize space.
- Zeroes and negative numbers are handled naturally.
- Two sequential loops still take O(N) time.

### Code

```python
class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        rightProduct = 1
        result = [1] * len(nums)

        # Store exclusive prefix products
        for i in range(1, len(nums)):
            result[i] = result[i-1] * nums[i-1]

        # Multiply by exclusive suffix products
        for i in range(len(nums)-2, -1, -1):
            rightProduct *= nums[i+1]
            result[i] *= rightProduct

        return result
```

TC: O(N)  
SC: O(1) excluding output, O(N) including output.

---

## Problem 4 — LC 36: Valid Sudoku

**Difficulty:** Medium

[LeetCode Link](https://leetcode.com/problems/valid-sudoku/)

### Problem

Validate a partially filled Sudoku board.

Each digit must occur at most once in every:

- Row
- Column
- 3 × 3 sub-box

Ignore empty cells represented by ".".

### Brute Force

For every occupied cell, scan its entire row,
column and sub-box for duplicates.

TC: O(N³) for a generalized board  
SC: O(1)

### Optimal Approach

- Maintain one HashSet.
- Traverse every cell.
- Skip empty cells.
- Create three constraint tuples.
- Return False if any constraint already exists.
- Otherwise, add all three constraints.

### Tuple Representation

| Constraint | Tuple |
|------------|-------|
| Row | (i, num) |
| Column | (num, j) |
| Sub-box | (i//3, j//3, num) |

Row and column tuples remain distinct because
indices are integers and digits are strings.

If digits are integers, use explicitly tagged tuples.

### Dry Run

Consider the following top-left sub-box:

| | 0 | 1 | 2 |
|---|---|---|---|
| 0 | 🔴 8 | 3 | . |
| 1 | 6 | . | . |
| 2 | . | 9 | 🔴 8 |

```python
Cell (0,0) = "8"

Add:
(0, "8")
("8", 0)
(0, 0, "8")

Cell (2,2) = "8"

Check:
(2, "8")    → Not present
("8", 2)    → Not present
(0, 0, "8") → Already present

Duplicate detected in the same sub-box.

Output = False
```

### Key Takeaways

- Multiple constraints can be stored in one HashSet.
- Use integer division for sub-box identification.
- Ignore empty cells.
- Check for duplicates before inserting.
- Validate all three constraints in one traversal.
- Validation does not require solving the Sudoku.

### Code

```python
class Solution:
    def isValidSudoku(self, board: list[list[str]]) -> bool:
        seen = set()

        for i in range(9):
            for j in range(9):

                # Ignore empty cells
                if board[i][j] != '.':
                    num = board[i][j]

                    # Validate row, column and sub-box
                    if ((i, num) in seen or
                        (num, j) in seen or
                        (i//3, j//3, num) in seen):
                        return False

                    # Record all three constraints
                    seen.add((i, num))
                    seen.add((num, j))
                    seen.add((i//3, j//3, num))

        return True
```

### Generalized N × N Board

TC: O(N²) average  
SC: O(N²)

### Fixed 9 × 9 Board

TC: O(1) — At most 81 cells.  
SC: O(1) — At most 243 tuples.

---

## Problem 5 — LC 380: Insert Delete GetRandom O(1)

**Difficulty:** Medium

[LeetCode Link](https://leetcode.com/problems/insert-delete-getrandom-o1/)

### Problem

Design a data structure supporting insertion, deletion
and uniformly random element selection in average O(1) time.

### Brute Force Approaches

| Operation | List Only | HashSet Only |
|-----------|-----------|--------------|
| Insert unique element | O(N) | O(1) avg |
| Remove arbitrary element | O(N) | O(1) avg |
| GetRandom | O(1) | O(N) using list conversion |

### Optimal Approach

Combine a list and a dictionary.

- List provides random access.
- Dictionary provides value-to-index mapping.
- Swap and pop enables efficient deletion.

### Insert

1. Check whether the element already exists.
2. Store its future index in the dictionary.
3. Append the element.
4. Return True.

### Remove

1. Check whether the element exists.
2. Retrieve its index.
3. Retrieve the last element.
4. Replace the target element with the last element.
5. Update the moved element's dictionary index.
6. Pop the last element.
7. Delete the removed dictionary key.

### GetRandom

Use random.choice() on the list.

### Dry Run

```python
insert(10)
insert(20)
insert(30)
insert(40)

a = [10, 20, 30, 40]
d = {10: 0, 20: 1, 30: 2, 40: 3}
```

Remove 20:

| Step | List | Action |
|------|------|--------|
| Initial | [10,20,30,40] | Find index 1 |
| Replace | [10,40,30,40] | Replace 20 with 40 |
| Update | [10,40,30,40] | d[40] = 1 |
| Pop | [10,40,30] | Remove last element |
| Delete | [10,40,30] | Delete d[20] |

```python
a = [10, 40, 30]
d = {10: 0, 40: 1, 30: 2}
```

Each remaining element has a probability of 1/3
of being selected by getRandom().

### Key Takeaways

- Combine data structures to satisfy multiple requirements.
- Store value → index in the dictionary.
- Direct list removal requires shifting elements.
- Swap and pop avoids shifting.
- Update the moved element's dictionary index.
- Always pop after replacement.
- The same logic handles removing the last element.
- Preserve the invariant self.d[self.a[i]] == i.
- No defaultdict is required.

### Code

```python
import random

class RandomizedSet:

    def __init__(self):
        self.a = []
        self.d = {}

    def insert(self, val: int) -> bool:
        if val in self.d:
            return False

        # Store the index before appending
        self.d[val] = len(self.a)
        self.a.append(val)

        return True

    def remove(self, val: int) -> bool:
        if val not in self.d:
            return False

        index = self.d[val]
        last_ele = self.a[-1]

        # Replace the target with the last element
        self.a[index] = last_ele
        self.d[last_ele] = index

        # Remove the duplicate last element and dictionary key
        self.a.pop()
        del self.d[val]

        return True

    def getRandom(self) -> int:
        return random.choice(self.a)
```

### Complexity

| Operation | Time Complexity |
|-----------|-----------------|
| Insert | O(1) average/amortized |
| Remove | O(1) average/amortized |
| GetRandom | O(1) average |

SC: O(N)

---

# 7. Important Python Tricks

```python
from collections import Counter, defaultdict
import random

# Initialize
d = {}
seen = set()

# Frequency counting
d[x] = d.get(x, 0) + 1

# Check existence
if x in d:
    pass

# Delete dictionary key
del d[x]

# Remove dictionary key safely
d.pop(x, None)

# Traverse dictionary
for key, value in d.items():
    pass

# Retrieve keys
list(d.keys())

# Retrieve values
list(d.values())

# Maximum frequency in a non-empty dictionary
max(d.values())

# Key with maximum frequency
max(d, key=d.get)

# Group elements
groups = defaultdict(list)

# Frequency dictionary
freq = defaultdict(int)

# Count frequencies
count = Counter("banana")

# Most common elements
count.most_common(2)

# Convert list into tuple
key = tuple([1, 2, 3])

# Convert set into immutable set
key = frozenset([1, 2, 3])

# Add set element
seen.add(x)

# Remove set element safely
seen.discard(x)

# Random list element
random.choice(nums)

# Initialize frequency array
freq = [0] * 26

# Map lowercase character to index
index = ord(char) - ord('a')

# Convert index to character
char = chr(index + ord('a'))

# Traverse backwards
for i in range(len(nums)-1, -1, -1):
    pass

# Traverse with index and value
for i, num in enumerate(nums):
    pass
```

---

# 8. Common Mistakes

| Mistake | Correction |
|---------|------------|
| Using {} for an empty set | Use set() |
| Using a list as a dictionary key | Convert to tuple |
| Accessing a missing key directly | Use get() or defaultdict |
| Using max(d) for maximum frequency | Use max(d.values()) |
| Using frozenset(word) for anagrams | Use frequency tuple |
| Initializing frequency array outside word loop | Initialize inside each iteration |
| Assuming dictionaries preserve sorted order | They preserve insertion order |
| Assuming HashSet access is always O(1) | O(1) is the average case |
| Iterating over duplicate sequence starts | Iterate over the set |
| Expanding every consecutive number | Check num - 1 first |
| Assuming nested loops always mean O(N²) | Count total operations |
| Initializing products with zero | Initialize with one |
| Including current element in LC 238 | Use exclusive products |
| Forgetting suffix traversal direction | Traverse right to left |
| Using / for sub-box indices | Use integer division // |
| Ignoring Sudoku constraint key collisions | Use distinct tuple representations |
| Removing arbitrary list index directly | Use swap and pop when order permits |
| Forgetting dictionary index updates | Update moved element's index |
| Forgetting pop after replacement | Remove duplicate last element |
| Converting a set to a list for every lookup | Account for O(N) conversion |

---

# 9. Edge Cases Checklist

- [ ] Empty input
- [ ] Single element
- [ ] All identical elements
- [ ] All unique elements
- [ ] Duplicate starting elements
- [ ] Negative numbers
- [ ] Zero values
- [ ] Multiple zeroes
- [ ] Empty strings
- [ ] Repeated characters
- [ ] Uppercase and lowercase characters
- [ ] Unicode characters
- [ ] Unsorted input
- [ ] Multiple sequences of equal length
- [ ] Completely empty Sudoku board
- [ ] Duplicate in row only
- [ ] Duplicate in column only
- [ ] Duplicate in sub-box only
- [ ] Removing the last element
- [ ] Removing a nonexistent element
- [ ] Repeated insertion
- [ ] Single-element RandomizedSet

---

# 10. Complexity Cheat Sheet

| Problem | Time | Space |
|---------|------|-------|
| LC 49 — Group Anagrams | O(N × (K + 26)) avg | O(N × 26) |
| LC 128 — Longest Consecutive Sequence | O(N) avg | O(N) |
| LC 238 — Product Except Self | O(N) | O(1) excluding output |
| LC 36 — Valid Sudoku | O(1) fixed board | O(1) fixed board |
| LC 380 — RandomizedSet | O(1) avg per operation | O(N) |

For LC 49, K represents the maximum string length.

### Important Python Operation Complexities

| Operation | Time Complexity |
|-----------|-----------------|
| x in list | O(N) |
| x in set | O(1) average |
| x in dictionary | O(1) average |
| x in d.values() | O(N) |
| set(nums) | O(N) average |
| list(seen) | O(N) |
| tuple(arr) | O(N) |
| Counter(nums) | O(N) average |
| sorted(nums) | O(N log N) worst case |
| list.append(x) | O(1) amortized |
| list.pop() | O(1) amortized |
| list.pop(0) | O(N) |
| list.remove(x) | O(N) |
| max(d.values()) | O(N) |
| random.choice(list) | O(1) average |

Dictionary and set complexity assumes ordinary hash behavior
and constant-size keys. Constructing or hashing a variable-length
key can require additional time.

---

# 11. Formula Revision Cheat Sheet

| Requirement | Formula |
|-------------|---------|
| Frequency counting | d[x] = d.get(x, 0) + 1 |
| Complement lookup | target - current |
| Duplicate detection | len(nums) != len(set(nums)) |
| Unique count | len(set(nums)) |
| First occurrence | Store index only if absent |
| Last occurrence | d[x] = i |
| Grouping | d[key].append(value) |
| Character to index | ord(c) - ord('a') |
| Index to character | chr(i + ord('a')) |
| Frequency signature | tuple(freq) |
| Maximum frequency | max(d.values()) |
| Most frequent key | max(d, key=d.get) |
| Sequence beginning | num - 1 not in seen |
| Sequence expansion | num + 1 in seen |
| Exclusive prefix product | prefix[i-1] * nums[i-1] |
| Exclusive suffix product | suffix[i+1] * nums[i+1] |
| Product except self | leftProduct * rightProduct |
| Sudoku sub-box | (i//3, j//3) |
| Sudoku box ID | (i//3)*3 + j//3 |
| RandomizedSet invariant | d[nums[i]] == i |

---

# 12. Interview Follow-Up Questions

### Hashing Fundamentals

1. How does a HashMap work internally?
2. What is a hash collision?
3. Why are HashMap operations O(1) on average?
4. When can HashMap operations degrade to O(N)?
5. Why are lists unsuitable as dictionary keys?
6. What is the difference between set and frozenset?
7. When would you use Counter instead of defaultdict?

### Group Anagrams

1. How would you handle uppercase and lowercase characters?
2. How would you handle arbitrary Unicode characters?
3. Why does frozenset(word) fail for anagrams?
4. Can you use frozenset(Counter(word).items())?
5. Why is frequency counting asymptotically faster than sorting?

### Longest Consecutive Sequence

1. Why do nested loops still take average O(N)?
2. Why iterate over the HashSet instead of the original array?
3. How would you return the actual sequence?
4. What changes if consecutive elements differ by K?
5. How would you handle streaming input?

### Product of Array Except Self

1. Why initialize the product with one?
2. Why does the first loop start at index 1?
3. Why does the second loop start at N-2?
4. How does the algorithm handle multiple zeroes?
5. How would you calculate sum except self?
6. Can you generalize this to other associative operations?

### Valid Sudoku

1. How would you support a 16 × 16 Sudoku board?
2. How would you handle integer digits instead of strings?
3. Can you validate Sudoku using separate sets?
4. Can you optimize using bitmasks?
5. How would you solve an incomplete Sudoku board?

### RandomizedSet

1. How would you support duplicate elements?
2. Why is arbitrary list deletion O(N)?
3. Why does swap and pop work?
4. How do you guarantee uniform random selection?
5. What changes if insertion order must be preserved?
6. What happens when deleting the final element?

---

# 13. Practice Tracker

## Completed Problems

- [x] [LC 49 — Group Anagrams](https://leetcode.com/problems/group-anagrams/) — Medium
- [x] [LC 128 — Longest Consecutive Sequence](https://leetcode.com/problems/longest-consecutive-sequence/) — Medium
- [x] [LC 238 — Product of Array Except Self](https://leetcode.com/problems/product-of-array-except-self/) — Medium
- [x] [LC 36 — Valid Sudoku](https://leetcode.com/problems/valid-sudoku/) — Medium
- [x] [LC 380 — Insert Delete GetRandom O(1)](https://leetcode.com/problems/insert-delete-getrandom-o1/) — Medium

## Additional Problems for Revision

| Problem | Difficulty | Concept |
|---------|------------|---------|
| [LC 347 — Top K Frequent Elements](https://leetcode.com/problems/top-k-frequent-elements/) | Medium | Frequency Map and Bucket Sort |
| [LC 438 — Find All Anagrams in a String](https://leetcode.com/problems/find-all-anagrams-in-a-string/) | Medium | Hashing and Sliding Window |
| [LC 560 — Subarray Sum Equals K](https://leetcode.com/problems/subarray-sum-equals-k/) | Medium | Prefix Sum and HashMap |
| [LC 525 — Contiguous Array](https://leetcode.com/problems/contiguous-array/) | Medium | Prefix Balance |
| [LC 974 — Subarray Sums Divisible by K](https://leetcode.com/problems/subarray-sums-divisible-by-k/) | Medium | Modular Arithmetic |
| [LC 454 — 4Sum II](https://leetcode.com/problems/4sum-ii/) | Medium | Complement Lookup |
| [LC 1679 — Max Number of K-Sum Pairs](https://leetcode.com/problems/max-number-of-k-sum-pairs/) | Medium | Frequency Counting |
| [LC 1657 — Determine if Two Strings Are Close](https://leetcode.com/problems/determine-if-two-strings-are-close/) | Medium | Frequency Distribution |
| [LC 981 — Time Based Key-Value Store](https://leetcode.com/problems/time-based-key-value-store/) | Medium | HashMap and Binary Search |
| [LC 381 — Insert Delete GetRandom O(1) - Duplicates Allowed](https://leetcode.com/problems/insert-delete-getrandom-o1-duplicates-allowed/) | Hard | HashMap of Sets and Array |

---

# 14. Final Revision Before Interview

| Problem | Recognition Trick | Core Technique |
|---------|-------------------|----------------|
| Group Anagrams | Group equivalent elements | Frequency Tuple |
| Longest Consecutive Sequence | Find sequence beginnings | HashSet |
| Product Except Self | Information from both sides | Prefix and Suffix |
| Valid Sudoku | Multiple uniqueness constraints | Composite Keys |
| RandomizedSet | Constant-time lookup and random access | HashMap + List |

---

# 15. Final Memory Tricks

> Need existence? Use a HashSet.
>
> Need frequency? Use a HashMap.
>
> Need positions? Store indices.
>
> Need grouping? Use defaultdict(list).
>
> Need unique grouping? Use defaultdict(set).
>
> Need a common representation? Create a canonical key.
>
> Need multiple constraints? Use composite tuple keys.
>
> Need consecutive sequences? Find the starting point.
>
> Need information from both sides? Use prefix and suffix.
>
> Need constant-time deletion without preserving order?
> Replace with the last element and pop.
>
> Seeing nested loops? Count total operations before
> concluding that the complexity is quadratic.

---

# Part 2 — Prefix Sum and Difference Array

Coming Soon.

---

# Part 3 — Kadane's Algorithm

Coming Soon.

---

# Part 4 — Matrix Manipulation

Coming Soon.

---

# Part 5 — String Manipulation and Parsing

Coming Soon.
