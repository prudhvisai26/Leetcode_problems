"""
LC 49 - Group Anagrams
Pattern: Arrays and Hashing
Difficulty: Medium

BRUTE FORCE:
- Compare every ungrouped string with the remaining strings.
- Check whether their character frequencies are identical.
- Group matching strings together.

TC: O(N² * (K + 26))
SC: O(N) including visited tracking

SORTING APPROACH:
- Sort each string and use it as a dictionary key.
- Append the original string to its corresponding group.
- Return all dictionary values.

Example:
"eat" → "aet"
"tea" → "aet"
"ate" → "aet"

Key = "".join(sorted(word))

TC: O(N * K log K)
SC: O(N * K) worst case

OPTIMAL APPROACH:
- Initialize a defaultdict(list) for grouping.
- Create a frequency array of size 26 for each string.
- Calculate the frequency of every character.
- Convert the frequency array into a tuple.
- Use the tuple as a dictionary key.
- Append the original string to its corresponding group.
- Return all grouped values.

DRY RUN:
Input = ["eat", "tea", "tan", "ate", "nat", "bat"]

Showing only non-zero character frequencies:

"eat" → {a:1, e:1, t:1} → ["eat"]
"tea" → {a:1, e:1, t:1} → ["eat", "tea"]
"tan" → {a:1, n:1, t:1} → ["tan"]
"ate" → {a:1, e:1, t:1} → ["eat", "tea", "ate"]
"nat" → {a:1, n:1, t:1} → ["tan", "nat"]
"bat" → {a:1, b:1, t:1} → ["bat"]

Output = [["eat","tea","ate"], ["tan","nat"], ["bat"]]

KEY TAKEAWAYS:
- Anagrams have identical character frequencies.
- Initialize freq inside the outer loop.
- ord(c) - ord('a') maps lowercase letters to indices 0-25.
- Lists are unhashable, so convert frequency arrays to tuples.
- defaultdict(list) automatically initializes missing groups.
- frozenset(word) loses duplicate character frequencies.
- list(res.values()) returns all grouped strings.
- Empty strings produce a frequency tuple containing all zeroes.

N = Number of strings
K = Maximum length of a string

TC: O(N * (K + 26)) average
SC: O(N * 26) worst case, including grouped references.
"""

class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        res = defaultdict(list)

        for s in strs:
            # Create a separate frequency array for each word
            freq = [0] * 26

            for c in s:
                freq[ord(c) - ord('a')] += 1

            # Use an immutable frequency tuple as the grouping key
            res[tuple(freq)].append(s)

        return list(res.values())