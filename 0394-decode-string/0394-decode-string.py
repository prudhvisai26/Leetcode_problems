# 394. Decode String
# Difficulty: Medium
# Pattern: Stack + String Parsing

# ---------------------------------------------------------
# 1. BRUTE FORCE APPROACH - REPEATED STRING EXPANSION
# ---------------------------------------------------------
# 1. Find the first closing bracket in the string.
# 2. Find its corresponding nearest opening bracket.
# 3. Extract the substring and repetition count.
# 4. Replace the encoded portion with the decoded substring.
# 5. Repeat until no brackets remain.
#
# Example:
#
# "3[a2[c]]"
# "3[acc]"
# "accaccacc"
#
# Time Complexity: O(n * (n + L)) worst-case upper bound.
# Space Complexity: O(n + L)
#
# n = Length of encoded string.
# L = Length of decoded string.
#
# Bottleneck:
# Repeatedly searching for brackets and rebuilding the
# entire string creates unnecessary intermediate strings.

# ---------------------------------------------------------
# 2. OPTIMAL PARSING APPROACH - STACK
# ---------------------------------------------------------
# 1. Initialize an empty stack, current string and count.
# 2. If the character is a digit, build the repetition count.
# 3. If the character is '[', push the current string and
#    count onto the stack and reset both variables.
# 4. If the character is ']', pop the previous string and
#    count, repeat the current string and combine them.
# 5. Otherwise, append the character to the current string.
#
# Core Intuition:
#
# Nested brackets follow the Last In First Out (LIFO)
# property, making a stack suitable for this problem.
#
# The innermost encoded string must be decoded before
# processing its surrounding encoded string.
#
# Important Formula - Multi-Digit Number:
#
# count = count * 10 + int(ch)
#
# Example: "123"
#
# count = 0 * 10 + 1 = 1
# count = 1 * 10 + 2 = 12
# count = 12 * 10 + 3 = 123
#
# Important Formula - String Decoding:
#
# curr = prev_string + curr * repeat_count
#
# Example:
#
# prev_string = "a"
# curr = "c"
# repeat_count = 2
#
# curr = "a" + "c" * 2
# curr = "acc"
#
# Time Complexity: O(n + W)
# W = Total characters copied during string construction.
# Repeated Python string concatenations and nested expansions
# can make W larger than the final decoded length.
#
# Space Complexity: O(n + L)
# Includes stack entries and intermediate decoded strings.

# ---------------------------------------------------------
# 3. DRY RUN
# ---------------------------------------------------------
# s = "3[a2[c]]"
#
# Initially:
# stack = []
# curr = ""
# count = 0
#
# i   ch   count   curr          stack
# ---------------------------------------------------------
# 0   '3'    3     ""            []
# 1   '['    0     ""            [("", 3)]
# 2   'a'    0     "a"           [("", 3)]
# 3   '2'    2     "a"           [("", 3)]
# 4   '['    0     ""            [("", 3), ("a", 2)]
# 5   'c'    0     "c"           [("", 3), ("a", 2)]
# 6   ']'    0     "acc"         [("", 3)]
# 7   ']'    0     "accaccacc"   []
#
# At Index 6: First Closing Bracket
#
# prev_string = "a"
# repeat_count = 2
# curr = "c"
#
# curr = "a" + "c" * 2
# curr = "acc"
#
# At Index 7: Second Closing Bracket
#
# prev_string = ""
# repeat_count = 3
# curr = "acc"
#
# curr = "" + "acc" * 3
# curr = "accaccacc"
#
# Output: "accaccacc"
#
# ---------------- EDGE CASE 1 ----------------
#
# Consecutive Encoded Strings:
#
# s = "3[a]2[bc]"
#
# ch    count    curr        stack
# ------------------------------------------
# '3'     3      ""          []
# '['     0      ""          [("", 3)]
# 'a'     0      "a"         [("", 3)]
# ']'     0      "aaa"       []
# '2'     2      "aaa"       []
# '['     0      ""          [("aaa", 2)]
# 'b'     0      "b"         [("aaa", 2)]
# 'c'     0      "bc"        [("aaa", 2)]
# ']'     0      "aaabcbc"   []
#
# Output: "aaabcbc"
#
# ---------------- EDGE CASE 2 ----------------
#
# Multi-Digit Repetition Count:
#
# s = "12[a]"
#
# '1' -> count = 0 * 10 + 1 = 1
# '2' -> count = 1 * 10 + 2 = 12
# '[' -> Push ("", 12) and reset
# 'a' -> curr = "a"
# ']' -> curr = "" + "a" * 12
#
# Output: "aaaaaaaaaaaa"
#
# ---------------- EDGE CASE 3 ----------------
#
# Plain Characters Before and After Encoding:
#
# s = "abc2[de]fg"
#
# "abc" -> Store previous string
# "2[de]" -> "dede"
# "fg" -> Append remaining characters
#
# Output: "abcdedefg"

# ---------------------------------------------------------
# 4. KEY TAKEAWAYS
# ---------------------------------------------------------
# - Use a stack when processing nested expressions.
# - Decode the innermost bracket first.
# - Store both the previous string and repetition count.
# - Reset current string and count after an opening bracket.
# - Restore previous information after a closing bracket.
# - Handle multi-digit numbers using number accumulation.
# - Use tuple unpacking to retrieve related values together.
# - String multiplication repeats a substring.
# - String concatenation combines decoded portions.
#
# Common Mistake - Number Accumulation:
#
# Incorrect:
# count *= 10 + int(ch)
#
# Equivalent to:
# count = count * (10 + int(ch))
#
# Correct:
# count = count * 10 + int(ch)
#
# Character Recognition:
#
# Digit            -> Build repetition count.
# Opening Bracket  -> Push and reset.
# Closing Bracket  -> Pop, repeat and combine.
# Alphabet         -> Append to current string.
#
# Important Python Operations:
#
# ch.isdigit()             -> Check digit
# int(ch)                  -> Convert character to integer
# stack.append((curr, k))  -> Push tuple
# prev, k = stack.pop()    -> Pop and unpack tuple
# curr * k                 -> Repeat string
# prev + curr              -> Concatenate strings
#
# Pattern Recognition:
#
# Nested Brackets       -> Stack
# Matching Parentheses  -> Stack
# Expression Evaluation -> Stack
# Multi-Digit Numbers   -> Number Accumulation
# Nested String Parsing -> Stack + String Building
#
# Memory Trick:
#
# DIGIT   -> BUILD
# '['     -> SAVE AND RESET
# ']'     -> RESTORE AND EXPAND
# LETTER  -> APPEND

# ---------------------------------------------------------
# 5. IMPLEMENTATION
# ---------------------------------------------------------

class Solution:
    def decodeString(self, s: str) -> str:
        stack = []
        curr = ""
        count = 0

        for ch in s:
            if ch.isdigit():
                # Build multi-digit repetition count
                count = count * 10 + int(ch)

            elif ch == '[':
                # Save previous state
                stack.append((curr, count))
                curr = ""
                count = 0

            elif ch == ']':
                # Restore and decode previous state
                prev_string, repeat_count = stack.pop()
                curr = prev_string + curr * repeat_count

            else:
                curr += ch

        return curr