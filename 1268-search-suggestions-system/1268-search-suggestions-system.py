# ============================================================
# 1268. Search Suggestions System
# Difficulty: Medium
# Pattern: Trie + Sorting + Prefix Matching
# ============================================================

# 1. BRUTE FORCE APPROACH - SORTING + LINEAR SEARCH
# ------------------------------------------------------------
# 1. Sort all products in lexicographical order.
# 2. Build the search prefix character by character.
# 3. Iterate through all products for each prefix.
# 4. Collect products that start with the current prefix.
# 5. Stop after collecting three matching products and
#    append them to the final answer.
#
# Time Complexity: O(N * L * log N + N * M²) worst case
# Space Complexity: O(N + M) including sorting and output
#
# N = Number of products
# L = Maximum product length
# M = Length of searchWord
# S = Total characters across all products
#
# Bottleneck:
# Repeatedly scanning products for every search prefix.


# 2. OPTIMAL APPROACH - SORTING + TRIE
# ------------------------------------------------------------
# 1. Sort products lexicographically before insertion.
# 2. Create a TrieNode containing children and suggestions.
# 3. Insert every product character by character.
# 4. At each prefix node, store the complete product if
#    fewer than three suggestions are already present.
# 5. Traverse searchWord and collect stored suggestions
#    directly from each corresponding TrieNode.
#
# Important Conditions:
#
# len(curr.suggestions) < 3
#     -> Store at most three matching products.
#
# curr and ch in curr.children
#     -> Validate current pointer and character existence.
#
# curr = None
#     -> All remaining prefixes receive empty lists.
#
# Time Complexity:
# Sorting Products -> O(N * L * log N) worst case
# Building Trie    -> O(S)
# Searching        -> O(M)
#
# Total Time: O(N * L * log N + S + M)
#
# Space Complexity:
# Trie Storage       -> O(S)
# Search Auxiliary   -> O(1)
# Output Space       -> O(M)
#
# Each suggestion list stores at most three string references.


# 3. DRY RUN
# ------------------------------------------------------------
# Input:
# products = ["mobile","mouse","moneypot","monitor","mousepad"]
# searchWord = "mouse"
#
# Step 1: Sort products
#
# ["mobile","moneypot","monitor","mouse","mousepad"]
#
# ------------------------------------------------------------
# Step 2: Insert products into the Trie
#
# Insert "mobile":
#
# Prefix | Suggestions
# -------|--------------------------------
# m      | ["mobile"]
# mo     | ["mobile"]
# mob    | ["mobile"]
# mobi   | ["mobile"]
# mobil  | ["mobile"]
# mobile | ["mobile"]
#
# Insert "moneypot":
#
# m  -> ["mobile","moneypot"]
# mo -> ["mobile","moneypot"]
#
# Insert "monitor":
#
# m  -> ["mobile","moneypot","monitor"]
# mo -> ["mobile","moneypot","monitor"]
#
# Insert "mouse":
#
# m     -> Already contains 3 suggestions
# mo    -> Already contains 3 suggestions
# mou   -> ["mouse"]
# mous  -> ["mouse"]
# mouse -> ["mouse"]
#
# Insert "mousepad":
#
# m     -> Already contains 3 suggestions
# mo    -> Already contains 3 suggestions
# mou   -> ["mouse","mousepad"]
# mous  -> ["mouse","mousepad"]
# mouse -> ["mouse","mousepad"]
#
# ------------------------------------------------------------
# Step 3: Search character by character
#
# Char | Prefix | Stored Suggestions
# -----|--------|--------------------------------
#  m   | m      | ["mobile","moneypot","monitor"]
#  o   | mo     | ["mobile","moneypot","monitor"]
#  u   | mou    | ["mouse","mousepad"]
#  s   | mous   | ["mouse","mousepad"]
#  e   | mouse  | ["mouse","mousepad"]
#
# Output:
# [
#     ["mobile","moneypot","monitor"],
#     ["mobile","moneypot","monitor"],
#     ["mouse","mousepad"],
#     ["mouse","mousepad"],
#     ["mouse","mousepad"]
# ]
#
# ------------------------------------------------------------
# Example 2: Missing Prefix
#
# products = ["apple","app","apply","banana"]
# searchWord = "apxyz"
#
# Char | Prefix | Exists | Suggestions
# -----|--------|--------|-------------------------
#  a   | a      | Yes    | ["app","apple","apply"]
#  p   | ap     | Yes    | ["app","apple","apply"]
#  x   | apx    | No     | []
#  y   | apxy   | No     | []
#  z   | apxyz  | No     | []
#
# Once 'x' is missing, curr becomes None.
# All remaining characters receive empty lists.
#
# Output:
# [
#     ["app","apple","apply"],
#     ["app","apple","apply"],
#     [],
#     [],
#     []
# ]


# 4. EDGE CASES
# ------------------------------------------------------------
# Single Product:
# products = ["apple"], searchWord = "app"
# Output: [["apple"],["apple"],["apple"]]
#
# No Matching Products:
# products = ["apple","banana"], searchWord = "xyz"
# Output: [[],[],[]]
#
# More Than Three Matching Products:
# products = ["a","ab","abc","abcd"], searchWord = "a"
# Output: [["a","ab","abc"]]
#
# Search Word Longer Than Product:
# products = ["cat"], searchWord = "cats"
# Output: [["cat"],["cat"],["cat"],[]]
#
# Product Is Also a Prefix:
# products = ["app","apple"], searchWord = "app"
# Output: [["app","apple"],["app","apple"],["app","apple"]]


# 5. KEY TAKEAWAYS
# ------------------------------------------------------------
# - Autocomplete and prefix suggestions -> Consider Trie.
# - Sort products before inserting them into the Trie.
# - Store complete products at every prefix node.
# - Maintain at most three suggestions per node.
# - Continue insertion even when a suggestion list is full.
# - Move to the child before collecting its suggestions.
# - No isEnd flag is required because only prefixes matter.
# - No DFS is required because suggestions are precomputed.
# - Once a prefix fails, all longer prefixes also fail.
# - Answer length must always equal searchWord length.
#
# Important Python Trick:
#
# if curr and ch in curr.children:
#
# Short-circuit evaluation prevents accessing children
# when curr is None.
#
# Pattern Connection:
# LC 208  -> children + isEnd
# LC 211  -> children + isEnd + DFS
# LC 1268 -> children + suggestions + Sorting
#
# Memory Trick:
# Sort First -> Build Trie -> Cache Top 3 -> Search Prefixes.
#
# Perform the expensive work during insertion to make
# every subsequent prefix lookup efficient.


# 6. OPTIMAL IMPLEMENTATION
# ------------------------------------------------------------

class TrieNode:
    def __init__(self):
        self.children = {}
        self.suggestions = []


class Solution:
    def suggestedProducts(self, products: list[str],
                          searchWord: str) -> list[list[str]]:
        root = TrieNode()

        def insert(word):
            curr = root

            for ch in word:
                if ch not in curr.children:
                    curr.children[ch] = TrieNode()

                curr = curr.children[ch]

                # Cache the first three lexicographical matches
                if len(curr.suggestions) < 3:
                    curr.suggestions.append(word)

        products.sort()

        for product in products:
            insert(product)

        curr = root
        ans = []

        for ch in searchWord:
            if curr and ch in curr.children:
                curr = curr.children[ch]
                ans.append(curr.suggestions)
            else:
                # All remaining prefixes will also fail
                curr = None
                ans.append([])

        return ans