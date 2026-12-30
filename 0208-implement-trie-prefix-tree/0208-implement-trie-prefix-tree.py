# ============================================================
# 208. Implement Trie (Prefix Tree)
# Difficulty: Medium
# Pattern: Trie + HashMap + Design
# ============================================================

# 1. BRUTE FORCE APPROACH - HASHSET
# ------------------------------------------------------------
# 1. Initialize an empty HashSet to store complete words.
# 2. Insert words directly into the HashSet.
# 3. For search, check whether the word exists in the set.
# 4. For startsWith, iterate through every stored word and
#    check whether it starts with the given prefix.
# 5. Return False if no matching prefix is found.
#
# Time Complexity:
# Insert     -> O(L) expected, including hashing
# Search     -> O(L) expected, including hashing
# StartsWith -> O(N * P) worst case
#
# Space Complexity: O(N * M) worst case for stored strings
#
# N = Number of stored words
# L = Length of the current word
# P = Length of the prefix
# M = Maximum word length
#
# Bottleneck:
# Prefix searching may require traversing every stored word.


# 2. OPTIMAL APPROACH - TRIE
# ------------------------------------------------------------
# Every TrieNode contains:
# children -> Dictionary mapping characters to child nodes.
# isEnd    -> Indicates whether a complete word ends here.
#
# INSERT:
# 1. Initialize curr to the root.
# 2. Traverse every character of the word.
# 3. Create a new node if the character is missing.
# 4. Move to the corresponding child node.
# 5. Mark the final node's isEnd as True.
#
# SEARCH:
# 1. Initialize curr to the root.
# 2. Traverse every character of the word.
# 3. Return False if any character is missing.
# 4. Move to the corresponding child node.
# 5. Return curr.isEnd after processing all characters.
#
# STARTSWITH:
# 1. Initialize curr to the root.
# 2. Traverse every character of the prefix.
# 3. Return False if any character is missing.
# 4. Move to the corresponding child node.
# 5. Return True after processing all characters.
#
# Time Complexity:
# Insert     -> O(L)
# Search     -> O(L)
# StartsWith -> O(P)
#
# Additional Space Complexity:
# Insert     -> O(L) worst case
# Search     -> O(1)
# StartsWith -> O(1)
#
# Total Trie Space: O(N * M) worst case
# Shared prefixes reuse existing nodes.


# 3. DRY RUN
# ------------------------------------------------------------
# Input:
# ["Trie", "insert", "search", "search",
#  "startsWith", "insert", "search"]
#
# [[], ["apple"], ["apple"], ["app"],
#  ["app"], ["app"], ["app"]]
#
# Step 1: Trie()
#
# root.children = {}
# root.isEnd = False
#
# ------------------------------------------------------------
# Step 2: insert("apple")
#
# Char | Current Node | Exists | Action       | Path
# -----|--------------|--------|--------------|--------
#  a   | Root         | No     | Create node  | a
#  p   | a            | No     | Create node  | ap
#  p   | First p      | No     | Create node  | app
#  l   | Second p     | No     | Create node  | appl
#  e   | l            | No     | Create node  | apple
#
# Mark the final node 'e' as isEnd = True.
#
# Root
#   |
#   a  (False)
#   |
#   p  (False)
#   |
#   p  (False)
#   |
#   l  (False)
#   |
#   e  (True)
#
# Both occurrences of 'p' require separate nodes because
# every TrieNode maintains its own children dictionary.
#
# ------------------------------------------------------------
# Step 3: search("apple")
#
# Character | Exists | isEnd
# ----------|--------|-------
#     a     | Yes    | False
#     p     | Yes    | False
#     p     | Yes    | False
#     l     | Yes    | False
#     e     | Yes    | True
#
# return curr.isEnd -> True
#
# ------------------------------------------------------------
# Step 4: search("app")
#
# All characters exist.
# Final node 'p' has isEnd = False.
#
# Output: False
#
# ------------------------------------------------------------
# Step 5: startsWith("app")
#
# All characters exist.
# No need to check isEnd for prefix searching.
#
# Output: True
#
# ------------------------------------------------------------
# Step 6: insert("app")
#
# Char | Current Node | Exists | Action
# -----|--------------|--------|----------------
#  a   | Root         | Yes    | Reuse node
#  p   | a            | Yes    | Reuse node
#  p   | First p      | Yes    | Reuse node
#
# Mark the second 'p' as isEnd = True.
# No additional nodes are created.
#
# Root
#   |
#   a  (False)
#   |
#   p  (False)
#   |
#   p  (True)
#   |
#   l  (False)
#   |
#   e  (True)
#
# Both "app" and "apple" are now complete words.
#
# ------------------------------------------------------------
# Step 7: search("app")
#
# All characters exist.
# Final node 'p' has isEnd = True.
#
# Output: True
#
# Final Output:
# [null, null, true, false, true, null, true]


# 4. EDGE CASES
# ------------------------------------------------------------
# Search before inserting any word:
# search("apple") -> False
#
# Prefix exists but complete word does not:
# insert("apple")
# search("app") -> False
# startsWith("app") -> True
#
# Insert a prefix as a complete word:
# insert("app")
# search("app") -> True
#
# Duplicate insertion:
# insert("apple")
# insert("apple")
# search("apple") -> True
#
# Repeated characters:
# insert("aaa")
# search("aaa") -> True
# search("aa") -> False
#
# Multiple words sharing prefixes:
# insert("car")
# insert("card")
# insert("care")
# startsWith("ca") -> True
# search("cars") -> False
#
# Prefix longer than stored word:
# insert("cat")
# startsWith("cats") -> False


# 5. KEY TAKEAWAYS
# ------------------------------------------------------------
# - Prefix-based searching -> Consider Trie.
# - Every node maintains its own children dictionary.
# - Shared prefixes reuse existing nodes.
# - Repeated characters can occupy different nodes.
# - Always start traversal from self.root.
# - Use curr to preserve the original root reference.
# - A complete word can also be a prefix of another word.
# - Search and startsWith differ only in their final return.
#
# Important Operations:
#
# curr.children[ch] = TrieNode() -> Create a child node.
# curr = curr.children[ch]       -> Move to the child node.
# curr.isEnd = True              -> Mark a complete word.
#
# Memory Trick:
#
# INSERT:
# Missing -> Create.
# Existing -> Reuse.
# End -> Mark True.
#
# SEARCH:
# Missing -> False.
# End -> Return isEnd.
#
# STARTSWITH:
# Missing -> False.
# End -> Return True.


# 6. OPTIMAL IMPLEMENTATION
# ------------------------------------------------------------

class TrieNode:
    def __init__(self):
        self.children = {}
        self.isEnd = False


class Trie:

    def __init__(self):
        self.root = TrieNode()

    def insert(self, word: str) -> None:
        curr = self.root

        for ch in word:
            # Create a node only when the character is missing
            if ch not in curr.children:
                curr.children[ch] = TrieNode()

            curr = curr.children[ch]

        curr.isEnd = True

    def search(self, word: str) -> bool:
        curr = self.root

        for ch in word:
            if ch not in curr.children:
                return False

            curr = curr.children[ch]

        # Verify that a complete word ends here
        return curr.isEnd

    def startsWith(self, prefix: str) -> bool:
        curr = self.root

        for ch in prefix:
            if ch not in curr.children:
                return False

            curr = curr.children[ch]

        return True