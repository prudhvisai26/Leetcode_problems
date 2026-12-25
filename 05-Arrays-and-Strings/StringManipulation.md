# Part 5 — String Manipulation and Parsing

## 🎯 Concepts Covered

- [x] String Fundamentals
- [x] String Immutability
- [x] Character Traversal
- [x] Character Classification
- [x] String Concatenation
- [x] String Multiplication
- [x] String Slicing
- [x] String Reversal
- [x] Multi-Digit Number Accumulation
- [x] Character-to-Integer Conversion
- [x] String Parsing
- [x] Nested String Processing
- [x] Stack-Based String Parsing
- [x] Last In First Out (LIFO)
- [x] Opening and Closing Bracket Handling
- [x] State Preservation and Restoration
- [x] Tuple Packing and Unpacking
- [x] Nested String Decoding
- [x] Recursive String Parsing
- [x] String Building Optimization
- [x] Python String Methods
- [x] Output-Sensitive Complexity Analysis

---

## 1. What is String Manipulation and Parsing?

String Manipulation involves accessing, modifying, transforming
and combining characters to produce a desired result.

String Parsing involves reading a string and interpreting
its characters according to a predefined set of rules.

### Example — String Manipulation

```python
s = "hello"
```

Reverse the string:

```python
result = s[::-1]

print(result)
```

Output:

```python
"olleh"
```

### Example — String Parsing

```python
s = "3[a]2[bc]"
```

The string contains different types of characters with
different responsibilities.

| Character | Meaning |
|-----------|---------|
| `3` | Repeat the following encoded substring three times |
| `[` | Start of an encoded substring |
| `a` | Character to repeat |
| `]` | End of the encoded substring |
| `2` | Repeat the following encoded substring twice |
| `bc` | Substring to repeat |

Decoded result:

```python
"aaabcbc"
```

### Core Intuition

Whenever we encounter a string manipulation problem,
identify what each character represents and determine
what information must be preserved during traversal.

```text
Alphabet → Character Data

Digit → Numerical Information

Opening Bracket → Beginning of a New Context

Closing Bracket → Completion of the Current Context

Operator → Mathematical or Logical Operation

Delimiter → Separation Between Values
```

---

### String Indexing

```python
s = "python"
```

| Character | p | y | t | h | o | n |
|-----------|---|---|---|---|---|---|
| Positive Index | 0 | 1 | 2 | 3 | 4 | 5 |
| Negative Index | -6 | -5 | -4 | -3 | -2 | -1 |

### Accessing Characters

```python
s[0]    # 'p'

s[2]    # 't'

s[-1]   # 'n'

s[-2]   # 'o'
```

### String Length

```python
s = "python"

n = len(s)

print(n)
```

Output:

```python
6
```

### String Traversal

```python
s = "python"

for ch in s:
    print(ch)
```

Output:

```text
p
y
t
h
o
n
```

### Index-Based Traversal

```python
for i in range(len(s)):
    print(i, s[i])
```

### Using enumerate()

```python
for i, ch in enumerate(s):
    print(i, ch)
```

Output:

```text
0 p
1 y
2 t
3 h
4 o
5 n
```

### Complexity

| Operation | Time Complexity |
|-----------|-----------------|
| Access a character | O(1) |
| Find string length | O(1) |
| Traverse a string | O(n) |
| Reverse a string using slicing | O(n) |
| Extract a substring of length k | O(k) |
| Concatenate two strings | O(n + m) |
| Repeat a string k times | O(n × k) |
| Convert a string to a list | O(n) |
| Join characters into a string | O(n) for n characters |

---

## 2. String Manipulation vs String Parsing

### String Manipulation

String manipulation focuses on changing or rearranging
the contents of a string.

Common operations include:

- Reversing characters.
- Removing characters.
- Replacing substrings.
- Combining strings.
- Changing capitalization.
- Sorting characters.
- Repeating substrings.

### Example

```python
s = "hello"

result = s.upper()

print(result)
```

Output:

```python
"HELLO"
```

### String Parsing

String parsing focuses on extracting meaning from the
characters of a string.

Common operations include:

- Extracting numbers.
- Identifying operators.
- Matching brackets.
- Processing nested expressions.
- Evaluating encoded strings.
- Splitting strings into meaningful components.

### Example

```python
s = "12[a]"
```

Parsing this string gives:

```text
Repetition Count = 12

Substring = "a"

Decoded String = "aaaaaaaaaaaa"
```

### Comparison

| Feature | String Manipulation | String Parsing |
|---------|---------------------|----------------|
| Main Objective | Transform characters | Interpret characters |
| Common Operations | Reverse, replace, concatenate | Extract, classify, evaluate |
| State Tracking | Sometimes required | Frequently required |
| Stack Usage | Problem-dependent | Common for nested structures |
| Number Accumulation | Occasionally | Frequently |
| Example | Reverse Words | Decode String |

---

## String vs List

Python strings are immutable, while Python lists are mutable.

### String Example

```python
s = "hello"

s[0] = "H"
```

Error:

```text
TypeError: 'str' object does not support item assignment
```

### List Example

```python
chars = ["h", "e", "l", "l", "o"]

chars[0] = "H"

print(chars)
```

Output:

```python
["H", "e", "l", "l", "o"]
```

### Convert Back into a String

```python
result = "".join(chars)

print(result)
```

Output:

```python
"Hello"
```

### Comparison

| Feature | String | List |
|---------|--------|------|
| Mutable | No | Yes |
| Character Access | O(1) | O(1) |
| Direct Element Modification | Unsupported | Supported |
| Append Individual Character | Requires string construction | O(1) amortized |
| Remove Last Element | Requires new string | O(1) amortized |
| In-Place Reverse | Unsupported | Supported |
| Stack Operations | Less suitable | Efficient |
| String Construction | Concatenation | Append + Join |

### Important Interview Observation

Repeated string concatenation can cause unnecessary
intermediate string construction.

When building a long string one character at a time,
a list followed by `join()` provides predictable linear
construction time.

---

## 3. How to Identify String Manipulation and Parsing Patterns

Look for the following keywords in a problem.

| Problem Statement | Possible Technique |
|-------------------|--------------------|
| Reverse a string | Two Pointers |
| Reverse words | Split + Reverse + Join |
| Check palindrome | Two Pointers |
| Check anagram | Frequency Counting |
| Longest substring without repetition | Sliding Window |
| Minimum window substring | Sliding Window + Frequency |
| Matching parentheses | Stack |
| Nested brackets | Stack / Recursion |
| Decode an encoded string | Stack + String Parsing |
| Evaluate mathematical expressions | Stack |
| Convert string to integer | Number Accumulation |
| Remove adjacent characters | Stack |
| Simplify file path | Stack |
| String compression | Two Pointers |
| Character frequency | HashMap / Counter |
| Repeated substring | String Multiplication |
| Find common prefix | Character Comparison |
| Group similar strings | HashMap + Custom Key |
| Balanced expressions | Stack / Counter |
| Nested function calls | Stack / Recursion |
| Generate valid parentheses | Backtracking |
| Word segmentation | Dynamic Programming |
| Prefix-based searching | Trie |

### Important Identification Questions

Before solving a string problem, ask yourself:

1. Does every character have the same meaning?
2. Does the string contain numbers and alphabets?
3. Can a number contain multiple digits?
4. Does the string contain nested expressions?
5. Do I need to preserve previously processed information?
6. Should the innermost expression be processed first?
7. Can a stack help restore previous information?
8. Do I need to modify individual characters?
9. Can I build the result using a list?
10. Can the output become significantly larger than the input?
11. Are spaces and special characters meaningful?
12. Does the problem guarantee valid input?

### Pattern Recognition

```text
Matching Characters → Stack

Nested Expressions → Stack or Recursion

Consecutive Digits → Number Accumulation

Character Frequency → HashMap

Contiguous Substring → Sliding Window

Opposite-End Comparison → Two Pointers

Repeated Substrings → String Multiplication

Large String Construction → List + Join
```

### Core Question to Ask Yourself

> Do I need to temporarily save previously processed information
> and restore it after completing an inner expression?

If yes, a stack is often an appropriate data structure.

---

# 4. Important String Manipulation and Parsing Variations

## Variation 1 — Character Traversal and Classification

### When to Use

- Identify different character types.
- Separate numbers and alphabets.
- Process encoded strings.
- Evaluate mathematical expressions.
- Validate input strings.

### Core Intuition

Different characters can represent different operations.

We classify each character and perform the corresponding
action during traversal.

### Template

```python
for ch in s:
    if ch.isdigit():
        print("Digit")

    elif ch.isalpha():
        print("Alphabet")

    elif ch.isspace():
        print("Whitespace")

    else:
        print("Special Character")
```

### Example

```python
s = "3[a2[c]]"
```

| Index | Character | Classification |
|-------|-----------|----------------|
| 0 | `3` | Digit |
| 1 | `[` | Opening Bracket |
| 2 | `a` | Alphabet |
| 3 | `2` | Digit |
| 4 | `[` | Opening Bracket |
| 5 | `c` | Alphabet |
| 6 | `]` | Closing Bracket |
| 7 | `]` | Closing Bracket |

### Important Python Methods

| Method | Purpose |
|--------|---------|
| `ch.isdigit()` | Check whether a character is a digit |
| `ch.isdecimal()` | Check whether a character is a decimal digit |
| `ch.isnumeric()` | Check whether a character has a numeric value |
| `ch.isalpha()` | Check whether a character is alphabetic |
| `ch.isalnum()` | Check whether a character is alphanumeric |
| `ch.isspace()` | Check whether a character is whitespace |
| `ch.islower()` | Check whether a cased character is lowercase |
| `ch.isupper()` | Check whether a cased character is uppercase |

### Example

```python
"5".isdigit()     # True

"a".isalpha()     # True

"a5".isalnum()    # True

" ".isspace()     # True

"A".isupper()     # True

"a".islower()     # True

"[".isdigit()     # False

"]".isalpha()     # False
```

Time Complexity: O(n) for complete traversal

Auxiliary Space Complexity: O(1)

---

## Variation 2 — Multi-Digit Number Accumulation

### When to Use

- Extract a number from a string.
- Convert a numeric string into an integer.
- Decode strings with multiple-digit repetition counts.
- Evaluate mathematical expressions.
- Parse consecutive digits.

### Core Intuition

Every time a new decimal digit appears, shift the previous
number one decimal position to the left and add the new digit.

### Golden Formula

```python
num = num * 10 + int(ch)
```

### Example

```python
s = "1234"
```

Initially:

```python
num = 0
```

### Dry Run

| Character | Previous Number | Calculation | Updated Number |
|-----------|-----------------|-------------|----------------|
| `1` | 0 | 0 × 10 + 1 | 1 |
| `2` | 1 | 1 × 10 + 2 | 12 |
| `3` | 12 | 12 × 10 + 3 | 123 |
| `4` | 123 | 123 × 10 + 4 | 1234 |

### Template

```python
num = 0

for ch in s:
    if ch.isdigit():
        num = num * 10 + int(ch)
```

For a single uninterrupted sequence of digits:

```python
s = "1234"

num = 0

for ch in s:
    num = num * 10 + int(ch)

print(num)
```

Output:

```python
1234
```

### Mathematical Intuition

```text
1234 = 1 × 1000
     + 2 × 100
     + 3 × 10
     + 4
```

This can also be represented as:

```text
(((1 × 10 + 2) × 10 + 3) × 10 + 4)
```

Each multiplication by ten shifts existing digits one
position to the left.

---

### Common Mistake — Compound Assignment

Incorrect:

```python
count *= 10 + int(ch)
```

This is equivalent to:

```python
count = count * (10 + int(ch))
```

Consider:

```python
s = "12"

count = 0
```

| Character | Incorrect Calculation | Correct Calculation |
|-----------|-----------------------|---------------------|
| `1` | 0 × (10 + 1) = 0 | 0 × 10 + 1 = 1 |
| `2` | 0 × (10 + 2) = 0 | 1 × 10 + 2 = 12 |

The incorrect calculation keeps the count at zero.

### Correct Implementation

```python
count = count * 10 + int(ch)
```

Alternative:

```python
count *= 10

count += int(ch)
```

### Why Not Simply Convert Each Character?

Incorrect for multiple digits:

```python
count = int(ch)
```

For:

```python
s = "123"
```

The value is overwritten during each iteration.

```text
1 → 2 → 3
```

Final result:

```python
3
```

Expected result:

```python
123
```

### Related Problems

- LC 394 — Decode String
- LC 8 — String to Integer (atoi)
- LC 227 — Basic Calculator II
- LC 224 — Basic Calculator

Time Complexity: O(n) for bounded-size numbers

Space Complexity: O(1) for bounded-size numbers

---

## Variation 3 — Character-to-Integer Conversion

### When to Use

- Convert digit characters into integers.
- Calculate character positions.
- Implement frequency arrays.
- Perform alphabet-based calculations.
- Process numeric strings.

### Using int()

```python
ch = "7"

num = int(ch)

print(num)
```

Output:

```python
7
```

### Using ord()

The `ord()` function returns the Unicode code point
of a single character.

```python
ord("0")  # 48

ord("1")  # 49

ord("5")  # 53

ord("9")  # 57
```

### Convert ASCII Digit to Integer

```python
ch = "7"

num = ord(ch) - ord("0")
```

```text
55 - 48 = 7
```

### Alternative Number Accumulation

```python
num = 0

for ch in s:
    num = num * 10 + (ord(ch) - ord("0"))
```

This assumes the input contains ASCII decimal digits.

### Convert Alphabet into Index

```python
ch = "c"

index = ord(ch) - ord("a")

# 2
```

### Example

| Character | Unicode Value | Calculation | Index |
|-----------|---------------|-------------|-------|
| `a` | 97 | 97 - 97 | 0 |
| `b` | 98 | 98 - 97 | 1 |
| `c` | 99 | 99 - 97 | 2 |
| `z` | 122 | 122 - 97 | 25 |

### Convert Index Back into Character

```python
index = 2

ch = chr(ord("a") + index)

print(ch)
```

Output:

```python
"c"
```

### Important Formulas

| Conversion | Formula |
|------------|---------|
| Digit to Integer | `int(ch)` |
| ASCII Digit to Integer | `ord(ch) - ord("0")` |
| Lowercase Character to Index | `ord(ch) - ord("a")` |
| Uppercase Character to Index | `ord(ch) - ord("A")` |
| Index to Lowercase Character | `chr(ord("a") + index)` |
| Index to Uppercase Character | `chr(ord("A") + index)` |
| Integer to String | `str(num)` |

---

## Variation 4 — String Concatenation and Multiplication

### When to Use

- Combine multiple strings.
- Repeat a substring.
- Decode encoded strings.
- Build a result incrementally.
- Expand nested expressions.

### String Concatenation

```python
s1 = "abc"
s2 = "def"

result = s1 + s2

print(result)
```

Output:

```python
"abcdef"
```

### String Multiplication

```python
s = "ab"

result = s * 3

print(result)
```

Output:

```python
"ababab"
```

### Combining Both Operations

```python
prev_string = "abc"

curr = "de"

count = 3

result = prev_string + curr * count

print(result)
```

Output:

```python
"abcdedede"
```

### Mathematical Intuition

```text
Previous String = "abc"

Current String = "de"

Repetition Count = 3

Repeated String = "dedede"

Combined String = "abcdedede"
```

### Operator Precedence

Python performs multiplication before addition.

```python
result = prev_string + curr * count
```

Equivalent to:

```python
result = prev_string + (curr * count)
```

This is important when decoding strings.

### Incorrect Grouping

```python
prev_string = "a"
curr = "c"
count = 2

result = (prev_string + curr) * count
```

Output:

```python
"acac"
```

### Correct Grouping

```python
result = prev_string + curr * count
```

Output:

```python
"acc"
```

Only the current bracket's contents should be repeated.

### Important Edge Cases

```python
"abc" * 0

# ""
```

```python
"abc" * 1

# "abc"
```

```python
"" * 10

# ""
```

### Complexity

Suppose:

```text
Length of Previous String = P

Length of Current String = C

Repetition Count = K
```

| Operation | Time Complexity |
|-----------|-----------------|
| `curr * k` | O(C × K) |
| `prev_string + curr` | O(P + C) |
| `prev_string + curr * k` | O(P + C × K) |

### Related Problem

- LC 394 — Decode String

---

## Variation 5 — String Slicing and Reversal

### When to Use

- Extract substrings.
- Reverse character order.
- Remove prefixes or suffixes.
- Compare string segments.
- Process parsed portions of a string.

### Syntax

```python
s[start:stop:step]
```

The starting index is included.

The stopping index is excluded.

### Example

```python
s = "abcdef"
```

| Expression | Output | Purpose |
|------------|--------|---------|
| `s[0:3]` | `"abc"` | First three characters |
| `s[2:5]` | `"cde"` | Middle substring |
| `s[:3]` | `"abc"` | Prefix |
| `s[3:]` | `"def"` | Suffix |
| `s[-3:]` | `"def"` | Last three characters |
| `s[:-1]` | `"abcde"` | Remove last character |
| `s[1:]` | `"bcdef"` | Remove first character |
| `s[::-1]` | `"fedcba"` | Reverse string |
| `s[::2]` | `"ace"` | Every second character |
| `s[1::2]` | `"bdf"` | Every second character starting at index one |

### Extracting an Inclusive Substring

```python
s = "abcdef"

left = 1
right = 3

substring = s[left:right + 1]

print(substring)
```

Output:

```python
"bcd"
```

### Substring Length Formula

For inclusive boundaries:

```python
length = right - left + 1
```

For an exclusive ending boundary:

```python
length = right - left
```

### Reversing a String

```python
s = "python"

result = s[::-1]
```

Output:

```python
"nohtyp"
```

### Important Observation

Python string slicing generally creates another string.

Extracting a substring of length k generally requires:

```text
Time Complexity = O(k)

Space Complexity = O(k)
```

Repeatedly slicing large strings inside a loop can
increase overall time complexity.

---

## Variation 6 — Stack-Based String Parsing

### When to Use

- Nested expressions.
- Nested brackets.
- Matching parentheses.
- String decoding.
- Restoring previous processing states.
- Evaluating expressions from the inside out.

### Stack Fundamentals

A stack follows the Last In First Out principle.

```text
LIFO = Last In First Out
```

The most recently inserted element is removed first.

### Python Stack Implementation

```python
stack = []
```

### Push

```python
stack.append("a")

stack.append("b")

stack.append("c")
```

Current stack:

```python
["a", "b", "c"]
```

### Peek

```python
stack[-1]

# "c"
```

### Pop

```python
stack.pop()

# "c"
```

Remaining stack:

```python
["a", "b"]
```

### Stack Operations

| Operation | Python Syntax | Time Complexity |
|-----------|---------------|-----------------|
| Initialize | `stack = []` | O(1) |
| Push | `stack.append(value)` | O(1) amortized |
| Pop | `stack.pop()` | O(1) amortized |
| Peek | `stack[-1]` | O(1) |
| Check Empty | `not stack` | O(1) |
| Check Nonempty | `if stack` | O(1) |
| Stack Size | `len(stack)` | O(1) |

### Why Use a Stack for Nested Expressions?

Consider:

```python
s = "3[a2[c]]"
```

The inner expression must be processed before the
outer expression.

```text
2[c] → cc

a2[c] → acc

3[acc] → accaccacc
```

The outer expression begins first but finishes last.

The inner expression begins last but finishes first.

This follows the LIFO property.

### Important Observation

A stack allows us to pause the current processing state,
solve an inner expression and restore the previous state.

### Related Problems

- LC 394 — Decode String
- LC 20 — Valid Parentheses
- LC 71 — Simplify Path
- LC 150 — Evaluate Reverse Polish Notation
- LC 224 — Basic Calculator

---

## Variation 7 — State Preservation and Restoration

### When to Use

- Nested encoded strings.
- Nested arithmetic expressions.
- Recursive-like processing.
- Problems requiring multiple previous variables.
- Temporarily suspending an outer operation.

### Core Intuition

When entering a nested expression, we must preserve
everything needed to continue the outer expression later.

For Decode String, we need to preserve two values.

1. The previously constructed string.
2. The repetition count for the new expression.

### Example

```python
s = "3[a2[c]]"
```

At the first opening bracket:

```python
curr = ""
count = 3
```

Save:

```python
stack.append(("", 3))
```

Reset:

```python
curr = ""
count = 0
```

After processing `a2`:

```python
curr = "a"
count = 2
```

At the second opening bracket:

```python
stack.append(("a", 2))
```

Current stack:

```python
[
    ("", 3),
    ("a", 2)
]
```

Reset again:

```python
curr = ""
count = 0
```

After processing `c`:

```python
curr = "c"
```

At the first closing bracket:

```python
prev_string, repeat_count = stack.pop()
```

Retrieved values:

```python
prev_string = "a"

repeat_count = 2
```

Combine:

```python
curr = prev_string + curr * repeat_count
```

Result:

```python
curr = "acc"
```

Remaining stack:

```python
[("", 3)]
```

At the second closing bracket:

```python
prev_string, repeat_count = stack.pop()
```

Retrieved values:

```python
prev_string = ""

repeat_count = 3
```

Combine:

```python
curr = "" + "acc" * 3
```

Final result:

```python
"accaccacc"
```

### General Pattern

```text
Entering a New Context:

Save Previous State
Reset Current State
Process Inner Context

Leaving the Current Context:

Restore Previous State
Combine Inner Result
Continue Processing
```

### Important Formula

```python
curr = prev_string + curr * repeat_count
```

### Memory Trick

```text
Opening Bracket → Save and Reset

Closing Bracket → Restore and Combine
```

---

## Variation 8 — Storing Multiple Values in a Stack

### Approach 1 — Separate Stack Entries

```python
stack = []

curr = "abc"
count = 3

stack.append(curr)
stack.append(count)
```

Stack:

```python
["abc", 3]
```

### Retrieving Values

```python
repeat_count = stack.pop()

prev_string = stack.pop()
```

Result:

```python
repeat_count = 3

prev_string = "abc"
```

### Important Observation

Since a stack follows LIFO, values must be popped in
the reverse order of insertion.

Push order:

```text
String → Count
```

Pop order:

```text
Count → String
```

### Advantages

- Simple implementation.
- No tuple required.
- Constant-time stack operations.

### Disadvantages

- Requires two push operations.
- Requires two pop operations.
- Easier to accidentally reverse the pop order.
- Related information occupies separate stack positions.

---

### Approach 2 — Tuple Packing and Unpacking

Store related values together as a tuple.

```python
stack = []

curr = "abc"
count = 3

stack.append((curr, count))
```

Stack:

```python
[("abc", 3)]
```

### Retrieve Both Values

```python
prev_string, repeat_count = stack.pop()
```

Result:

```python
prev_string = "abc"

repeat_count = 3
```

### Advantages

- Single push operation.
- Single pop operation.
- Related information remains grouped.
- Easier to understand nested states.
- Reduces the chance of incorrect pop order.

### Comparison

| Feature | Separate Entries | Tuple Entries |
|---------|------------------|---------------|
| Push Operations per Level | 2 | 1 |
| Pop Operations per Level | 2 | 1 |
| Related Values Grouped | No | Yes |
| Stack Entries for Depth d | 2d | d |
| Structural Space | O(d) | O(d) |
| Readability | Good | Better |
| Correctness | Valid | Valid |

The strings stored in the stack may require additional
memory beyond the stack's structural entries.

### Recommended Template

```python
stack = []

stack.append((curr, count))

prev_string, repeat_count = stack.pop()
```

---

## Variation 9 — Character-Based Stack Parsing

### When to Use

- Decode strings using a single character stack.
- Process nested brackets from the inside out.
- Reverse substrings enclosed by brackets.
- Remove matched character groups.

### Core Intuition

Push characters onto a stack until a closing bracket
is encountered.

When a closing bracket appears:

1. Pop characters until reaching the opening bracket.
2. Reverse the popped characters to restore their order.
3. Remove the opening bracket.
4. Extract the complete repetition count.
5. Repeat the substring and push the result back.

### Example

```python
s = "3[a2[c]]"
```

After reading:

```python
"3[a2[c"
```

Stack:

```python
["3", "[", "a", "2", "[", "c"]
```

First closing bracket:

```python
substring = "c"

count = 2
```

Decode:

```python
"c" * 2

# "cc"
```

Updated stack:

```python
["3", "[", "a", "c", "c"]
```

Second closing bracket:

```python
substring = "acc"

count = 3
```

Decode:

```python
"acc" * 3

# "accaccacc"
```

### Template

```python
stack = []

for ch in s:
    if ch != "]":
        stack.append(ch)

    else:
        chars = []

        while stack[-1] != "[":
            chars.append(stack.pop())

        stack.pop()

        digits = []

        while stack and stack[-1].isdigit():
            digits.append(stack.pop())

        count = int("".join(reversed(digits)))

        substring = "".join(reversed(chars))

        stack.extend(substring * count)

return "".join(stack)
```

### Why Reverse the Popped Characters?

Consider:

```python
stack = ["3", "[", "a", "b", "c"]
```

Popping produces:

```python
["c", "b", "a"]
```

The original substring was:

```python
"abc"
```

Therefore, the popped characters must be reversed before
constructing the decoded substring.

### Why Reverse the Popped Digits?

Consider:

```python
s = "12[ab]"
```

The digits are popped in this order:

```python
["2", "1"]
```

Joining directly would produce:

```python
"21"
```

Reversing before joining produces:

```python
"12"
```

### Comparison with State-Based Parsing

| Feature | Character Stack | State Stack |
|---------|-----------------|-------------|
| Stack Contents | Individual characters | Previous string and count |
| Digit Processing | During closing bracket | During forward traversal |
| Character Reversal | Required | Not required |
| Multi-Digit Handling | Reverse popped digits | Number accumulation |
| Nested Parsing | Supported | Supported |
| Intermediate Copying | Can be substantial | Depends on string construction |
| Implementation | More operations | More direct |

---

## Variation 10 — Recursive String Parsing

### When to Use

- Nested encoded strings.
- Nested arithmetic expressions.
- Hierarchical input structures.
- Problems where inner expressions follow the same rules
  as outer expressions.

### Core Intuition

Each opening bracket represents a smaller version of
the original decoding problem.

We can recursively decode the substring inside the
brackets and return its expanded result to the caller.

### Example

```python
s = "3[a2[c]]"
```

### Recursive Processing

| Recursion Level | Current Expression | Returned Result |
|-----------------|--------------------|-----------------|
| 2 | `c` | `"c"` |
| 1 | `a2[c]` | `"acc"` |
| 0 | `3[a2[c]]` | `"accaccacc"` |

### Approach

1. Maintain an index pointing to the current input character.
2. Accumulate digits to build the repetition count.
3. Recursively process the substring after an opening bracket.
4. Return the current decoded string when a closing bracket is found.
5. Repeat the returned substring and append it to the outer result.

### Template

```python
def decodeString(s):
    index = 0

    def decode():
        nonlocal index

        curr = []
        count = 0

        while index < len(s):
            ch = s[index]
            index += 1

            if ch.isdigit():
                count = count * 10 + int(ch)

            elif ch == "[":
                inner = decode()

                curr.append(inner * count)

                count = 0

            elif ch == "]":
                break

            else:
                curr.append(ch)

        return "".join(curr)

    return decode()
```

### Why Use nonlocal?

The input index is shared across recursive calls.

```python
nonlocal index
```

This allows the inner function to update the variable
defined in the enclosing function.

When the inner call finishes, the outer call continues
from the correct input position.

### Base Case

The current recursive call finishes when:

- A closing bracket is encountered.
- The end of the input string is reached.

### Stack vs Recursion

| Feature | Explicit Stack | Recursion |
|---------|----------------|-----------|
| State Storage | Python list | Function call stack |
| Nested Expression Handling | Push and pop | Recursive function calls |
| Index Management | Usually direct traversal | Shared or returned index |
| Recursion Depth Limit | Not applicable | Applicable |
| Structural Space | O(d) | O(d) |
| Readability | Explicit state transitions | Natural nested structure |

Where d represents the maximum nesting depth.

---

## Variation 11 — Efficient String Building Using List and Join

### When to Use

- Constructing long strings.
- Repeatedly appending characters.
- Processing large decoded outputs.
- Avoiding repeated immutable string construction.

### Approach 1 — Repeated String Concatenation

```python
result = ""

for ch in s:
    result += ch
```

Python strings are immutable.

Repeated concatenation can require copying previously
constructed characters.

### Example

```python
s = "abcd"
```

| Iteration | Result | Result Length |
|-----------|--------|---------------|
| 1 | `"a"` | 1 |
| 2 | `"ab"` | 2 |
| 3 | `"abc"` | 3 |
| 4 | `"abcd"` | 4 |

If every concatenation copies the existing string:

```text
1 + 2 + 3 + 4 = 10
```

General case:

```text
1 + 2 + 3 + ... + n

= n × (n + 1) / 2

= O(n²)
```

Some Python implementations optimize certain concatenations,
but we should avoid depending on that optimization.

---

### Approach 2 — List Append and Join

```python
result = []

for ch in s:
    result.append(ch)

return "".join(result)
```

### Dry Run

```python
s = "abcd"
```

| Iteration | List |
|-----------|------|
| 1 | `["a"]` |
| 2 | `["a", "b"]` |
| 3 | `["a", "b", "c"]` |
| 4 | `["a", "b", "c", "d"]` |

Final operation:

```python
"".join(result)
```

Output:

```python
"abcd"
```

### Complexity

```text
Appending n characters = O(n) amortized

Joining n characters = O(n)

Total = O(n)
```

### Comparison

| Feature | Repeated Concatenation | List + Join |
|---------|------------------------|-------------|
| Basic Operation | `result += ch` | `result.append(ch)` |
| Worst-Case Construction Time | O(n²) | O(n) |
| Final String Conversion | Already a string | Required |
| Intermediate Storage | Temporary strings | List of references |
| Predictable for Large Outputs | Less predictable | Yes |

### Application in Decode String

```python
stack = []

curr = []
count = 0

for ch in s:
    if ch.isdigit():
        count = count * 10 + int(ch)

    elif ch == "[":
        stack.append((curr, count))

        curr = []
        count = 0

    elif ch == "]":
        previous, repeat = stack.pop()

        previous.append("".join(curr) * repeat)

        curr = previous

    else:
        curr.append(ch)

return "".join(curr)
```

This avoids repeated concatenation for individual letters.

Nested decoded strings can still be copied during expansion
and joining, so total decoding time must account for those
intermediate operations.

---

# 5. Important Python Concepts

## String Immutability

Python strings cannot be modified directly after creation.

### Incorrect

```python
s = "hello"

s[0] = "H"
```

Error:

```text
TypeError: 'str' object does not support item assignment
```

### Correct — Create a New String

```python
s = "hello"

s = "H" + s[1:]

print(s)
```

Output:

```python
"Hello"
```

### Correct — Use a Character List

```python
s = "hello"

chars = list(s)

chars[0] = "H"

s = "".join(chars)

print(s)
```

Output:

```python
"Hello"
```

---

## isdigit() vs isnumeric() vs isdecimal()

These methods are similar but recognize different sets
of numeric characters.

### isdecimal()

Checks whether all characters are decimal digits.

```python
"123".isdecimal()

# True
```

### isdigit()

Recognizes decimal digits and certain additional digit
characters, including superscript digits.

```python
"123".isdigit()

# True
```

```python
"²".isdigit()

# True
```

### isnumeric()

Recognizes a broader range of numeric characters, including
some fractions and other Unicode numeric symbols.

```python
"½".isnumeric()

# True
```

### Comparison

| Character | isdecimal() | isdigit() | isnumeric() |
|-----------|-------------|-----------|-------------|
| `"5"` | True | True | True |
| `"123"` | True | True | True |
| `"²"` | False | True | True |
| `"½"` | False | False | True |
| `"a"` | False | False | False |
| `"["` | False | False | False |
| `"-5"` | False | False | False |

### Which Should We Use in LC 394?

```python
ch.isdigit()
```

The problem guarantees standard decimal digits,
so `isdigit()`, `isnumeric()` and `isdecimal()` all work
for the given input.

For arbitrary input where only ASCII digits are permitted:

```python
"0" <= ch <= "9"
```

For general Unicode decimal digits compatible with decimal
integer parsing:

```python
ch.isdecimal()
```

### Important Observation

Some characters recognized by `isdigit()` and `isnumeric()`
cannot be converted directly using `int()`.

Example:

```python
int("²")

# ValueError
```

---

## int() vs str()

### Convert String to Integer

```python
s = "123"

num = int(s)

print(num)

# 123
```

### Convert Integer to String

```python
num = 123

s = str(num)

print(s)

# "123"
```

### Important Difference

```python
"2" + "3"

# "23"
```

```python
int("2") + int("3")

# 5
```

### String Multiplication

```python
"ab" * 3

# "ababab"
```

Incorrect:

```python
"ab" * "3"

# TypeError
```

Correct:

```python
"ab" * int("3")

# "ababab"
```

---

## Python String Methods

```python
s = "  Hello World  "
```

### Remove Surrounding Whitespace

```python
s.strip()

# "Hello World"
```

### Remove Leading Whitespace

```python
s.lstrip()

# "Hello World  "
```

### Remove Trailing Whitespace

```python
s.rstrip()

# "  Hello World"
```

### Convert to Lowercase

```python
s.lower()

# "  hello world  "
```

### Convert to Uppercase

```python
s.upper()

# "  HELLO WORLD  "
```

### Replace Substring

```python
s.replace("World", "Python")

# "  Hello Python  "
```

### Find Substring Position

```python
"hello".find("ll")

# 2
```

### Count Occurrences

```python
"banana".count("a")

# 3
```

### Check Prefix

```python
"leetcode".startswith("leet")

# True
```

### Check Suffix

```python
"leetcode".endswith("code")

# True
```

---

## split() vs join()

### split()

Converts a string into a list of substrings.

```python
s = "Python Java Go"

words = s.split()

print(words)
```

Output:

```python
["Python", "Java", "Go"]
```

### Split Using a Specific Delimiter

```python
s = "a,b,c,d"

result = s.split(",")
```

Output:

```python
["a", "b", "c", "d"]
```

### join()

Combines an iterable of strings into a single string.

```python
chars = ["a", "b", "c"]

result = "".join(chars)
```

Output:

```python
"abc"
```

### Join Using a Space

```python
words = ["Hello", "World"]

result = " ".join(words)
```

Output:

```python
"Hello World"
```

### Join Using a Delimiter

```python
words = ["a", "b", "c"]

result = "-".join(words)
```

Output:

```python
"a-b-c"
```

### Important Difference

```python
s = "a  b   c"
```

```python
s.split()

# ["a", "b", "c"]
```

```python
s.split(" ")

# ["a", "", "b", "", "", "c"]
```

Calling `split()` without an argument groups consecutive
whitespace characters.

---

## append() vs extend()

### append()

Adds the entire object as one element.

```python
stack = []

stack.append("abc")

print(stack)
```

Output:

```python
["abc"]
```

### extend()

Adds each character from the iterable individually.

```python
stack = []

stack.extend("abc")

print(stack)
```

Output:

```python
["a", "b", "c"]
```

### Tuple Example

```python
stack = []

stack.append(("abc", 3))
```

Output:

```python
[("abc", 3)]
```

If we use:

```python
stack = []

stack.extend(("abc", 3))
```

Output:

```python
["abc", 3]
```

### Comparison

| Operation | Result |
|-----------|--------|
| `stack.append("abc")` | `["abc"]` |
| `stack.extend("abc")` | `["a", "b", "c"]` |
| `stack.append(("abc", 3))` | `[("abc", 3)]` |
| `stack.extend(("abc", 3))` | `["abc", 3]` |

### Important Rule

Use `append()` when storing a complete parsing state
as one stack entry.

---

## Tuple Packing and Unpacking

### Tuple Packing

```python
curr = "abc"
count = 3

state = (curr, count)
```

Result:

```python
("abc", 3)
```

### Tuple Unpacking

```python
prev_string, repeat_count = state
```

Result:

```python
prev_string = "abc"

repeat_count = 3
```

### Stack Application

```python
stack = []

stack.append(("abc", 3))

prev_string, repeat_count = stack.pop()
```

### Why Is This Useful?

Related information can be stored and retrieved together
without manually maintaining multiple stack operations.

This is useful in:

- String parsing.
- Nested expressions.
- Graph traversal.
- Tree traversal.
- Backtracking.
- State-based dynamic programming.

---

## Stack pop() vs pop(0)

### pop()

```python
stack = [1, 2, 3]

stack.pop()

# 3
```

Removes the last element.

Time Complexity: O(1) amortized

### pop(0)

```python
values = [1, 2, 3]

values.pop(0)

# 1
```

Removes the first element.

All remaining elements must shift one position.

Time Complexity: O(n)

### Important Rule

For stack-based problems:

```python
stack.append(value)

stack.pop()
```

For efficient queue operations:

```python
from collections import deque

queue = deque()

queue.append(value)

queue.popleft()
```

---

## Resetting Variables

When entering a new bracket, reset the current string
and repetition count.

```python
stack.append((curr, count))

curr = ""

count = 0
```

### Why Reset the Current String?

The substring inside the new bracket must be constructed
independently from the previous string.

### Why Reset the Count?

The previous repetition count belongs to the newly opened
bracket.

It has already been preserved in the stack.

Future digits must form a separate repetition count.

### Example

```python
s = "3[a2[c]]"
```

If count is not reset after processing `3[`:

```python
count = 3
```

After reading `2`:

```python
count = 3 * 10 + 2

# 32
```

Expected count:

```python
2
```

### Memory Trick

```text
Save Before Resetting.

Reset Before Entering.

Restore Before Combining.
```

---

## Mutable vs Immutable State in a Stack

### Using Strings

```python
curr = "abc"

stack.append((curr, 3))

curr = ""
```

The saved string remains `"abc"` because strings are immutable
and `curr` is reassigned.

### Using Lists

```python
curr = ["a", "b", "c"]

stack.append((curr, 3))

curr = []
```

This is also correct because `curr` now refers to a new list.

### Common Mistake

```python
curr = ["a", "b", "c"]

stack.append((curr, 3))

curr.clear()
```

The saved list is also cleared because both references point
to the same mutable object.

### Correct Approach

```python
stack.append((curr, count))

curr = []
```

Create a new list when starting a nested expression.

---

# 6. Problems Practiced

## Problem 1 — LC 394: Decode String

[LeetCode Problem](https://leetcode.com/problems/decode-string/)

**Difficulty:** Medium

**Pattern:** Stack + String Parsing

### Problem

Given an encoded string, return its decoded string.

The encoding follows the rule:

```text
k[encoded_string]
```

The string inside the square brackets must be repeated
exactly k times.

The input is guaranteed to be valid and can contain
nested encoded strings.

### Constraints

- `1 <= s.length <= 30`
- `1 <= k <= 300`
- The input contains lowercase English letters, digits and brackets.
- Input expressions are valid.
- The decoded string length does not exceed `10⁵`.

---

### Example 1 — Consecutive Encoded Strings

```python
s = "3[a]2[bc]"
```

Explanation:

```text
3[a] → aaa

2[bc] → bcbc
```

Combined result:

```python
"aaabcbc"
```

---

### Example 2 — Nested Encoded String

```python
s = "3[a2[c]]"
```

Explanation:

```text
2[c] → cc

a2[c] → acc

3[acc] → accaccacc
```

Output:

```python
"accaccacc"
```

---

### Example 3 — Encoded and Plain Characters

```python
s = "2[abc]3[cd]ef"
```

Explanation:

```text
2[abc] → abcabc

3[cd] → cdcdcd

ef → ef
```

Output:

```python
"abcabccdcdcdef"
```

---

### Example 4 — Multi-Digit Repetition Count

```python
s = "12[a]"
```

Output:

```python
"aaaaaaaaaaaa"
```

---

### Example 5 — Plain String

```python
s = "leetcode"
```

Output:

```python
"leetcode"
```

---

### Brute Force — Repeated String Expansion

### Core Intuition

Find the innermost encoded substring, decode it and
replace the encoded portion with its expanded result.

Repeat this process until no brackets remain.

### Approach

1. Find the first closing bracket.
2. Find the nearest opening bracket before that closing bracket.
3. Extract the enclosed substring.
4. Extract all consecutive digits immediately before the opening bracket.
5. Replace the encoded portion with the repeated substring.
6. Continue until no brackets remain.

### Why Find the First Closing Bracket?

The first closing bracket always completes an innermost
expression in a valid encoded string.

Consider:

```python
s = "3[a2[c]]"
```

The first closing bracket belongs to:

```python
"2[c]"
```

This expression must be decoded before processing the
surrounding expression.

### Brute Force Implementation

```python
def decodeString(s):
    while "]" in s:

        # Find the first completed inner expression
        close = s.index("]")

        # Find its corresponding opening bracket
        opening = s.rfind("[", 0, close)

        # Extract the encoded substring
        substring = s[opening + 1:close]

        # Find the beginning of the repetition count
        start = opening - 1

        while start >= 0 and s[start].isdigit():
            start -= 1

        count = int(s[start + 1:opening])

        # Decode and replace the encoded portion
        decoded = substring * count

        s = s[:start + 1] + decoded + s[close + 1:]

    return s
```

---

### Brute Force Dry Run

```python
s = "3[a2[c]]"
```

### Iteration 1

First closing bracket:

```python
close = 6
```

Nearest opening bracket:

```python
opening = 4
```

Extract substring:

```python
substring = "c"
```

Extract repetition count:

```python
count = 2
```

Decode:

```python
decoded = "c" * 2

# "cc"
```

Replace:

```python
s = "3[acc]"
```

---

### Iteration 2

First closing bracket:

```python
close = 5
```

Nearest opening bracket:

```python
opening = 1
```

Extract substring:

```python
substring = "acc"
```

Extract repetition count:

```python
count = 3
```

Decode:

```python
decoded = "acc" * 3

# "accaccacc"
```

Replace:

```python
s = "accaccacc"
```

No brackets remain.

### Brute Force Summary

| Iteration | Current String | Encoded Portion | Replacement |
|-----------|----------------|-----------------|-------------|
| Initial | `"3[a2[c]]"` | — | — |
| 1 | `"3[a2[c]]"` | `"2[c]"` | `"cc"` |
| 2 | `"3[acc]"` | `"3[acc]"` | `"accaccacc"` |

Output:

```python
"accaccacc"
```

### Complexity Analysis

Let:

```text
n = Length of encoded input

L = Length of decoded output

b = Number of bracket pairs
```

Every iteration may scan and reconstruct a string
containing both encoded and decoded portions.

A conservative worst-case upper bound is:

```text
Time Complexity = O(b × (n + L))

Since b = O(n):

Time Complexity = O(n × (n + L))
```

```text
Space Complexity = O(n + L)
```

### Bottleneck

- Repeatedly searches for opening and closing brackets.
- Repeatedly scans previously processed portions.
- Creates intermediate substrings.
- Reconstructs the entire working string after each expansion.
- Performs unnecessary copying for nested expressions.

We can improve the parsing process by maintaining a stack
and traversing the encoded input once.

---

### Approach 1 — Stack Using Separate Entries

This is the original submitted approach.

### Core Intuition

Whenever we encounter an opening bracket, temporarily
save the current string and repetition count.

When we encounter a closing bracket, retrieve the saved
information and combine it with the decoded inner string.

### Important Variables

| Variable | Purpose |
|----------|---------|
| `curr` | Current substring being constructed |
| `st` | Stores previous strings and repetition counts |
| `count` | Current repetition count |
| `num` | Repetition count retrieved from stack |
| `prev_string` | Previous string retrieved from stack |

### Character Processing Rules

| Character Type | Action |
|----------------|--------|
| Digit | Build repetition count |
| Opening bracket `[` | Push current string and count |
| Closing bracket `]` | Pop count and previous string |
| Alphabet | Append to current string |

### Approach

1. Initialize an empty stack, empty string and count of zero.
2. Traverse the encoded string character by character.
3. Build the complete number whenever a digit is encountered.
4. Push the current string and repetition count separately
   when encountering an opening bracket.
5. Reset the current string and count.
6. Pop the repetition count and previous string when encountering
   a closing bracket.
7. Repeat the current substring and append it to the previous string.
8. Return the final decoded string.

### Code — Approach 1

```python
class Solution:
    def decodeString(self, s: str) -> str:
        curr = ""
        st = []
        count = 0

        for ch in s:
            if ch.isdigit():
                # Build multi-digit repetition count
                count = count * 10 + int(ch)

            elif ch == "[":
                # Save current state
                st.append(curr)
                st.append(count)

                curr = ""
                count = 0

            elif ch == "]":
                # Restore state in reverse insertion order
                num = st.pop()
                prev_string = st.pop()

                curr = prev_string + curr * num

            else:
                curr += ch

        return curr
```

### Dry Run

```python
s = "3[a2[c]]"
```

Initially:

```python
curr = ""

st = []

count = 0
```

| Index | Character | Count | Current String | Stack |
|-------|-----------|-------|----------------|-------|
| 0 | `3` | 3 | `""` | `[]` |
| 1 | `[` | 0 | `""` | `["", 3]` |
| 2 | `a` | 0 | `"a"` | `["", 3]` |
| 3 | `2` | 2 | `"a"` | `["", 3]` |
| 4 | `[` | 0 | `""` | `["", 3, "a", 2]` |
| 5 | `c` | 0 | `"c"` | `["", 3, "a", 2]` |
| 6 | `]` | 0 | `"acc"` | `["", 3]` |
| 7 | `]` | 0 | `"accaccacc"` | `[]` |

Output:

```python
"accaccacc"
```

### Why Do We Pop the Number First?

Push order:

```python
st.append(curr)

st.append(count)
```

Current stack:

```python
["a", 2]
```

The most recently pushed value is the repetition count.

Therefore:

```python
num = st.pop()

# 2

prev_string = st.pop()

# "a"
```

### Key Takeaways — Approach 1

- The implementation correctly follows LIFO.
- Two stack entries are maintained per nested level.
- The repetition count must be popped before the previous string.
- Multi-digit numbers are handled using decimal accumulation.
- Previous information must be saved before resetting variables.
- Nested expressions are decoded from the inside out.

---

### Approach 2 — Stack Using Tuple Packing and Unpacking

### Core Intuition

The current string and repetition count belong to the
same parsing state.

Instead of storing them separately, store them together
as a tuple.

```python
stack.append((curr, count))
```

When the closing bracket appears, retrieve both values
with a single pop operation.

```python
prev_string, repeat_count = stack.pop()
```

### Important Variables

| Variable | Purpose |
|----------|---------|
| `stack` | Stores previous parsing states |
| `curr` | Current decoded string for the active level |
| `count` | Repetition count being constructed |
| `prev_string` | Decoded prefix from the outer level |
| `repeat_count` | Number of times to repeat the current substring |

### Initialization

```python
stack = []

curr = ""

count = 0
```

### Approach

1. Initialize an empty stack, current string and repetition count.
2. If the character is a digit, build the complete repetition count.
3. If the character is an opening bracket, push the current
   string and count as a tuple and reset both variables.
4. If the character is a closing bracket, pop the previous
   string and count, repeat the current string and combine them.
5. Otherwise, append the character to the current string.
6. Return the final decoded string.

---

### Step 1 — Process Digits

```python
if ch.isdigit():
    count = count * 10 + int(ch)
```

This handles both single-digit and multi-digit repetition counts.

### Example

```python
s = "123[a]"
```

```text
'1' → 0 × 10 + 1 = 1

'2' → 1 × 10 + 2 = 12

'3' → 12 × 10 + 3 = 123
```

Final repetition count:

```python
123
```

---

### Step 2 — Process Opening Bracket

```python
elif ch == "[":
    stack.append((curr, count))

    curr = ""
    count = 0
```

The opening bracket indicates the beginning of a new
nested expression.

We preserve the outer string and repetition count before
constructing the inner substring.

### Example

```python
curr = "abc"

count = 3
```

After saving:

```python
stack = [("abc", 3)]
```

After resetting:

```python
curr = ""

count = 0
```

---

### Step 3 — Process Alphabet Characters

```python
else:
    curr += ch
```

Alphabet characters belong to the current active expression.

### Example

```python
curr = ""

ch = "a"

curr += ch
```

Result:

```python
"a"
```

Next character:

```python
ch = "b"

curr += ch
```

Result:

```python
"ab"
```

---

### Step 4 — Process Closing Bracket

```python
elif ch == "]":
    prev_string, repeat_count = stack.pop()

    curr = prev_string + curr * repeat_count
```

A closing bracket indicates that the current nested expression
has been completely processed.

We restore the previous parsing state and append the
expanded substring.

### Formula

```python
curr = prev_string + curr * repeat_count
```

### Example

```python
prev_string = "a"

curr = "c"

repeat_count = 2
```

```python
curr = "a" + "c" * 2
```

```python
curr = "a" + "cc"
```

Result:

```python
"acc"
```

---

### Complete Dry Run 1 — Nested Encoded String

```python
s = "3[a2[c]]"
```

Initially:

```python
stack = []

curr = ""

count = 0
```

### Index 0 — Character `3`

The character is a digit.

```python
count = count * 10 + int("3")

count = 0 * 10 + 3

# 3
```

Current state:

```python
stack = []

curr = ""

count = 3
```

---

### Index 1 — Character `[` 

Save the current string and repetition count.

```python
stack.append(("", 3))
```

Reset both variables.

```python
curr = ""

count = 0
```

Current state:

```python
stack = [
    ("", 3)
]

curr = ""

count = 0
```

---

### Index 2 — Character `a`

The character is an alphabet.

```python
curr += "a"
```

Current state:

```python
stack = [
    ("", 3)
]

curr = "a"

count = 0
```

---

### Index 3 — Character `2`

Build the repetition count.

```python
count = 0 * 10 + 2

# 2
```

Current state:

```python
stack = [
    ("", 3)
]

curr = "a"

count = 2
```

---

### Index 4 — Character `[` 

Save the current parsing state.

```python
stack.append(("a", 2))
```

Reset the current string and count.

```python
curr = ""

count = 0
```

Current state:

```python
stack = [
    ("", 3),
    ("a", 2)
]

curr = ""

count = 0
```

The stack now contains two nested expression states.

---

### Index 5 — Character `c`

Append the character.

```python
curr += "c"
```

Current state:

```python
stack = [
    ("", 3),
    ("a", 2)
]

curr = "c"

count = 0
```

---

### Index 6 — Character `]`

The innermost encoded expression is complete.

Pop the previous state.

```python
prev_string, repeat_count = stack.pop()
```

Retrieved values:

```python
prev_string = "a"

repeat_count = 2
```

Decode:

```python
curr = prev_string + curr * repeat_count
```

```python
curr = "a" + "c" * 2
```

```python
curr = "a" + "cc"
```

Result:

```python
curr = "acc"
```

Current state:

```python
stack = [
    ("", 3)
]

curr = "acc"

count = 0
```

---

### Index 7 — Character `]`

The outer encoded expression is complete.

Pop the previous state.

```python
prev_string, repeat_count = stack.pop()
```

Retrieved values:

```python
prev_string = ""

repeat_count = 3
```

Decode:

```python
curr = "" + "acc" * 3
```

Result:

```python
curr = "accaccacc"
```

Current state:

```python
stack = []

curr = "accaccacc"

count = 0
```

### Final Output

```python
"accaccacc"
```

### Complete Dry Run Summary

| Index | Character | Count | Current String | Stack |
|-------|-----------|-------|----------------|-------|
| Initial | — | 0 | `""` | `[]` |
| 0 | `3` | 3 | `""` | `[]` |
| 1 | `[` | 0 | `""` | `[("", 3)]` |
| 2 | `a` | 0 | `"a"` | `[("", 3)]` |
| 3 | `2` | 2 | `"a"` | `[("", 3)]` |
| 4 | `[` | 0 | `""` | `[("", 3), ("a", 2)]` |
| 5 | `c` | 0 | `"c"` | `[("", 3), ("a", 2)]` |
| 6 | `]` | 0 | `"acc"` | `[("", 3)]` |
| 7 | `]` | 0 | `"accaccacc"` | `[]` |

---

### Dry Run 2 — Consecutive Encoded Strings

```python
s = "3[a]2[bc]"
```

Initially:

```python
stack = []

curr = ""

count = 0
```

| Index | Character | Count | Current String | Stack |
|-------|-----------|-------|----------------|-------|
| 0 | `3` | 3 | `""` | `[]` |
| 1 | `[` | 0 | `""` | `[("", 3)]` |
| 2 | `a` | 0 | `"a"` | `[("", 3)]` |
| 3 | `]` | 0 | `"aaa"` | `[]` |
| 4 | `2` | 2 | `"aaa"` | `[]` |
| 5 | `[` | 0 | `""` | `[("aaa", 2)]` |
| 6 | `b` | 0 | `"b"` | `[("aaa", 2)]` |
| 7 | `c` | 0 | `"bc"` | `[("aaa", 2)]` |
| 8 | `]` | 0 | `"aaabcbc"` | `[]` |

### First Closing Bracket

```python
prev_string = ""

repeat_count = 3

curr = "a"
```

```python
curr = "" + "a" * 3

# "aaa"
```

### Second Opening Bracket

The previously decoded string must be preserved.

```python
stack.append(("aaa", 2))
```

### Second Closing Bracket

```python
prev_string = "aaa"

repeat_count = 2

curr = "bc"
```

```python
curr = "aaa" + "bc" * 2

# "aaabcbc"
```

Output:

```python
"aaabcbc"
```

### Important Observation

The previous decoded substring must remain unchanged.

Only the newly processed substring should be repeated.

---

### Dry Run 3 — Multi-Digit Repetition Count

```python
s = "12[a]"
```

| Index | Character | Calculation | Count | Current String | Stack |
|-------|-----------|-------------|-------|----------------|-------|
| 0 | `1` | 0 × 10 + 1 | 1 | `""` | `[]` |
| 1 | `2` | 1 × 10 + 2 | 12 | `""` | `[]` |
| 2 | `[` | Save and reset | 0 | `""` | `[("", 12)]` |
| 3 | `a` | Append | 0 | `"a"` | `[("", 12)]` |
| 4 | `]` | Repeat 12 times | 0 | `"aaaaaaaaaaaa"` | `[]` |

Output:

```python
"aaaaaaaaaaaa"
```

### Important Observation

The following formula handles repetition counts with
any permitted number of digits.

```python
count = count * 10 + int(ch)
```

---

### Dry Run 4 — Plain Characters Before and After Encoding

```python
s = "abc2[de]fg"
```

| Index | Character | Count | Current String | Stack |
|-------|-----------|-------|----------------|-------|
| 0 | `a` | 0 | `"a"` | `[]` |
| 1 | `b` | 0 | `"ab"` | `[]` |
| 2 | `c` | 0 | `"abc"` | `[]` |
| 3 | `2` | 2 | `"abc"` | `[]` |
| 4 | `[` | 0 | `""` | `[("abc", 2)]` |
| 5 | `d` | 0 | `"d"` | `[("abc", 2)]` |
| 6 | `e` | 0 | `"de"` | `[("abc", 2)]` |
| 7 | `]` | 0 | `"abcdede"` | `[]` |
| 8 | `f` | 0 | `"abcdedef"` | `[]` |
| 9 | `g` | 0 | `"abcdedefg"` | `[]` |

Output:

```python
"abcdedefg"
```

### Important Observation

Plain characters outside brackets remain part of the
current output.

They must be preserved when entering another encoded
expression.

---

### Dry Run 5 — Multiple Nested Levels

```python
s = "2[a3[b2[c]]]"
```

### Decode the Innermost Expression

```python
2[c]

# "cc"
```

Updated expression:

```text
2[a3[bcc]]
```

### Decode the Middle Expression

```python
"bcc" * 3

# "bccbccbcc"
```

Updated expression:

```text
2[abccbccbcc]
```

### Decode the Outer Expression

```python
"abccbccbcc" * 2
```

Output:

```python
"abccbccbccabccbccbcc"
```

### Stack Evolution

| Character | Count | Current String | Stack |
|-----------|-------|----------------|-------|
| `2` | 2 | `""` | `[]` |
| `[` | 0 | `""` | `[("", 2)]` |
| `a` | 0 | `"a"` | `[("", 2)]` |
| `3` | 3 | `"a"` | `[("", 2)]` |
| `[` | 0 | `""` | `[("", 2), ("a", 3)]` |
| `b` | 0 | `"b"` | `[("", 2), ("a", 3)]` |
| `2` | 2 | `"b"` | `[("", 2), ("a", 3)]` |
| `[` | 0 | `""` | `[("", 2), ("a", 3), ("b", 2)]` |
| `c` | 0 | `"c"` | `[("", 2), ("a", 3), ("b", 2)]` |
| `]` | 0 | `"bcc"` | `[("", 2), ("a", 3)]` |
| `]` | 0 | `"abccbccbcc"` | `[("", 2)]` |
| `]` | 0 | `"abccbccbccabccbccbcc"` | `[]` |

---

### Dry Run 6 — No Encoded Expression

```python
s = "leetcode"
```

Every character is an alphabet.

No stack operations are required.

| Character | Current String |
|-----------|----------------|
| `l` | `"l"` |
| `e` | `"le"` |
| `e` | `"lee"` |
| `t` | `"leet"` |
| `c` | `"leetc"` |
| `o` | `"leetco"` |
| `d` | `"leetcod"` |
| `e` | `"leetcode"` |

Output:

```python
"leetcode"
```

---

### Important Edge Case — Repetition Count of One

```python
s = "1[abc]"
```

```python
curr = "" + "abc" * 1
```

Output:

```python
"abc"
```

The decoding operation is still required even though the
substring appears only once.

---

### Why Do We Need to Save the Previous String?

Consider:

```python
s = "abc3[d]"
```

Before entering the bracket:

```python
curr = "abc"

count = 3
```

If we save only the repetition count and reset `curr`,
we lose the previously processed string.

Incorrect output:

```python
"ddd"
```

Correct output:

```python
"abcddd"
```

Therefore, both the previous string and repetition count
must be preserved.

---

### Why Do We Reset Both Variables?

Consider:

```python
s = "3[a2[c]]"
```

At the first opening bracket:

```python
curr = ""

count = 3
```

After saving, we must reset:

```python
curr = ""

count = 0
```

If count remains 3, the next digit 2 produces:

```python
count = 3 * 10 + 2

# 32
```

The inner expression would incorrectly repeat 32 times.

Similarly, failing to reset the string allows characters
from the outer expression to enter the inner expression.

---

### Why Don't We Reset Count After Every Closing Bracket?

In this implementation, count is reset to zero whenever
an opening bracket is encountered.

The previous repetition count is stored in the stack.

At a closing bracket, we retrieve it into a separate variable.

```python
prev_string, repeat_count = stack.pop()
```

The running `count` variable remains zero for valid inputs.

Therefore, an additional reset after the closing bracket
is unnecessary.

---

### Code — Approach 2

```python
class Solution:
    def decodeString(self, s: str) -> str:
        stack = []
        curr = ""
        count = 0

        for ch in s:
            if ch.isdigit():
                # Build multi-digit repetition count
                count = count * 10 + int(ch)

            elif ch == "[":
                # Save previous parsing state
                stack.append((curr, count))

                curr = ""
                count = 0

            elif ch == "]":
                # Restore and decode previous state
                prev_string, repeat_count = stack.pop()

                curr = prev_string + curr * repeat_count

            else:
                # Append regular characters
                curr += ch

        return curr
```

### Complexity Analysis

Let:

```text
n = Length of encoded input

L = Length of decoded output

d = Maximum nesting depth

W = Total characters copied during intermediate
    string construction and expansion
```

### Input Traversal

Each encoded character is processed once.

```text
O(n)
```

### Stack Operations

Each opening bracket causes one push.

Each closing bracket causes one pop.

```text
O(n)
```

### String Construction

String operations require time proportional to the amount
of data constructed or copied.

```python
curr += ch
```

```python
curr = prev_string + curr * repeat_count
```

These operations may copy previously constructed strings.

Therefore:

```text
String Construction = O(W)
```

### Total Time Complexity

```text
O(n + W)
```

A conservative worst-case upper bound for this implementation
is:

```text
O(n + n × L)
```

This accounts for repeated copying during concatenation
and nested expansion.

### Space Complexity

```text
Stack Metadata = O(d)

Stored String Data and Temporary Results = O(L)

Total Auxiliary Space = O(d + L)

General Upper Bound = O(n + L)
```

### Why Can't We Simply Say O(n)?

Consider:

```python
s = "100[a]"
```

Encoded input length:

```python
6
```

Decoded output length:

```python
100
```

Even though the input contains only six characters,
the algorithm must construct a string containing
100 characters.

Therefore, output size must be considered when analyzing
the runtime.

### Key Takeaways — Approach 2

- Use a stack to process nested expressions.
- Store related parsing information as a tuple.
- Build multi-digit numbers using decimal accumulation.
- Save the previous state before resetting.
- Process innermost expressions first.
- Repeat only the current substring.
- Preserve previously decoded characters.
- Account for decoded output size during complexity analysis.
- Valid input guarantees matching opening and closing brackets.

---

### Approach 3 — Stack with List-Based String Building

### Core Intuition

The previous implementation repeatedly appends characters
to immutable strings.

We can store characters and decoded segments inside a list
and join them when necessary.

This avoids repeated string concatenation for ordinary
alphabet characters.

### Approach

1. Initialize an empty stack, current list and count.
2. Accumulate digits to build the repetition count.
3. Save the current list and count when entering a bracket.
4. Create a new empty list for the inner expression.
5. Join and repeat the current list when a closing bracket appears.
6. Append the expanded substring to the previous list.
7. Join the final list to construct the output string.

### Important Variables

| Variable | Purpose |
|----------|---------|
| `stack` | Stores previous lists and counts |
| `curr` | Current list of decoded fragments |
| `count` | Current repetition count |
| `previous` | Previous list of decoded fragments |
| `repeat` | Repetition count retrieved from stack |
| `decoded` | Expanded inner string |

### Code — Approach 3

```python
class Solution:
    def decodeString(self, s: str) -> str:
        stack = []
        curr = []
        count = 0

        for ch in s:
            if ch.isdigit():
                count = count * 10 + int(ch)

            elif ch == "[":
                # Save current list and repetition count
                stack.append((curr, count))

                curr = []
                count = 0

            elif ch == "]":
                # Restore previous list
                previous, repeat = stack.pop()

                # Decode completed expression
                decoded = "".join(curr) * repeat

                previous.append(decoded)

                curr = previous

            else:
                curr.append(ch)

        return "".join(curr)
```

### Dry Run

```python
s = "3[a2[c]]"
```

| Character | Count | Current List | Stack |
|-----------|-------|--------------|-------|
| `3` | 3 | `[]` | `[]` |
| `[` | 0 | `[]` | `[([], 3)]` |
| `a` | 0 | `["a"]` | `[([], 3)]` |
| `2` | 2 | `["a"]` | `[([], 3)]` |
| `[` | 0 | `[]` | `[([], 3), (["a"], 2)]` |
| `c` | 0 | `["c"]` | `[([], 3), (["a"], 2)]` |
| `]` | 0 | `["a", "cc"]` | `[([], 3)]` |
| `]` | 0 | `["accaccacc"]` | `[]` |

Final operation:

```python
"".join(curr)
```

Output:

```python
"accaccacc"
```

### Complexity

Let W represent the total number of characters processed
during intermediate joins and repetitions.

```text
Time Complexity = O(n + L + W)
```

A conservative upper bound is:

```text
O(n + (d + 1) × L)
```

```text
Space Complexity = O(n + L)
```

### Advantages

- Avoids repeated immutable string concatenation for letters.
- Uses amortized constant-time list appends.
- Groups decoded fragments together.
- Provides predictable construction for long plain strings.

### Important Limitation

Nested expressions can still require repeatedly joining
and expanding intermediate decoded fragments.

Using a list does not automatically guarantee O(n + L)
runtime for every nested input.

---

### Approach 4 — Recursive String Parsing

### Core Intuition

Every encoded substring inside brackets follows the same
rules as the complete input string.

We can recursively decode each nested substring and return
the result to its surrounding expression.

The recursion call stack automatically preserves previous
local variables.

### Approach

1. Initialize an index to traverse the input string.
2. Create a recursive helper that decodes the current level.
3. Accumulate digits to form the repetition count.
4. Recursively decode the substring after an opening bracket.
5. Repeat the returned substring and append it to the current result.
6. Stop the current recursive call when a closing bracket appears.
7. Return the combined decoded string.

### Code — Approach 4

```python
class Solution:
    def decodeString(self, s: str) -> str:
        index = 0

        def decode():
            nonlocal index

            curr = []
            count = 0

            while index < len(s):
                ch = s[index]
                index += 1

                if ch.isdigit():
                    count = count * 10 + int(ch)

                elif ch == "[":
                    # Recursively decode inner expression
                    inner = decode()

                    curr.append(inner * count)

                    count = 0

                elif ch == "]":
                    # Return to the previous expression
                    break

                else:
                    curr.append(ch)

            return "".join(curr)

        return decode()
```

### Recursive Dry Run

```python
s = "3[a2[c]]"
```

### Recursion Level 0

Read:

```text
3[
```

```python
count = 3
```

Call the recursive helper to decode the inner expression.

---

### Recursion Level 1

Read:

```text
a2[
```

```python
curr = ["a"]

count = 2
```

Call the recursive helper again.

---

### Recursion Level 2

Read:

```text
c]
```

```python
curr = ["c"]
```

Encounter the closing bracket.

Return:

```python
"c"
```

---

### Return to Level 1

Received:

```python
inner = "c"

count = 2
```

Repeat:

```python
"c" * 2

# "cc"
```

Append:

```python
curr = ["a", "cc"]
```

Encounter the next closing bracket.

Return:

```python
"".join(curr)

# "acc"
```

---

### Return to Level 0

Received:

```python
inner = "acc"

count = 3
```

Repeat:

```python
"acc" * 3

# "accaccacc"
```

Return the final result.

Output:

```python
"accaccacc"
```

### Recursion Summary

| Level | Saved Count | Inner Result | Returned Result |
|-------|-------------|--------------|-----------------|
| 2 | — | `"c"` | `"c"` |
| 1 | 2 | `"c"` | `"acc"` |
| 0 | 3 | `"acc"` | `"accaccacc"` |

### Complexity

```text
Input Traversal = O(n)

Intermediate Construction = O(W)

Time Complexity = O(n + L + W)

Recursion Stack = O(d)

Total Space Complexity = O(n + L)
```

A conservative time upper bound is O(n + (d + 1) × L).

### Key Takeaways — Recursive Approach

- Nested expressions naturally form recursive subproblems.
- Each function call maintains its own current string and count.
- The shared index prevents repeated input scanning.
- A closing bracket completes the current recursive call.
- The call stack replaces the explicit parsing stack.
- Deep nesting may encounter Python's recursion depth limit.

---

### Comparison of All Approaches

| Feature | Repeated Expansion | Separate Stack Entries | Tuple Stack | List-Based Stack | Recursion |
|---------|--------------------|------------------------|-------------|------------------|-----------|
| Input Parsing | Repeated scans | Single traversal | Single traversal | Single traversal | Shared index |
| Nested Expressions | Supported | Supported | Supported | Supported | Supported |
| Multi-Digit Numbers | Extract substring | Accumulation | Accumulation | Accumulation | Accumulation |
| State Storage | Working string | Separate entries | Tuple | Tuple containing list | Call stack |
| Structural Stack Space | None | O(d) | O(d) | O(d) | O(d) |
| Repeated Letter Concatenation | Possible | Yes | Yes | Avoided | Avoided |
| Recursion Limit | No | No | No | No | Yes |
| Implementation | Repeated replacement | Simple | Clean | Efficient fragment building | Natural nesting |
| Interview Preference | Initial explanation | Valid solution | Recommended | Optimization follow-up | Alternative solution |

### Which Approach Should We Use?

#### Stack with Separate Entries

Useful when:

- Learning stack operations.
- Understanding push and pop order.
- Practicing LIFO behavior.
- Working through the problem for the first time.

#### Stack with Tuples

Useful when:

- Multiple related variables represent one state.
- We want a readable iterative implementation.
- We need to handle nested expressions.
- We want to avoid recursion depth concerns.

#### List-Based Stack

Useful when:

- The encoded input contains long plain strings.
- Repeated character concatenation is a concern.
- We want to group intermediate decoded fragments.
- The interviewer asks about Python string construction.

#### Recursion

Useful when:

- The input has a naturally recursive structure.
- Each nested expression follows identical parsing rules.
- The nesting depth is manageable.
- The interviewer asks for an alternative approach.

### Recommended Revision Implementation

```python
class Solution:
    def decodeString(self, s: str) -> str:
        stack = []
        curr = ""
        count = 0

        for ch in s:
            if ch.isdigit():
                count = count * 10 + int(ch)

            elif ch == "[":
                stack.append((curr, count))

                curr = ""
                count = 0

            elif ch == "]":
                prev_string, repeat_count = stack.pop()

                curr = prev_string + curr * repeat_count

            else:
                curr += ch

        return curr
```

### Memory Trick

```text
DIGIT → BUILD

OPENING BRACKET → SAVE AND RESET

CLOSING BRACKET → RESTORE AND EXPAND

ALPHABET → APPEND
```

---

# 7. Important Python Tricks

```python
# Initialize empty string
curr = ""

# Initialize empty stack
stack = []

# Initialize repetition count
count = 0

# Find length of string
n = len(s)

# Traverse characters
for ch in s:
    print(ch)

# Traverse with index
for i, ch in enumerate(s):
    print(i, ch)

# Check digit
ch.isdigit()

# Check decimal digit
ch.isdecimal()

# Check numeric character
ch.isnumeric()

# Check alphabet
ch.isalpha()

# Check alphabet or digit
ch.isalnum()

# Check whitespace
ch.isspace()

# Check lowercase
ch.islower()

# Check uppercase
ch.isupper()

# Check ASCII decimal digit
"0" <= ch <= "9"

# Convert character to integer
num = int(ch)

# Convert integer to string
s = str(num)

# Convert ASCII digit to integer
num = ord(ch) - ord("0")

# Build multi-digit number
count = count * 10 + int(ch)

# Convert lowercase character to index
index = ord(ch) - ord("a")

# Convert index to lowercase character
ch = chr(ord("a") + index)

# Append character to string
curr += ch

# Concatenate two strings
result = first + second

# Repeat string
result = curr * count

# Combine previous and repeated strings
curr = prev_string + curr * repeat_count

# Push onto stack
stack.append(value)

# Peek at stack top
top = stack[-1]

# Pop from stack
value = stack.pop()

# Check whether stack is empty
is_empty = not stack

# Find stack size
size = len(stack)

# Push multiple related values
stack.append((curr, count))

# Pop and unpack related values
prev_string, repeat_count = stack.pop()

# Reset current state
curr = ""
count = 0

# Convert string into character list
chars = list(s)

# Convert character list into string
s = "".join(chars)

# Join strings with spaces
result = " ".join(words)

# Split by whitespace
words = s.split()

# Split by delimiter
parts = s.split(",")

# Reverse string
reversed_string = s[::-1]

# Reverse character list in-place
chars.reverse()

# Extract substring
substring = s[left:right + 1]

# Remove first character
result = s[1:]

# Remove last character
result = s[:-1]

# Extract last k characters
suffix = s[-k:]

# Extract first k characters
prefix = s[:k]

# Remove surrounding whitespace
s = s.strip()

# Convert to lowercase
s = s.lower()

# Convert to uppercase
s = s.upper()

# Replace a substring
s = s.replace("abc", "xyz")

# Count occurrences
frequency = s.count("a")

# Find first occurrence
index = s.find("a")

# Find last occurrence
index = s.rfind("a")

# Check prefix
s.startswith("abc")

# Check suffix
s.endswith("xyz")

# Check substring existence
exists = "abc" in s

# Append string as one element
chars.append("abc")

# Append individual characters
chars.extend("abc")

# Build a string efficiently
result = []

for ch in s:
    result.append(ch)

final_string = "".join(result)
```

---

# 8. Common Mistakes

| Mistake | Why It Fails | Correct Approach |
|---------|--------------|------------------|
| Using `count *= 10 + int(ch)` | Multiplies count by the entire expression | Use `count = count * 10 + int(ch)` |
| Using `count = int(ch)` | Overwrites previous digits | Accumulate digits |
| Forgetting to reset count | Combines unrelated repetition counts | Reset after opening bracket |
| Forgetting to reset current string | Mixes outer and inner expressions | Start a new current string |
| Resetting before saving state | Loses previous information | Push before resetting |
| Saving only repetition count | Loses previously decoded characters | Save string and count |
| Saving only current string | Loses repetition count | Save both values |
| Popping separate entries in wrong order | Retrieves incorrect types | Pop in reverse insertion order |
| Using a queue for nested expressions | Processes outer states too early | Use a stack |
| Repeating the previous string | Duplicates unrelated characters | Repeat only current substring |
| Using `(prev + curr) * count` | Repeats the outer prefix | Use `prev + curr * count` |
| Forgetting `int(ch)` | Attempts arithmetic with strings | Convert digits to integers |
| Using `stack.pop(0)` | Removes oldest state and shifts elements | Use `stack.pop()` |
| Using `extend()` for tuple states | Splits related information | Use `append((curr, count))` |
| Forgetting to reverse popped characters | Reverses decoded substring | Restore original order |
| Forgetting to reverse popped digits | Converts 12 into 21 | Reverse digit order before conversion |
| Directly modifying a string index | Strings are immutable | Use a list or construct a new string |
| Repeatedly concatenating long strings | Can introduce quadratic copying | Use list and join when appropriate |
| Using `.clear()` on a saved list | Mutates the stack's saved state | Assign a new empty list |
| Returning the stack | Stack contains previous states | Return the final current string |
| Assuming runtime is always O(n) | Ignores decoded output length | Account for output construction |
| Ignoring recursion depth | Deep nesting can exceed recursion limit | Use an explicit stack |
| Calling `pop()` on an empty stack | Raises IndexError | Validate input when necessary |
| Using `isnumeric()` for unrestricted integer conversion | Some numeric characters cannot be parsed by `int()` | Validate decimal digits |

---

## Most Important Mistake from Practice

### Incorrect Number Accumulation

```python
count *= 10 + int(ch)
```

Equivalent to:

```python
count = count * (10 + int(ch))
```

### Correct Number Accumulation

```python
count = count * 10 + int(ch)
```

### Dry Run

```python
s = "12[a]"
```

| Character | Incorrect Count | Correct Count |
|-----------|-----------------|---------------|
| Initial | 0 | 0 |
| `1` | 0 | 1 |
| `2` | 0 | 12 |

Since the incorrect count remains zero:

```python
"a" * 0

# ""
```

The correct count produces:

```python
"a" * 12

# "aaaaaaaaaaaa"
```

### Remember

Compound assignment applies the operator to the entire
right-hand side expression.

```python
x *= a + b
```

Equivalent to:

```python
x = x * (a + b)
```

It does not mean:

```python
x = x * a + b
```

---

# 9. Edge Cases Checklist

## General String Manipulation

- [x] Single character string
- [x] Multiple characters
- [x] Repeated characters
- [x] Character classification
- [x] Multiple-digit numbers
- [x] Consecutive digits
- [x] String containing letters and numbers
- [x] String containing special characters
- [x] String reversal
- [x] String multiplication
- [x] String concatenation
- [x] Large output construction

## Stack-Based Parsing

- [x] Empty initial stack
- [x] Single opening and closing bracket
- [x] Multiple nested brackets
- [x] Consecutive bracket groups
- [x] Previous string preservation
- [x] Previous count preservation
- [x] Correct push order
- [x] Correct pop order
- [x] Resetting current state
- [x] Restoring previous state
- [x] Processing innermost expression first
- [x] Empty stack after valid expression completion

## Decode String

- [x] Plain string without encoding
- [x] Single encoded character
- [x] Multiple encoded characters
- [x] Single-digit repetition count
- [x] Multi-digit repetition count
- [x] Repetition count of one
- [x] Consecutive encoded expressions
- [x] Nested encoded expressions
- [x] Multiple levels of nesting
- [x] Plain characters before encoding
- [x] Plain characters after encoding
- [x] Plain characters between encoded expressions
- [x] Multiple nested groups inside one expression
- [x] Nested multi-digit repetition counts
- [x] Large decoded output

## Additional Production Parsing Considerations

These cases are outside LC 394's guaranteed valid-input
constraints but may appear in interview follow-ups.

- [ ] Empty input string
- [ ] Unmatched opening brackets
- [ ] Unmatched closing brackets
- [ ] Missing repetition count
- [ ] Invalid characters
- [ ] Negative repetition count
- [ ] Zero repetition count
- [ ] Repetition count exceeding the allowed range
- [ ] Excessive nesting depth
- [ ] Decoded output exceeding a permitted limit

### Important Test Cases — LC 394

| Input | Expected Output | Reason |
|-------|-----------------|--------|
| `"a"` | `"a"` | Single character |
| `"abc"` | `"abc"` | No encoding |
| `"1[a]"` | `"a"` | Repetition count one |
| `"3[a]"` | `"aaa"` | Single encoded character |
| `"2[ab]"` | `"abab"` | Multiple encoded characters |
| `"3[a]2[bc]"` | `"aaabcbc"` | Consecutive encoding |
| `"3[a2[c]]"` | `"accaccacc"` | Nested encoding |
| `"2[abc]3[cd]ef"` | `"abcabccdcdcdef"` | Mixed encoding |
| `"10[a]"` | `"aaaaaaaaaa"` | Multi-digit count |
| `"12[a]"` | `"aaaaaaaaaaaa"` | Multi-digit accumulation |
| `"abc2[de]fg"` | `"abcdedefg"` | Plain prefix and suffix |
| `"2[a]b3[c]"` | `"aabccc"` | Plain middle character |
| `"2[3[a]]"` | `"aaaaaa"` | Nested repetition |
| `"2[a3[b]]"` | `"abbbabbb"` | Inner repetition |
| `"2[ab2[c]]"` | `"abccabcc"` | Nested substring |
| `"2[a2[b]c]"` | `"abbcabbc"` | Characters after inner brackets |
| `"2[a]2[b]2[c]"` | `"aabbcc"` | Multiple consecutive groups |
| `"2[a3[b2[c]]]"` | `"abccbccbccabccbccbcc"` | Three nesting levels |
| `"2[2[a]3[b]]"` | `"aabbbaabbb"` | Multiple inner groups |

---

# 10. Complexity Cheat Sheet

## Important Python Operation Complexities

| Operation | Time Complexity | Additional Space |
|-----------|-----------------|------------------|
| `len(s)` | O(1) | O(1) |
| `s[i]` | O(1) | O(1) |
| `ch.isdigit()` | O(1) for one character | O(1) |
| `ch.isalpha()` | O(1) for one character | O(1) |
| `int(ch)` | O(1) for one digit | O(1) |
| `ord(ch)` | O(1) | O(1) |
| `chr(num)` | O(1) | O(1) |
| `stack.append(value)` | O(1) amortized | O(1) amortized per entry |
| `stack.pop()` | O(1) amortized | O(1) |
| `stack[-1]` | O(1) | O(1) |
| `stack.pop(0)` | O(n) | O(1) auxiliary |
| `stack.append((curr, count))` | O(1) amortized | O(1) for the tuple |
| Tuple unpacking of two values | O(1) | O(1) |
| `s1 + s2` | O(n + m) | O(n + m) |
| `s * k` | O(n × k) | O(n × k) |
| `s[::-1]` | O(n) | O(n) |
| `s[left:right]` | O(k) for k characters | O(k) |
| `list(s)` | O(n) | O(n) |
| `"".join(chars)` | O(n) for n characters | O(n) |
| `s.split()` | O(n) | O(n) |
| `s.strip()` | O(n) worst case | O(n) worst case |
| `s.lower()` | O(n) | O(n) |
| `s.upper()` | O(n) | O(n) |
| `s.find(ch)` | O(n) for a single character | O(1) |
| `s.count(ch)` | O(n) for a single character | O(1) |
| `chars.reverse()` | O(n) | O(1) |

---

## Decode String Complexity Comparison

Let:

```text
n = Encoded input length

L = Decoded output length

d = Maximum nesting depth

b = Number of bracket pairs

W = Total intermediate string construction work
```

| Approach | Time Complexity | Auxiliary Space Upper Bound |
|----------|-----------------|-----------------------------|
| Repeated String Expansion | O(b × (n + L)) | O(n + L) |
| Separate Stack Entries | O(n + W) | O(n + L) |
| Tuple-Based Stack | O(n + W) | O(n + L) |
| Character Stack | O(n + (d + 1) × L) | O(n + L) |
| List-Based Stack | O(n + (d + 1) × L) | O(n + L) |
| Recursive Parsing with Lists | O(n + (d + 1) × L) | O(n + L) |

These bounds include intermediate decoded fragments.
The final returned string itself requires O(L) space.

---

## Why Is Output Length Important?

Consider:

```python
s = "100[a]"
```

Input length:

```text
6
```

Output length:

```text
100
```

Now consider:

```python
s = "100[100[a]]"
```

Inner decoding:

```text
100[a] → 100 characters
```

Outer decoding:

```text
100 × 100 = 10,000 characters
```

The encoded input is short, but the decoded output is large.

Any algorithm that explicitly returns all decoded characters
must spend at least enough time to produce those characters.

```text
Lower Bound = Ω(n + L)
```

---

## Why Is Stack Space O(d)?

Consider:

```python
s = "2[a3[b2[c]]]"
```

The maximum number of simultaneously active bracket
expressions is three.

Maximum stack state:

```python
[
    ("", 2),
    ("a", 3),
    ("b", 2)
]
```

Therefore:

```text
Maximum Stack Entries = 3
```

General case:

```text
Maximum Stack Entries = Maximum Nesting Depth
```

```text
Structural Stack Space = O(d)
```

However, each entry may reference a previously constructed
string or list containing multiple characters.

Therefore, the complete memory analysis must also include
the stored string data.

---

## Why Can Repeated String Concatenation Become O(n²)?

Consider:

```python
s = "abcdef"

curr = ""

for ch in s:
    curr += ch
```

Possible intermediate string lengths:

```text
1

2

3

4

5

6
```

Total copied characters when every concatenation rebuilds
the existing string:

```text
1 + 2 + 3 + 4 + 5 + 6 = 21
```

General formula:

```text
n × (n + 1) / 2
```

Therefore, the worst-case construction cost can be:

```text
O(n²)
```

An alternative is:

```python
chars = []

for ch in s:
    chars.append(ch)

result = "".join(chars)
```

This gives predictable linear construction time for
a flat sequence of characters.

---

## Why Can Nested Expansions Require Additional Work?

Consider:

```python
s = "1[a1[b1[c1[d]]]]"
```

Intermediate decoded strings:

```text
"d"

"cd"

"bcd"

"abcd"
```

The final output has four characters.

However, multiple intermediate strings may also be constructed.

```text
1 + 2 + 3 + 4 = 10
```

Each character may be copied across multiple nesting levels.

This is why a single traversal of the encoded input does
not automatically guarantee linear time in the encoded
input length alone.

---

# 11. Formula Revision Cheat Sheet

| Concept | Formula |
|---------|---------|
| String Length | `len(s)` |
| Character Access | `s[i]` |
| Last Character | `s[-1]` |
| Check Digit | `ch.isdigit()` |
| Check Alphabet | `ch.isalpha()` |
| Check ASCII Digit | `"0" <= ch <= "9"` |
| Convert Digit to Integer | `int(ch)` |
| Convert Integer to String | `str(num)` |
| Build Multi-Digit Number | `num = num * 10 + int(ch)` |
| ASCII Digit Conversion | `ord(ch) - ord("0")` |
| Lowercase Character Index | `ord(ch) - ord("a")` |
| Uppercase Character Index | `ord(ch) - ord("A")` |
| Index to Character | `chr(ord("a") + index)` |
| Append Character | `curr += ch` |
| Concatenate Strings | `s1 + s2` |
| Repeat String | `s * k` |
| Decode Nested String | `prev + curr * count` |
| Push State | `stack.append((curr, count))` |
| Restore State | `prev, count = stack.pop()` |
| Stack Top | `stack[-1]` |
| Check Empty Stack | `not stack` |
| Stack Size | `len(stack)` |
| Reverse String | `s[::-1]` |
| Inclusive Substring | `s[left:right + 1]` |
| Substring Length | `right - left + 1` |
| Convert String to List | `list(s)` |
| Combine Character List | `"".join(chars)` |
| Split Words | `s.split()` |
| Join Words | `" ".join(words)` |
| Remove Last Character | `s[:-1]` |
| Remove First Character | `s[1:]` |
| Maximum Stack Entries | `Maximum nesting depth` |
| Repeated String Length | `len(curr) * count` |
| Combined Decoded Length | `len(prev) + len(curr) * count` |

---

## Number Accumulation Formula

```python
num = num * 10 + int(ch)
```

### Decimal Example

```text
Input = "456"

0 × 10 + 4 = 4

4 × 10 + 5 = 45

45 × 10 + 6 = 456
```

### General Base Conversion Formula

```python
num = num * base + digit
```

For decimal numbers:

```python
base = 10
```

For binary numbers:

```python
base = 2
```

Example:

```python
s = "1011"

num = 0

for ch in s:
    num = num * 2 + int(ch)
```

Dry run:

```text
0 × 2 + 1 = 1

1 × 2 + 0 = 2

2 × 2 + 1 = 5

5 × 2 + 1 = 11
```

Output:

```python
11
```

---

## String Decoding Formula

```python
curr = prev_string + curr * repeat_count
```

### Example 1

```python
prev_string = ""

curr = "a"

repeat_count = 3
```

```python
curr = "" + "a" * 3

# "aaa"
```

### Example 2

```python
prev_string = "abc"

curr = "de"

repeat_count = 2
```

```python
curr = "abc" + "de" * 2

# "abcdede"
```

### Example 3

```python
prev_string = "a"

curr = "bc"

repeat_count = 3
```

```python
curr = "a" + "bc" * 3

# "abcbcbc"
```

### Decoded Length Formula

```python
decoded_length = len(prev_string) + len(curr) * repeat_count
```

Example:

```python
prev_string = "abc"

curr = "de"

repeat_count = 3
```

```text
Decoded Length = 3 + 2 × 3

               = 9
```

Decoded string:

```python
"abcdedede"
```

---

## Stack State Transition Cheat Sheet

| Input Character | Current String | Count | Stack Action |
|-----------------|----------------|-------|--------------|
| Digit | Unchanged | Accumulate | None |
| Opening bracket | Reset | Reset | Push previous state |
| Closing bracket | Combine decoded result | Remains zero | Pop previous state |
| Alphabet | Append character | Unchanged | None |

### Complete Parsing Template

```python
stack = []

curr = ""
count = 0

for ch in s:
    if ch.isdigit():
        count = count * 10 + int(ch)

    elif ch == "[":
        stack.append((curr, count))

        curr = ""
        count = 0

    elif ch == "]":
        prev, repeat = stack.pop()

        curr = prev + curr * repeat

    else:
        curr += ch

return curr
```

---

# 12. Interview Follow-Up Questions

## String Fundamentals

### Are Python strings mutable or immutable?

Python strings are immutable.

Once a string is created, its individual characters cannot
be modified directly.

Operations such as concatenation, replacement and slicing
generally construct new strings.

### Why can't we modify an individual string character?

A Python string does not support item assignment.

If individual character modifications are required,
convert the string into a list, modify the list and
join it back into a string.

### What is the difference between a substring and a subsequence?

A substring contains consecutive characters.

A subsequence preserves the original ordering but does
not require consecutive positions.

Example:

```python
s = "abcdef"
```

Valid substring:

```python
"bcd"
```

Valid subsequence:

```python
"ace"
```

### What is the difference between concatenation and multiplication?

Concatenation combines strings.

```python
"ab" + "cd"

# "abcd"
```

Multiplication repeats a string.

```python
"ab" * 3

# "ababab"
```

### Why can repeated string concatenation be expensive?

Strings are immutable, so concatenation may require copying
the existing characters into a newly constructed string.

Repeated operations can result in quadratic construction time.

### How would you efficiently build a long string?

Store characters or fragments inside a list and combine
them using `join()`.

```python
result = []

for ch in s:
    result.append(ch)

return "".join(result)
```

### What is the difference between append() and extend()?

`append()` inserts an entire object as one list element.

`extend()` inserts each element from an iterable separately.

### How do you identify numeric characters?

For standard LeetCode inputs containing decimal digits:

```python
ch.isdigit()
```

For strictly ASCII digits:

```python
"0" <= ch <= "9"
```

### Why multiply the previous count by ten?

Multiplication by ten shifts the existing decimal digits
one place to the left.

The new digit is then added into the units position.

### Can we use ord() instead of int()?

Yes, for ASCII digits.

```python
digit = ord(ch) - ord("0")
```

Both approaches work for the standard decimal digits
used in this problem.

---

## Stack Fundamentals

### Why do we use a stack for nested expressions?

Nested expressions must be completed in reverse order
of their opening positions.

The most recently opened expression closes first.

This matches the Last In First Out property of a stack.

### What is the difference between a stack and a queue?

| Feature | Stack | Queue |
|---------|-------|-------|
| Processing Order | LIFO | FIFO |
| Insertion | Push | Enqueue |
| Removal | Pop | Dequeue |
| Python Implementation | List | deque |
| Typical Application | Nested expressions | BFS |

### Why can't we use a normal queue for Decode String?

A queue would retrieve the earliest saved state first.

Nested expressions require the most recently saved state
to be restored first.

A stack provides the required processing order directly.

### What happens when we pop from an empty stack?

Python raises an IndexError.

```python
stack = []

stack.pop()

# IndexError: pop from empty list
```

LC 394 guarantees valid expressions.

For unrestricted input, validate the stack before popping.

### Why use a tuple inside a stack?

A tuple groups related values into one logical state.

This allows us to push and pop the previous string
and repetition count together.

### What determines the maximum stack size?

The maximum number of simultaneously active nested
expressions.

This is the maximum nesting depth of the input.

---

## LC 394 — Decode String

### Why is a stack appropriate for this problem?

The string contains nested encoded expressions.

We need to decode the innermost expression before
combining it with the surrounding expression.

A stack allows us to preserve outer information and restore
it in the required reverse order.

### What information do we store in the stack?

We store two values:

1. The string constructed before entering the bracket.
2. The repetition count associated with that bracket.

```python
stack.append((curr, count))
```

### Why do we store the previous string?

Previously decoded characters must remain available
after the inner expression is completed.

For example:

```python
s = "abc2[d]"
```

The string `"abc"` must be preserved while decoding `"d"`.

### Why do we store the repetition count?

The repetition count belongs to the current bracket.

When nested brackets appear, a new repetition count may
be encountered.

Saving the previous count prevents it from being overwritten.

### Why do we reset the string after encountering an opening bracket?

The new bracket represents an independent substring.

Resetting the string allows us to construct that substring
without including characters from the outer expression.

### Why do we reset the repetition count after an opening bracket?

The current repetition count has already been saved.

Any subsequent digits belong to another encoded expression
and must be accumulated independently.

### How do we handle multi-digit repetition counts?

Use the decimal accumulation formula.

```python
count = count * 10 + int(ch)
```

For `"123"`:

```text
1 → 12 → 123
```

### Why is `count *= 10 + int(ch)` incorrect?

It multiplies the current count by the complete expression
on the right-hand side.

```python
count = count * (10 + int(ch))
```

Since count starts at zero, it remains zero.

### What happens when we encounter a closing bracket?

We pop the previous state.

```python
prev_string, repeat_count = stack.pop()
```

Then combine the previous string with the repeated current
substring.

```python
curr = prev_string + curr * repeat_count
```

### Why don't we repeat the entire combined string?

The repetition count applies only to the substring inside
its corresponding brackets.

Consider:

```python
s = "a2[b]"
```

Correct:

```python
"a" + "b" * 2

# "abb"
```

Incorrect:

```python
("a" + "b") * 2

# "abab"
```

### How does this approach handle multiple nested brackets?

Every opening bracket creates a new saved state.

Every closing bracket retrieves the most recent state.

Therefore, each inner expression is completed before
its surrounding expression is processed.

### How does the solution handle consecutive encoded strings?

The previous decoded result remains in the current string.

When another opening bracket appears, that result is saved
as the previous string.

Example:

```python
s = "2[a]3[b]"
```

```text
2[a] → aa

3[b] → bbb

Combined → aabbb
```

### How does the solution handle plain characters?

Plain alphabet characters are directly appended to
the current string.

```python
curr += ch
```

This works for characters before, between and after
encoded expressions.

### Why don't we need to store the opening bracket itself?

The presence of a saved stack entry already represents
an active opening bracket.

Each closing bracket corresponds to the most recently
saved state.

Therefore, storing the actual bracket character is
unnecessary in the state-based implementation.

### Why do we return curr instead of the stack?

The stack temporarily stores unfinished outer expressions.

After processing a valid encoded string, every opening
bracket has been matched with a closing bracket.

The stack is empty, and `curr` contains the complete
decoded result.

### What happens if the input contains no brackets?

Every character is appended directly to the current string.

The original string is returned unchanged.

### What happens if the repetition count equals one?

The current substring is appended exactly once.

The same decoding logic handles this case without any
special condition.

### Can we solve Decode String using recursion?

Yes.

Each opening bracket begins a recursive call.

Each closing bracket completes the current recursive call.

The returned result is repeated and appended to the
outer expression.

### Which approach is preferable in an interview?

The tuple-based iterative stack is a strong default.

It provides explicit state management, straightforward
multi-digit handling and avoids recursion-depth limitations.

The recursive solution is a useful alternative when
explaining hierarchical parsing.

### Can we use two separate stacks?

Yes.

One stack can store previous strings, while another stores
repetition counts.

```python
string_stack = []
count_stack = []

curr = ""
count = 0

for ch in s:
    if ch.isdigit():
        count = count * 10 + int(ch)

    elif ch == "[":
        string_stack.append(curr)
        count_stack.append(count)

        curr = ""
        count = 0

    elif ch == "]":
        prev_string = string_stack.pop()
        repeat_count = count_stack.pop()

        curr = prev_string + curr * repeat_count

    else:
        curr += ch

return curr
```

This works, but the two stacks must remain synchronized.

A tuple-based stack keeps the related values together.

### Can we solve the problem without a stack?

Repeated string expansion can solve the problem without
an explicit stack.

Recursion can also eliminate the explicit stack, but it
still uses the function call stack internally.

### Is the time complexity simply O(n)?

The encoded characters are scanned once.

However, constructing the decoded output requires additional
work depending on the output length and intermediate
string copying.

A precise analysis includes both parsing and string construction.

```text
Time Complexity = O(n + W)
```

Where W represents the total string construction work.

### Is space complexity simply O(nesting depth)?

The number of saved stack entries is proportional to
the nesting depth.

However, saved strings and intermediate decoded fragments
also occupy memory.

Therefore, O(d) describes structural stack storage, while
O(n + L) is a general upper bound including string data.

### How would you handle invalid input?

For unrestricted input, validate:

- Every closing bracket has a matching opening bracket.
- Every opening bracket has a valid repetition count.
- The repetition count satisfies the permitted range.
- Unexpected characters are rejected.
- No unmatched opening brackets remain after traversal.
- No unfinished numerical token remains at the end.

LC 394 guarantees valid input, so these additional checks
are unnecessary for the submitted solution.

### How would you handle extremely large repetition counts?

Before expanding a substring, calculate the resulting length.

```python
new_length = len(prev_string) + len(curr) * repeat_count
```

Compare the resulting length against the permitted output size.

```python
if new_length > max_output_length:
    raise ValueError("Decoded output exceeds allowed size")
```

This prevents constructing an excessively large decoded string.

### What if the interviewer asks for the decoded length only?

We can store lengths instead of constructing actual strings.

```python
def decodedLength(s):
    stack = []

    curr_length = 0
    count = 0

    for ch in s:
        if ch.isdigit():
            count = count * 10 + int(ch)

        elif ch == "[":
            stack.append((curr_length, count))

            curr_length = 0
            count = 0

        elif ch == "]":
            prev_length, repeat_count = stack.pop()

            curr_length = prev_length + curr_length * repeat_count

        else:
            curr_length += 1

    return curr_length
```

Example:

```python
s = "3[a2[c]]"

# Output: 9
```

Under bounded integer arithmetic:

```text
Time Complexity = O(n)

Space Complexity = O(d)
```

This avoids constructing the expanded string.

### How would you prove the stack solution is correct?

Before processing each character, the current string represents
the decoded portion of the active expression processed so far.

The stack contains the saved outer strings and repetition
counts for all currently open brackets.

When an opening bracket appears, the current state is saved
and a new independent expression begins.

When a closing bracket appears, the current inner expression
has been completely decoded.

The most recent outer state is restored and combined with
the repeated inner result.

Because each closing bracket matches the most recent opening
bracket, every expression is decoded in the correct order.

After all characters are processed, the stack is empty and
the current string contains the fully decoded result.

---

# 13. Practice Tracker

## Completed Problems

- [x] [LC 394 — Decode String](https://leetcode.com/problems/decode-string/) — Medium

## Approaches Covered

### LC 394 — Decode String

- [x] Brute Force Repeated String Expansion
- [x] Character Classification
- [x] Multi-Digit Number Accumulation
- [x] Stack Using Separate Entries
- [x] Stack Using Tuple Packing and Unpacking
- [x] Character-Based Stack Parsing
- [x] State Preservation and Restoration
- [x] Nested Bracket Handling
- [x] Consecutive Encoded String Handling
- [x] String Concatenation and Multiplication
- [x] List-Based String Building
- [x] Recursive String Parsing
- [x] Output-Sensitive Complexity Analysis
- [x] Decoded Length Calculation

## Additional Problems for Revision

| Problem | Difficulty | Concept |
|---------|------------|---------|
| [LC 8 — String to Integer (atoi)](https://leetcode.com/problems/string-to-integer-atoi/) | Medium | Number Accumulation + Parsing |
| [LC 151 — Reverse Words in a String](https://leetcode.com/problems/reverse-words-in-a-string/) | Medium | String Manipulation |
| [LC 443 — String Compression](https://leetcode.com/problems/string-compression/) | Medium | Two Pointers + Character Counting |
| [LC 71 — Simplify Path](https://leetcode.com/problems/simplify-path/) | Medium | Stack + String Parsing |
| [LC 150 — Evaluate Reverse Polish Notation](https://leetcode.com/problems/evaluate-reverse-polish-notation/) | Medium | Stack + Expression Evaluation |
| [LC 227 — Basic Calculator II](https://leetcode.com/problems/basic-calculator-ii/) | Medium | Stack + Operator Precedence |
| [LC 856 — Score of Parentheses](https://leetcode.com/problems/score-of-parentheses/) | Medium | Nested Expression Evaluation |
| [LC 921 — Minimum Add to Make Parentheses Valid](https://leetcode.com/problems/minimum-add-to-make-parentheses-valid/) | Medium | Balance Tracking |
| [LC 1249 — Minimum Remove to Make Valid Parentheses](https://leetcode.com/problems/minimum-remove-to-make-valid-parentheses/) | Medium | Stack + Index Tracking |
| [LC 1190 — Reverse Substrings Between Each Pair of Parentheses](https://leetcode.com/problems/reverse-substrings-between-each-pair-of-parentheses/) | Medium | Nested String Processing |
| [LC 1209 — Remove All Adjacent Duplicates in String II](https://leetcode.com/problems/remove-all-adjacent-duplicates-in-string-ii/) | Medium | Stack + Frequency Counting |
| [LC 2390 — Removing Stars From a String](https://leetcode.com/problems/removing-stars-from-a-string/) | Medium | Stack + String Building |
| [LC 678 — Valid Parenthesis String](https://leetcode.com/problems/valid-parenthesis-string/) | Medium | Greedy / Stack |
| [LC 165 — Compare Version Numbers](https://leetcode.com/problems/compare-version-numbers/) | Medium | String Parsing + Two Pointers |
| [LC 43 — Multiply Strings](https://leetcode.com/problems/multiply-strings/) | Medium | Digit Manipulation |
| [LC 93 — Restore IP Addresses](https://leetcode.com/problems/restore-ip-addresses/) | Medium | String Parsing + Backtracking |
| [LC 224 — Basic Calculator](https://leetcode.com/problems/basic-calculator/) | Hard | Nested Arithmetic Expressions |
| [LC 726 — Number of Atoms](https://leetcode.com/problems/number-of-atoms/) | Hard | Stack + Parsing + HashMap |
| [LC 1106 — Parsing A Boolean Expression](https://leetcode.com/problems/parsing-a-boolean-expression/) | Hard | Stack + Expression Parsing |
| [LC 32 — Longest Valid Parentheses](https://leetcode.com/problems/longest-valid-parentheses/) | Hard | Stack + Index Tracking |

---

# 14. Final Revision Before Interview

## Pattern Recognition Checklist

Before writing code, ask yourself:

- [ ] Does the problem involve processing a string character by character?
- [ ] Do different characters represent different operations?
- [ ] Does the input contain alphabet characters?
- [ ] Does the input contain numerical characters?
- [ ] Can a repetition count contain multiple digits?
- [ ] Are there opening and closing brackets?
- [ ] Can expressions be nested?
- [ ] Do I need to solve the innermost expression first?
- [ ] Do I need to preserve previous information?
- [ ] Can I use a stack to restore previous states?
- [ ] What information should each stack entry contain?
- [ ] Should I store related values as a tuple?
- [ ] When should I reset the current string?
- [ ] When should I reset the repetition count?
- [ ] Am I repeating only the current encoded substring?
- [ ] Am I preserving previously decoded characters?
- [ ] Can I use a list to improve string construction?
- [ ] Can recursion simplify the parsing logic?
- [ ] Is the input guaranteed to be valid?
- [ ] Can the output become larger than the input?
- [ ] Have I considered intermediate string copying?
- [ ] Have I accounted for the maximum nesting depth?
- [ ] Will the stack be empty after successful parsing?

---

## Quick Approach Comparison

| Feature | Separate Stack Entries | Tuple-Based Stack | List-Based Stack | Recursion |
|---------|------------------------|-------------------|------------------|-----------|
| Data Structure | List | List of Tuples | List of Tuples | Call Stack |
| Current Result | String | String | List | List |
| Push State | Two operations | One operation | One operation | Function call |
| Restore State | Two pops | Tuple unpacking | Tuple unpacking | Function return |
| Digit Handling | Accumulation | Accumulation | Accumulation | Accumulation |
| Nested Expressions | Supported | Supported | Supported | Supported |
| Explicit Stack | Yes | Yes | Yes | No |
| Recursion Depth Risk | No | No | No | Yes |
| Individual Character Append | String concatenation | String concatenation | List append | List append |
| Readability | Good | Excellent | Good | Good |
| Recommended Use | Understanding LIFO | Interview implementation | String building optimization | Recursive parsing practice |

---

## Connection with Previous Patterns

| Problem | Pattern | Core Information Maintained |
|---------|---------|-----------------------------|
| LC 49 | HashMap | Character grouping keys |
| LC 128 | HashSet | Consecutive sequence starting points |
| LC 238 | Prefix and Suffix | Products before and after each index |
| LC 36 | HashSet | Row, column and box constraints |
| LC 380 | HashMap + Array | Value-to-index mapping |
| LC 560 | Prefix Sum | Frequency of previous sums |
| LC 974 | Prefix Sum + Modulo | Frequency of remainders |
| LC 525 | Prefix Balance | Earliest occurrence of each balance |
| LC 1094 | Difference Array | Changes at interval boundaries |
| LC 53 | Kadane's Algorithm | Maximum ending sum |
| LC 152 | Modified Kadane's | Maximum and minimum ending products |
| LC 54 | Matrix Traversal | Four remaining boundaries |
| LC 48 | Matrix Transformation | Symmetric positions and reversal |
| LC 394 | Stack + String Parsing | Previous string and repetition count |

### Important Observation

Different problems require different methods of preserving
previous information.

In Prefix Sum problems, we preserve previous cumulative
values using a HashMap.

In Kadane's Algorithm, we preserve only the ending states
required for the next calculation.

In Spiral Matrix, we preserve the boundaries of the
remaining unvisited region.

In Decode String, we preserve unfinished outer expressions
using a stack.

The appropriate data structure depends on how previous
information must be retrieved.

| Retrieval Requirement | Data Structure / Technique |
|-----------------------|----------------------------|
| Retrieve information by key | HashMap |
| Check whether something exists | HashSet |
| Retrieve most recent unfinished state | Stack |
| Retrieve oldest pending state | Queue |
| Maintain best previous state | Dynamic Programming |
| Maintain cumulative information | Prefix Sum |
| Maintain remaining matrix region | Four Boundaries |
| Maintain a contiguous valid segment | Sliding Window |

---

## How to Explain the Approach in an Interview

### LC 394 — Brute Force

My initial approach would be to repeatedly find the
innermost encoded substring and replace it with its
decoded result.

I can locate the first closing bracket, find its corresponding
opening bracket and extract the repetition count immediately
before that opening bracket.

Then I repeat the enclosed substring and replace the
encoded portion.

I continue this process until no brackets remain.

This approach works, but it repeatedly scans and reconstructs
the working string, which introduces unnecessary copying.

Since nested expressions must be processed from the inside
out, I can use a stack to manage the previous parsing states.

---

### LC 394 — Stack-Based Approach

The first thing I notice is that the input can contain
nested encoded strings.

Since the innermost expression needs to be decoded first,
a stack is a natural choice because it follows the
Last In First Out principle.

I maintain three variables.

An empty stack to store previous parsing states, an empty
string to construct the current substring and a count
to maintain the repetition number.

I traverse the input string one character at a time.

Whenever I encounter a digit, I multiply the existing
count by ten and add the current digit.

This allows me to handle multi-digit repetition counts.

Whenever I encounter an opening bracket, I store the
current string and repetition count together as a tuple
inside the stack.

I then reset both variables so that I can independently
construct the inner substring.

Whenever I encounter a closing bracket, I pop the most
recently stored state.

I repeat the current substring according to the retrieved
count and append it to the previously stored string.

For regular alphabet characters, I simply append them
to the current string.

Once I finish processing every character, the current
string contains the complete decoded result.

The encoded input is traversed once, and the total runtime
also depends on the number of characters constructed during
string expansion and concatenation.

The stack maintains one state per nesting level, and
additional memory is needed for partially decoded strings.

---

### LC 394 — List-Based Optimization

One potential improvement involves Python's string
immutability.

Repeatedly appending characters to a string may require
creating intermediate strings.

Instead, I can maintain a list of characters and decoded
fragments for each active expression.

When I encounter a closing bracket, I join the current
fragments, repeat the resulting string and append it to
the previous list.

At the end, I join the final list into the decoded output.

This avoids repeated concatenation for individual characters,
although nested expansions can still introduce intermediate
copying.

---

### LC 394 — Recursive Approach

Another way to solve this problem is to recognize that
each encoded substring is a smaller instance of the
same decoding problem.

I maintain a shared index that traverses the input string.

Whenever I encounter an opening bracket, I recursively
decode the enclosed substring.

The recursive function continues until it encounters a
closing bracket.

It then returns the decoded inner string to the previous
function call.

The outer function repeats that returned string according
to its saved count and continues processing the remaining
characters.

This approach uses the recursion call stack to preserve
the previous parsing context.

The main trade-off is that deeply nested expressions can
exceed Python's recursion depth limit.

---

# 15. Final Memory Tricks

## Trick 1 — Identify the Character Type

```python
if ch.isdigit():
    pass

elif ch == "[":
    pass

elif ch == "]":
    pass

else:
    pass
```

Remember:

```text
Every character has a responsibility.

Identify the character before deciding the operation.
```

---

## Trick 2 — Multi-Digit Number Accumulation

```python
count = count * 10 + int(ch)
```

Remember:

```text
Multiply by 10 → Shift previous digits.

Add current digit → Build the complete number.
```

Example:

```text
"123"

0 → 1 → 12 → 123
```

Never confuse:

```python
count *= 10 + int(ch)
```

with:

```python
count = count * 10 + int(ch)
```

---

## Trick 3 — Opening Bracket

```python
stack.append((curr, count))

curr = ""

count = 0
```

Remember:

```text
OPENING BRACKET

SAVE → RESET → ENTER
```

Save everything needed to continue the outer expression.

---

## Trick 4 — Closing Bracket

```python
prev_string, repeat_count = stack.pop()

curr = prev_string + curr * repeat_count
```

Remember:

```text
CLOSING BRACKET

POP → REPEAT → COMBINE
```

---

## Trick 5 — Alphabet Characters

```python
curr += ch
```

Remember:

```text
Regular Character → Append to Current String
```

---

## Trick 6 — Push and Pop Order

### Separate Stack Entries

```python
stack.append(curr)

stack.append(count)
```

Retrieve in reverse order:

```python
repeat_count = stack.pop()

prev_string = stack.pop()
```

### Tuple-Based Stack

```python
stack.append((curr, count))
```

Retrieve together:

```python
prev_string, repeat_count = stack.pop()
```

Remember:

```text
Related Information → Store Together
```

---

## Trick 7 — Repeat Only the Current Substring

Correct:

```python
curr = prev + curr * count
```

Incorrect:

```python
curr = (prev + curr) * count
```

Example:

```python
prev = "a"

curr = "b"

count = 3
```

Correct:

```python
"a" + "b" * 3

# "abbb"
```

Incorrect:

```python
("a" + "b") * 3

# "ababab"
```

---

## Trick 8 — Nested Expressions

```python
s = "3[a2[c]]"
```

Always decode from the inside out.

```text
2[c] → cc

a2[c] → acc

3[acc] → accaccacc
```

Remember:

```text
Last Opened → First Closed

Last Pushed → First Popped

Innermost Expression → First Decoded
```

---

## Trick 9 — Efficient String Construction

```python
chars = []

for ch in s:
    chars.append(ch)

result = "".join(chars)
```

Remember:

```text
Small Direct Construction → String Concatenation

Large Incremental Construction → List + Join
```

---

## Trick 10 — Analyze Output Size

```python
decoded_length = len(prev) + len(curr) * count
```

Remember:

```text
Encoded Input Length → Parsing Work

Decoded Output Length → Minimum Construction Work

Intermediate Strings → Additional Copying Work

Nesting Depth → Structural Stack Space
```

A single pass over the input does not automatically
guarantee O(n) total runtime.

---

## Trick 11 — Recognize the Pattern Immediately

| Problem Clue | Think About |
|--------------|-------------|
| Nested brackets | Stack or Recursion |
| Matching parentheses | Stack |
| Innermost expression first | LIFO |
| Save previous context | Stack |
| Multiple related variables | Tuple |
| Consecutive digits | Number Accumulation |
| Repeat a substring | String Multiplication |
| Combine decoded expressions | String Concatenation |
| Large incremental output | List + Join |
| Remove adjacent characters | Stack |
| Reverse words | Split + Reverse + Join |
| Simplify file paths | Stack |
| Evaluate expressions | Stack + Parsing |
| Character frequency | HashMap |
| Opposite-end comparison | Two Pointers |
| Longest valid substring | Sliding Window or problem-specific Stack |
| Generate nested expressions | Backtracking |
| Recursive grammar | Recursive Parsing |

---

## Final Pattern Summary

| Problem | Core Learning |
|---------|---------------|
| LC 394 — Decode String | Preserve previous parsing states and decode nested expressions using a stack |

### Five Essential Formulas to Remember

```python
# 1. Build Multi-Digit Number
count = count * 10 + int(ch)

# 2. Save Previous Parsing State
stack.append((curr, count))

# 3. Reset Current Parsing State
curr = ""
count = 0

# 4. Restore Previous Parsing State
prev_string, repeat_count = stack.pop()

# 5. Decode and Combine Strings
curr = prev_string + curr * repeat_count
```

### Complete Pattern in Four Actions

| Character | Action | Implementation |
|-----------|--------|----------------|
| Digit | Build | `count = count * 10 + int(ch)` |
| `[` | Save and Reset | `stack.append((curr, count))` |
| `]` | Restore and Expand | `curr = prev + curr * repeat` |
| Alphabet | Append | `curr += ch` |

### One-Line Revision

> String parsing involves interpreting characters according to their responsibilities.
>
> Nested expressions follow the Last In First Out property.
>
> A stack preserves previous processing states while solving inner expressions.
>
> Multi-digit numbers are constructed by multiplying the previous value by ten and adding the current digit.
>
> An opening bracket saves the previous state and starts a new expression.
>
> A closing bracket restores the previous state and expands the current substring.
>
> Tuple packing keeps related parsing information together.
>
> List-based string construction avoids repeated concatenation of individual characters.
>
> Always account for decoded output size and intermediate string construction when analyzing complexity.

---

# 🏆 Pattern 05 — Arrays and Strings Completion Summary

## Completed Sections

| Part | Topic | Problems Practiced | Status |
|------|-------|--------------------|--------|
| Part 1 | Arrays and Hashing | 5 | ✅ Completed |
| Part 2 | Prefix Sum and Difference Array | 4 | ✅ Completed |
| Part 3 | Kadane's Algorithm | 2 | ✅ Completed |
| Part 4 | Matrix Manipulation | 2 | ✅ Completed |
| Part 5 | String Manipulation and Parsing | 1 | ✅ Completed |
| **Total** | **Arrays and Strings** | **14** | **✅ Completed** |

## Complete Problem Revision Tracker

| # | Problem | Difficulty | Primary Pattern | Status |
|---|---------|------------|-----------------|--------|
| 1 | [LC 49 — Group Anagrams](https://leetcode.com/problems/group-anagrams/) | Medium | HashMap + Custom Keys | ✅ |
| 2 | [LC 128 — Longest Consecutive Sequence](https://leetcode.com/problems/longest-consecutive-sequence/) | Medium | HashSet | ✅ |
| 3 | [LC 238 — Product of Array Except Self](https://leetcode.com/problems/product-of-array-except-self/) | Medium | Prefix and Suffix Products | ✅ |
| 4 | [LC 36 — Valid Sudoku](https://leetcode.com/problems/valid-sudoku/) | Medium | HashSet + Constraint Tracking | ✅ |
| 5 | [LC 380 — Insert Delete GetRandom O(1)](https://leetcode.com/problems/insert-delete-getrandom-o1/) | Medium | HashMap + Array | ✅ |
| 6 | [LC 560 — Subarray Sum Equals K](https://leetcode.com/problems/subarray-sum-equals-k/) | Medium | Prefix Sum + Frequency | ✅ |
| 7 | [LC 974 — Subarray Sums Divisible by K](https://leetcode.com/problems/subarray-sums-divisible-by-k/) | Medium | Prefix Sum + Modulo | ✅ |
| 8 | [LC 525 — Contiguous Array](https://leetcode.com/problems/contiguous-array/) | Medium | Prefix Balance + Earliest Index | ✅ |
| 9 | [LC 1094 — Car Pooling](https://leetcode.com/problems/car-pooling/) | Medium | Difference Array | ✅ |
| 10 | [LC 53 — Maximum Subarray](https://leetcode.com/problems/maximum-subarray/) | Medium | Kadane's Algorithm | ✅ |
| 11 | [LC 152 — Maximum Product Subarray](https://leetcode.com/problems/maximum-product-subarray/) | Medium | Modified Kadane's | ✅ |
| 12 | [LC 54 — Spiral Matrix](https://leetcode.com/problems/spiral-matrix/) | Medium | Boundary Shrinking | ✅ |
| 13 | [LC 48 — Rotate Image](https://leetcode.com/problems/rotate-image/) | Medium | Transpose + Reverse | ✅ |
| 14 | [LC 394 — Decode String](https://leetcode.com/problems/decode-string/) | Medium | Stack + String Parsing | ✅ |

---

## Master Pattern Recognition Cheat Sheet

| Problem Requirement | Technique |
|---------------------|-----------|
| Check existence | HashSet |
| Count occurrences | HashMap / Counter |
| Group similar elements | HashMap + Custom Key |
| Find a required complement | HashMap |
| Detect consecutive sequences | HashSet + Sequence Start |
| Calculate product excluding current element | Prefix and Suffix Products |
| Track multiple uniqueness constraints | HashSet + Composite Keys |
| Constant-time removal from unordered collection | Swap and Pop |
| Multiple range sum queries | Prefix Sum |
| Count subarrays with sum K | Prefix Sum + Frequency |
| Count divisible subarrays | Prefix Sum + Modulo |
| Longest balanced subarray | Prefix Balance + Earliest Index |
| Multiple interval updates | Difference Array |
| Maximum contiguous sum | Kadane's Algorithm |
| Minimum contiguous sum | Minimum Kadane's |
| Maximum contiguous product | Modified Kadane's |
| Maximum circular sum | Maximum + Minimum Kadane's |
| Spiral traversal | Four Boundaries |
| Rotate matrix clockwise | Transpose + Reverse Each Row |
| Rotate matrix anticlockwise | Transpose + Reverse Row Order |
| Traverse diagonals | Row and Column Relationships |
| Nested encoded expressions | Stack + String Parsing |
| Extract multi-digit numbers | Number Accumulation |
| Restore previous processing states | Stack |
| Build large strings incrementally | List + Join |

---

## Final Interview Revision Strategy

Before attempting any new array or string problem:

1. Identify whether the problem requires a contiguous segment.
2. Determine whether the objective is counting, maximizing,
   minimizing, searching or transforming.
3. Identify what previously processed information must be preserved.
4. Determine how that information needs to be retrieved.
5. Choose an appropriate data structure or algorithmic pattern.
6. Explain the brute-force approach and its bottleneck.
7. Derive the optimized approach using reusable observations.
8. Dry-run the approach using a representative example.
9. Identify edge cases before implementing.
10. Analyze time complexity, auxiliary space and output space.

### Final Memory Map

```text
HashMap          → Remember Information by Key

HashSet          → Remember Existence

Prefix Sum       → Remember Cumulative Values

Difference Array → Remember Boundary Changes

Kadane's         → Remember Best Ending State

Matrix Traversal → Remember Remaining Boundaries

Matrix Rotation  → Transform Coordinates

Stack            → Remember Unfinished Expressions

String Parsing   → Identify, Save, Process and Restore
```

---

**Pattern 05 — Arrays and Strings: All Five Parts Completed ✅**

---
