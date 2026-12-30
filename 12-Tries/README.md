# Pattern 12 – Trie (Prefix Tree)

## 1. Introduction

A Trie, also known as a Prefix Tree, is a hierarchical data structure used to efficiently store and retrieve strings, particularly when multiple strings share common prefixes.

Each node represents a prefix formed by the characters along the path from the root to that node.

A Trie is particularly useful for problems involving:

- Prefix searching.
- Dictionary word storage.
- Autocomplete systems.
- Search suggestions.
- Wildcard matching.
- Spell checking.
- Multiple word searching.
- Longest common prefix.
- Bitwise XOR operations.

### Problems Covered

| LC | Problem | Difficulty | Pattern |
|---|---|---|---|
| 208 | [Implement Trie (Prefix Tree)](https://leetcode.com/problems/implement-trie-prefix-tree/) | Medium | Trie Fundamentals + Design |
| 211 | [Design Add and Search Words Data Structure](https://leetcode.com/problems/design-add-and-search-words-data-structure/) | Medium | Trie + Recursive DFS |
| 1268 | [Search Suggestions System](https://leetcode.com/problems/search-suggestions-system/) | Medium | Trie + Sorting + Cached Suggestions |

### Pattern Connection

| Previous Pattern | Application in Trie |
|---|---|
| Pattern 01 – Arrays and Hashing | Dictionary-based child storage |
| Pattern 05 – String Manipulation | Character-by-character processing |
| Pattern 08 – Binary Search | Alternative approach for prefix searching |
| Pattern 10 – Binary Trees | Tree traversal and recursive DFS |
| Pattern 11 – Binary Search Trees | Ordered searching and traversal |

---

## 2. Trie Fundamentals

Consider the following words.

```python
words = ["apple", "app", "ape", "bat", "ball"]
```

Observe that:

- `apple`, `app` and `ape` share the prefix `ap`.
- `bat` and `ball` share the prefix `ba`.

A Trie allows these words to share their common prefix nodes.

### Trie Representation

```text
                    Root
                  /      \
                 a        b
                 |        |
                 p        a
                / \      / \
               p*  e*   t*  l
               |             |
               l             l*
               |
               e*
```

```text
* indicates the end of a complete word.
```

### Stored Words

```text
Root → a → p → p             = app
Root → a → p → p → l → e     = apple
Root → a → p → e             = ape
Root → b → a → t             = bat
Root → b → a → l → l         = ball
```

### Important Properties

- The root represents an empty prefix.
- Every edge represents a character.
- Every node represents a prefix.
- Each node maintains its own children dictionary.
- Words sharing common prefixes reuse existing nodes.
- A complete word can also be a prefix of another word.
- A node can represent the end of a word even when it has children.
- Trie height depends on the length of the longest inserted word.

### Binary Tree vs Trie

| Property | Binary Tree | Trie |
|---|---|---|
| Maximum children | 2 | Alphabet size |
| Child references | Left and right | Character-based |
| Data storage | General values | Character paths |
| Root | Usually stores a value | Represents empty prefix |
| Traversal | Left and right children | Character-based movement |
| Word completion | Not applicable | End-of-word flag |
| Main application | Hierarchical data | String and prefix searching |

### Why Do We Need a Trie?

Suppose we store one million words and need to determine whether any word starts with `"app"`.

#### Approach 1 – List

```python
for word in words:
    if word.startswith("app"):
        return True
```

This may require scanning every stored word.

#### Approach 2 – HashSet

```python
words = {"apple", "app", "ape", "bat", "ball"}
```

A HashSet provides efficient exact word searching.

However, prefix searching generally requires scanning the stored words unless prefixes are indexed separately.

#### Approach 3 – Trie

```text
Root → a → p → p
```

If the entire path exists, the prefix exists.

The search time depends on the prefix length.

### Complexity Comparison

Let:

- `N` = Number of stored words.
- `L` = Length of the current word.
- `P` = Length of the prefix.

| Operation | List | HashSet | Trie |
|---|---|---|---|
| Insert | O(1) amortized append | O(L) expected including hashing | O(L) |
| Exact Search | O(N × L) | O(L) expected including hashing | O(L) |
| Prefix Search | O(N × P) | O(N × P) | O(P) |
| Autocomplete | Scan stored words | Scan stored words | Navigate prefix and retrieve suggestions |

### Important Observation

- Use a HashSet when only exact word lookup is required.
- Consider a Trie when prefix-based operations are frequent.
- Consider Trie + DFS when multiple matching paths must be explored.
- Consider Trie + cached suggestions for repeated autocomplete queries.

---

## 3. How to Identify Trie Patterns

| Keywords / Requirements | Recommended Approach |
|---|---|
| Prefix searching | Trie |
| Insert and search words | Trie / HashSet |
| Check whether a word starts with a prefix | Trie |
| Autocomplete system | Trie + DFS / Cached Suggestions |
| Search suggestions | Trie + Sorting |
| Wildcard character matching | Trie + DFS |
| Dictionary word matching | Trie |
| Multiple words sharing prefixes | Trie |
| Longest common prefix | Trie / String Comparison |
| Replace words with shortest root | Trie |
| Find multiple words in a matrix | Trie + DFS + Backtracking |
| Maximum XOR | Binary Trie |
| Prefix sum of dictionary values | Trie + Aggregation |
| Most frequent suggestions | Trie + Heap / Cached Rankings |
| IP prefix matching | Binary Trie / Prefix Tree |
| Hierarchical path matching | Trie |

### Decision-Making Framework

```text
Do I only need exact word searching?
    → HashSet may be sufficient.

Do I need prefix searching?
    → Trie.

Do I need to explore multiple matching characters?
    → Trie + DFS.

Do I need to retrieve matching words?
    → Trie + DFS.

Do I need the first three alphabetical suggestions?
    → Sorting + Trie + Cached Suggestions.

Do I need both matrix traversal and dictionary searching?
    → Trie + Backtracking.

Do I need maximum or minimum XOR?
    → Binary Trie.

Do I need to aggregate values belonging to a prefix?
    → Trie + Additional Node Metadata.
```

### Important Pattern Recognition

| Requirement | Additional Information Stored |
|---|---|
| Complete word verification | `isEnd` |
| Alphabetical suggestions | `suggestions` |
| Number of words sharing a prefix | `count` |
| Sum of values sharing a prefix | `total` |
| Word retrieval | `word` |
| Frequency-based suggestions | `frequency` |

The underlying Trie structure remains similar. The additional information stored at each node depends on the problem.

---

## 4. Trie Operations and Universal Templates

### 4.1 TrieNode Structure

A standard TrieNode contains two variables.

```python
class TrieNode:
    def __init__(self):
        self.children = {}
        self.isEnd = False
```

| Variable | Purpose |
|---|---|
| `children` | Dictionary mapping characters to child nodes |
| `isEnd` | Indicates whether a complete word ends at this node |

### 4.2 Initializing a Trie

```python
class Trie:
    def __init__(self):
        self.root = TrieNode()
```

Initially:

```text
root.children = {}
root.isEnd = False
```

Every operation starts from the root.

```python
curr = self.root
```

Using a temporary pointer allows traversal without losing the original root reference.

---

### 4.3 Universal Insert Template

```python
def insert(self, word):
    curr = self.root

    for ch in word:
        if ch not in curr.children:
            curr.children[ch] = TrieNode()

        curr = curr.children[ch]

    curr.isEnd = True
```

### Algorithm

1. Initialize the current pointer to the root.
2. Traverse every character of the word.
3. Create a new child node when the character is missing.
4. Move to the corresponding child node.
5. Mark the final node as the end of a complete word.

### Dry Run

```text
Insert: "apple"
```

| Character | Current Node | Character Exists? | Action | Current Prefix |
|---|---|---|---|---|
| a | Root | No | Create | a |
| p | a | No | Create | ap |
| p | First p | No | Create | app |
| l | Second p | No | Create | appl |
| e | l | No | Create | apple |

```text
Root
  |
  a  (False)
  |
  p  (False)
  |
  p  (False)
  |
  l  (False)
  |
  e  (True)
```

**Time Complexity:** O(L)

**Additional Space:** O(L) worst case.

---

### 4.4 Universal Search Template

```python
def search(self, word):
    curr = self.root

    for ch in word:
        if ch not in curr.children:
            return False

        curr = curr.children[ch]

    return curr.isEnd
```

### Algorithm

1. Start from the root.
2. Traverse every character.
3. Return False if any required character is missing.
4. Move to the corresponding child node.
5. Return the end-of-word flag after processing all characters.

**Time Complexity:** O(L)

**Auxiliary Space:** O(1)

---

### 4.5 Universal Prefix Search Template

```python
def startsWith(self, prefix):
    curr = self.root

    for ch in prefix:
        if ch not in curr.children:
            return False

        curr = curr.children[ch]

    return True
```

### Algorithm

1. Start from the root.
2. Traverse each character of the prefix.
3. Return False if any required character is missing.
4. Move to the corresponding child node.
5. Return True after successfully processing the entire prefix.

**Time Complexity:** O(P)

**Auxiliary Space:** O(1)

---

### 4.6 Search vs StartsWith

Assume only `"apple"` has been inserted.

| Input | Search | StartsWith |
|---|---|---|
| `"a"` | False | True |
| `"ap"` | False | True |
| `"app"` | False | True |
| `"appl"` | False | True |
| `"apple"` | True | True |
| `"apples"` | False | False |
| `"banana"` | False | False |

Both operations use identical traversal logic.

Only the final return condition changes.

```python
# Exact word search
return curr.isEnd
```

```python
# Prefix search
return True
```

### Memory Trick

```text
Search     → Path Exists + Complete Word.
StartsWith → Path Exists.
```

---

### 4.7 Universal Wildcard Search Template

Use recursive DFS when a character can represent multiple possible choices.

```python
def search(self, word):

    def dfs(curr, index):
        if index == len(word):
            return curr.isEnd

        ch = word[index]

        if ch == ".":
            for child in curr.children.values():
                if dfs(child, index + 1):
                    return True

            return False

        if ch not in curr.children:
            return False

        return dfs(curr.children[ch], index + 1)

    return dfs(self.root, 0)
```

### Important Conditions

| Condition | Action |
|---|---|
| All characters consumed | Return `curr.isEnd` |
| Normal character exists | Explore corresponding child |
| Normal character missing | Return False |
| Wildcard encountered | Explore possible children |
| Any branch succeeds | Return True |
| All branches fail | Return False |

---

### 4.8 Universal Autocomplete Template

For autocomplete problems, store additional information at every prefix node.

```python
class TrieNode:
    def __init__(self):
        self.children = {}
        self.suggestions = []
```

### Insertion Template

```python
def insert(word):
    curr = root

    for ch in word:
        if ch not in curr.children:
            curr.children[ch] = TrieNode()

        curr = curr.children[ch]

        if len(curr.suggestions) < 3:
            curr.suggestions.append(word)
```

This template assumes products are inserted in lexicographical order.

### Search Template

```python
curr = root
ans = []

for ch in searchWord:
    if curr and ch in curr.children:
        curr = curr.children[ch]
        ans.append(curr.suggestions)
    else:
        curr = None
        ans.append([])
```

### Memory Trick

```text
Sort First.
Build Trie.
Cache Suggestions.
Search Character by Character.
```

---

## 5. Python Implementation and Important Concepts

### 5.1 Understanding `curr` and `curr.children`

```python
curr = self.root
```

| Expression | Meaning |
|---|---|
| `curr` | Current TrieNode object |
| `curr.children` | Dictionary belonging to the current node |
| `curr.children[ch]` | Child node corresponding to a character |
| `curr.isEnd` | Complete word indicator |
| `curr.suggestions` | Products stored at the current prefix node |

### Creating a Child

```python
curr.children[ch] = TrieNode()
```

### Moving to a Child

```python
curr = curr.children[ch]
```

### Important Difference

```python
# Incorrect
curr[ch] = TrieNode()
```

```python
# Correct
curr.children[ch] = TrieNode()
```

A TrieNode object contains a dictionary named `children`. Character entries must be inserted into that dictionary.

---

### 5.2 Every TrieNode Has Its Own Dictionary

Consider inserting `"apple"`.

```text
Root.children      = {"a": TrieNode}
a.children         = {"p": TrieNode}
First p.children   = {"p": TrieNode}
Second p.children  = {"l": TrieNode}
l.children         = {"e": TrieNode}
e.children         = {}
```

### Why Are Two Nodes Created for `p`?

The first `p` is inserted into node `a`'s dictionary.

The second `p` is inserted into the first `p` node's dictionary.

Since each node maintains an independent dictionary, repeated characters can occupy different nodes.

```python
if ch not in curr.children:
    curr.children[ch] = TrieNode()
```

This condition checks whether the character exists among the current node's children.

It does not search the entire Trie.

### Example With Repeated Characters

```text
Insert "aaa"

Root
  |
  a
  |
  a
  |
  a*
```

Three separate character nodes are created.

---

### 5.3 Why Do We Need `isEnd`?

Suppose we insert `"apple"`.

```text
Root → a → p → p → l → e*
```

```text
search("app")     → False
startsWith("app") → True
```

Now insert `"app"`.

```text
Root → a → p → p* → l → e*
```

```text
search("app")     → True
search("apple")   → True
```

No additional character nodes are required.

Only the second `p` node's end-of-word flag changes.

### Important Observation

A complete word can also be a prefix of another word.

Checking whether a node is a leaf cannot reliably determine whether it represents a complete word.

---

### 5.4 Dictionary Operations

```python
curr.children = {
    "a": TrieNode(),
    "b": TrieNode(),
    "c": TrieNode()
}
```

| Operation | Result |
|---|---|
| `curr.children.keys()` | Characters |
| `curr.children.values()` | TrieNode objects |
| `curr.children.items()` | Character and TrieNode pairs |
| `ch in curr.children` | Character existence |
| `curr.children[ch]` | Corresponding child node |
| `curr.children.get(ch)` | Child node or None |

### When to Use `.values()`

```python
for child in curr.children.values():
    dfs(child, index + 1)
```

Useful when every possible child must be explored.

### When to Use `.items()`

```python
for ch, child in curr.children.items():
    pass
```

Useful when both the character and its corresponding child node are required.

---

### 5.5 Dictionary vs Fixed-Size Array

#### Dictionary Implementation

```python
class TrieNode:
    def __init__(self):
        self.children = {}
        self.isEnd = False
```

#### Fixed-Size Array Implementation

```python
class TrieNode:
    def __init__(self):
        self.children = [None] * 26
        self.isEnd = False
```

### Character Index Calculation

```python
index = ord(ch) - ord("a")
```

| Character | Calculation | Index |
|---|---|---:|
| a | 97 - 97 | 0 |
| b | 98 - 97 | 1 |
| c | 99 - 97 | 2 |
| z | 122 - 97 | 25 |

### Comparison

| Property | Dictionary | Fixed-Size Array |
|---|---|---|
| Child lookup | O(1) expected | O(1) |
| Storage | Existing children | 26 references per node |
| Character support | Flexible | Fixed alphabet |
| Implementation | Simpler | Requires index conversion |
| Sparse nodes | Stores only existing edges | Allocates unused slots |
| Iterating actual children | Direct | Requires checking slots |

Dictionary-based implementation is convenient for Python and supports flexible character sets.

---

### 5.6 Recursive Helper With Index

```python
def search(self, word):

    def dfs(curr, index):
        pass

    return dfs(self.root, 0)
```

| Parameter | Responsibility |
|---|---|
| `curr` | Tracks the current position inside the Trie |
| `index` | Tracks the current position inside the search word |

### Why Pass an Index?

```python
dfs(child, index + 1)
```

Using an index avoids repeatedly creating new substrings.

```python
# Creates a new substring
dfs(child, word[1:])
```

Repeated string slicing introduces additional time and memory overhead.

### Why Is `nonlocal` Unnecessary?

The helper function only reads the enclosing variable `word`.

It does not reassign it.

Each recursive call receives its own index value.

---

## 6. Problems Practiced

# 6.1 LC 208 – Implement Trie (Prefix Tree)

**Problem:** [LeetCode 208](https://leetcode.com/problems/implement-trie-prefix-tree/)

**Difficulty:** Medium

**Pattern:** Trie + HashMap + Design

### Problem Statement

Implement a Trie that supports the following operations.

| Operation | Responsibility |
|---|---|
| `Trie()` | Initialize an empty Trie |
| `insert(word)` | Insert a complete word |
| `search(word)` | Check whether a complete word exists |
| `startsWith(prefix)` | Check whether any word starts with the prefix |

### Example

```text
Input:

["Trie","insert","search","search",
 "startsWith","insert","search"]

[[],["apple"],["apple"],["app"],
 ["app"],["app"],["app"]]

Output:

[null,null,true,false,true,null,true]
```

---

### Approach 1 – Brute Force Using HashSet

#### Intuition

A HashSet provides efficient insertion and exact word searching.

For prefix searching, we iterate through the stored words and check whether any word starts with the required prefix.

#### Algorithm

1. Initialize an empty HashSet.
2. Insert complete words into the HashSet.
3. Use membership checking for exact word searches.
4. Iterate through stored words for prefix searches.
5. Return True when a matching prefix is found.

#### Code

```python
class Trie:

    def __init__(self):
        self.words = set()

    def insert(self, word: str) -> None:
        self.words.add(word)

    def search(self, word: str) -> bool:
        return word in self.words

    def startsWith(self, prefix: str) -> bool:
        for word in self.words:
            if word.startswith(prefix):
                return True

        return False
```

#### Complexity

| Operation | Time Complexity |
|---|---|
| Insert | O(L) expected including hashing |
| Search | O(L) expected including hashing |
| StartsWith | O(N × P) worst case |

**Storage Complexity:** O(N × M) worst case, including stored strings.

**Bottleneck:** Prefix searching may require checking every stored word.

---

### Approach 2 – Optimal Trie Implementation

#### Intuition

Store words character by character and reuse existing prefix paths.

Each node maintains:

- A dictionary containing child nodes.
- A Boolean flag indicating whether a complete word ends at that node.

#### Insert Algorithm

1. Start from the root.
2. Traverse each character.
3. Create a node when the character is missing.
4. Move to the corresponding child.
5. Mark the final node as a complete word.

#### Search Algorithm

1. Start from the root.
2. Traverse each character.
3. Return False if any character is missing.
4. Move to the corresponding child.
5. Return the final node's end-of-word flag.

#### StartsWith Algorithm

1. Start from the root.
2. Traverse each character of the prefix.
3. Return False if any character is missing.
4. Move to the corresponding child.
5. Return True after processing the entire prefix.

#### Optimal Code

```python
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
```

### Complete Dry Run

#### Step 1 – Initialize Trie

```text
root.children = {}
root.isEnd = False
```

#### Step 2 – Insert `"apple"`

| Character | Current Node | Exists? | Action | Prefix |
|---|---|---|---|---|
| a | Root | No | Create | a |
| p | a | No | Create | ap |
| p | First p | No | Create | app |
| l | Second p | No | Create | appl |
| e | l | No | Create | apple |

```text
Root
  |
  a  (False)
  |
  p  (False)
  |
  p  (False)
  |
  l  (False)
  |
  e  (True)
```

#### Step 3 – Search `"apple"`

| Character | Exists? | isEnd |
|---|---|---|
| a | Yes | False |
| p | Yes | False |
| p | Yes | False |
| l | Yes | False |
| e | Yes | True |

```text
Final node isEnd = True

Output: True
```

#### Step 4 – Search `"app"`

```text
Root → a → p → p

All characters exist.
Final node isEnd = False.

Output: False
```

#### Step 5 – StartsWith `"app"`

```text
Root → a → p → p

All characters exist.
End-of-word verification is unnecessary.

Output: True
```

#### Step 6 – Insert `"app"`

| Character | Current Node | Exists? | Action |
|---|---|---|---|
| a | Root | Yes | Reuse |
| p | a | Yes | Reuse |
| p | First p | Yes | Reuse |

```text
Root
  |
  a  (False)
  |
  p  (False)
  |
  p  (True)
  |
  l  (False)
  |
  e  (True)
```

The second `p` is marked as a complete word.

No additional nodes are created.

#### Step 7 – Search `"app"`

```text
All characters exist.
Final node isEnd = True.

Output: True
```

### Final Output

```text
[null,null,true,false,true,null,true]
```

### Alternative Implementation – Common Traversal Helper

The search and prefix search methods share the same traversal logic.

We can avoid duplication by creating a common helper function.

```python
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
            if ch not in curr.children:
                curr.children[ch] = TrieNode()

            curr = curr.children[ch]

        curr.isEnd = True

    def _find(self, text):
        curr = self.root

        for ch in text:
            if ch not in curr.children:
                return None

            curr = curr.children[ch]

        return curr

    def search(self, word: str) -> bool:
        node = self._find(word)
        return node is not None and node.isEnd

    def startsWith(self, prefix: str) -> bool:
        return self._find(prefix) is not None
```

### Complexity Comparison

| Operation | HashSet | Trie | Trie Additional Space |
|---|---|---|---|
| Insert | O(L) expected | O(L) | O(L) worst case |
| Search | O(L) expected | O(L) | O(1) |
| StartsWith | O(N × P) | O(P) | O(1) |

**Total Trie Storage:** O(N × M) worst case.

### Edge Cases

| Operations | Expected Result |
|---|---|
| Search before insertion | False |
| Insert `"apple"`, search `"app"` | False |
| Insert `"apple"`, startsWith `"app"` | True |
| Insert `"apple"` and `"app"`, search `"app"` | True |
| Insert `"apple"` twice, search `"apple"` | True |
| Insert `"aaa"`, search `"aa"` | False |
| Insert `"cat"`, startsWith `"cats"` | False |
| Insert `"car"` and `"card"`, search `"car"` | True |

### Key Takeaways

- Every TrieNode maintains its own children dictionary.
- Shared prefixes reuse existing nodes.
- Repeated characters can occupy different nodes.
- Always initialize the current pointer from the root.
- Move to the child regardless of whether it was created or reused.
- Mark `isEnd` only after processing the entire word.
- Search and prefix search differ only in their final return condition.

### Memory Trick

```text
INSERT:
Missing  → Create.
Existing → Reuse.
End      → Mark True.

SEARCH:
Missing → False.
End     → Return isEnd.

STARTSWITH:
Missing → False.
End     → Return True.
```

---

# 6.2 LC 211 – Design Add and Search Words Data Structure

**Problem:** [LeetCode 211](https://leetcode.com/problems/design-add-and-search-words-data-structure/)

**Difficulty:** Medium

**Pattern:** Trie + Recursive DFS + Wildcard Matching

### Problem Statement

Design a data structure that supports adding new words and searching previously added words.

The search word may contain a wildcard character `.`.

A wildcard represents exactly one arbitrary character.

### Supported Operations

| Method | Responsibility |
|---|---|
| `WordDictionary()` | Initialize an empty dictionary |
| `addWord(word)` | Insert a complete word |
| `search(word)` | Check whether any stored word matches the pattern |

### Example

```text
Input:

["WordDictionary","addWord","addWord","addWord",
 "search","search","search","search"]

[[],["bad"],["dad"],["mad"],
 ["pad"],["bad"],[".ad"],["b.."]]

Output:

[null,null,null,null,false,true,true,true]
```

### Trie Representation

```text
                  Root
                /  |  \
               b   d   m
               |   |   |
               a   a   a
               |   |   |
               d*  d*  d*
```

### Important Test Cases

| Search Pattern | Output | Reason |
|---|---|---|
| `"bad"` | True | Exact match |
| `"pad"` | False | Missing character |
| `".ad"` | True | Matches bad, dad or mad |
| `"b.."` | True | Matches bad |
| `"b.d"` | True | Matches bad |
| `"ba."` | True | Matches bad |
| `"..d"` | True | Matches all three words |
| `".a."` | True | Matches all three words |
| `"b.e"` | False | No complete match |
| `"ba"` | False | Prefix only |
| `".."` | False | No two-character word |
| `"bad."` | False | No four-character word |

---

### Approach 1 – Brute Force Using List

#### Intuition

Store every inserted word in a list.

During search, compare the pattern with every stored word of the same length.

A wildcard matches any single character.

#### Algorithm

1. Initialize an empty list.
2. Append words during insertion.
3. During search, skip words having different lengths.
4. Compare corresponding characters while ignoring wildcard positions.
5. Return True when a complete match is found.
6. Return False after checking all candidates.

#### Code

```python
class WordDictionary:

    def __init__(self):
        self.words = []

    def addWord(self, word: str) -> None:
        self.words.append(word)

    def search(self, word: str) -> bool:

        for stored in self.words:
            if len(stored) != len(word):
                continue

            matched = True

            for i in range(len(word)):
                if word[i] != "." and word[i] != stored[i]:
                    matched = False
                    break

            if matched:
                return True

        return False
```

### Dry Run

```text
Stored Words = ["bad", "dad", "mad"]

Search = ".ad"
```

| Stored Word | Pattern | Comparison | Result |
|---|---|---|---|
| bad | .ad | Wildcard, a == a, d == d | True |

The search terminates after the first successful match.

### Complexity

| Operation | Time Complexity |
|---|---|
| AddWord | O(1) amortized |
| Search | O(N × L) worst case |

**Storage Complexity:** O(N × M), including stored strings.

**Search Auxiliary Space:** O(1)

**Bottleneck:** Every search may require comparing the pattern against all stored words.

---

### Approach 2 – Optimal Trie + Recursive DFS

#### Intuition

Insertion remains identical to LC 208.

Searching changes because a wildcard can represent multiple possible child nodes.

- A normal character allows movement along one specific path.
- A wildcard allows exploration of every possible child.
- A successful branch is sufficient to return True.

### Recursive Helper

```python
dfs(curr, index)
```

| Parameter | Purpose |
|---|---|
| `curr` | Current TrieNode |
| `index` | Current character position in the search pattern |

### Algorithm

1. Define a recursive helper function with the current node and character index.
2. If all characters have been consumed, return the current node's end-of-word flag.
3. Retrieve the current character.
4. If the character is a wildcard, recursively explore every available child.
5. Return True immediately when any branch succeeds.
6. Return False after all wildcard branches fail.
7. For a normal character, return False if it is missing.
8. Otherwise, recursively explore its corresponding child.

### Important Conditions

```python
# End of search pattern
if index == len(word):
    return curr.isEnd
```

```python
# Normal character
return dfs(curr.children[ch], index + 1)
```

```python
# Wildcard
for child in curr.children.values():
    if dfs(child, index + 1):
        return True

return False
```

### Optimal Code

```python
class TrieNode:
    def __init__(self):
        self.children = {}
        self.isEnd = False


class WordDictionary:

    def __init__(self):
        self.root = TrieNode()

    def addWord(self, word: str) -> None:
        curr = self.root

        for ch in word:
            if ch not in curr.children:
                curr.children[ch] = TrieNode()

            curr = curr.children[ch]

        curr.isEnd = True

    def search(self, word: str) -> bool:

        def dfs(curr, index):
            if index == len(word):
                return curr.isEnd

            ch = word[index]

            # Explore all possible children for a wildcard
            if ch == ".":
                for child in curr.children.values():
                    if dfs(child, index + 1):
                        return True

                return False

            if ch not in curr.children:
                return False

            return dfs(curr.children[ch], index + 1)

        return dfs(self.root, 0)
```

---

### Dry Run 1 – Normal Search

```text
Stored Words = ["bad", "dad", "mad"]

Search = "bad"

Index:  0   1   2
Char:   b   a   d
```

### Recursive Call Flow

```text
dfs(root, 0)
    ch = 'b'

    dfs(b, 1)
        ch = 'a'

        dfs(a, 2)
            ch = 'd'

            dfs(d, 3)
                index == len(word)

                return curr.isEnd
                return True
```

| Current Node | Index | Character | Action |
|---|---:|---|---|
| Root | 0 | b | Move to b |
| b | 1 | a | Move to a |
| a | 2 | d | Move to d |
| d | 3 | End | Return True |

```text
Output: True
```

---

### Dry Run 2 – Wildcard at the Beginning

```text
Search = ".ad"

Index:  0   1   2
Char:   .   a   d
```

```text
dfs(root, 0)
    ch = '.'

    Try child 'b':

        dfs(b, 1)
            ch = 'a'

            dfs(a, 2)
                ch = 'd'

                dfs(d, 3)
                    return curr.isEnd
                    return True

    First branch succeeds.

    Return True immediately.
```

The remaining branches are skipped because a successful match has already been found.

```text
Output: True
```

---

### Dry Run 3 – Multiple Wildcards

```text
Search = "b.."

Index:  0   1   2
Char:   b   .   .
```

```text
dfs(root, 0)
    ch = 'b'

    dfs(b, 1)
        ch = '.'

        Try child 'a':

            dfs(a, 2)
                ch = '.'

                Try child 'd':

                    dfs(d, 3)
                        return curr.isEnd
                        return True
```

```text
Matched Word = "bad"

Output: True
```

---

### Dry Run 4 – First Wildcard Branch Fails

This is an important interview test case.

```text
Stored Words = ["bad", "bat", "car"]

Search = ".ar"
```

```text
                  Root
                 /    \
                b      c
                |      |
                a      a
               / \     |
              d*  t*   r*
```

### Recursive Call Flow

```text
dfs(root, 0)
    ch = '.'

    Try child 'b':

        dfs(b, 1)
            ch = 'a'

            dfs(a, 2)
                ch = 'r'

                'r' is missing.
                return False

    First branch failed.
    Continue with the next child.

    Try child 'c':

        dfs(c, 1)
            ch = 'a'

            dfs(a, 2)
                ch = 'r'

                dfs(r, 3)
                    return curr.isEnd
                    return True

    return True
```

### Detailed Dry Run

| Current Node | Index | Character | Action |
|---|---:|---|---|
| Root | 0 | . | Explore children |
| b | 1 | a | Move to a |
| a from b | 2 | r | Missing, return False |
| c | 1 | a | Move to a |
| a from c | 2 | r | Move to r |
| r | 3 | End | Return True |

```text
Output: True
```

### Why Is Returning False Inside the Loop Incorrect?

```python
# Incorrect
for child in curr.children.values():
    return dfs(child, index + 1)
```

This returns the result of the first explored branch.

If that branch fails, other possible matches are never explored.

```python
# Correct
for child in curr.children.values():
    if dfs(child, index + 1):
        return True

return False
```

Return False only after every possible branch fails.

---

### Dry Run 5 – Prefix Exists but Complete Word Does Not

```text
Stored Words = ["apple"]

Search = "app"
```

```text
dfs(root, 0)
    dfs(a, 1)
        dfs(p, 2)
            dfs(p, 3)
                index == len(word)

                curr.isEnd = False

                return False
```

```text
Output: False
```

Matching every character is insufficient when the final node does not represent a complete word.

---

### Why Increment the Index for a Wildcard?

A wildcard consumes exactly one character.

```text
Search = ".ar"

Index 0 → Wildcard
Index 1 → a
Index 2 → r
Index 3 → End of word
```

Regardless of which child is selected, the next recursive call must process the next character.

```python
dfs(child, index + 1)
```

### Why Use DFS for Normal Characters as Well?

Using the same helper function for every search simplifies implementation.

| Character Type | Recursive Behavior |
|---|---|
| Normal character | Explore exactly one child |
| Wildcard | Explore multiple possible children |
| End of pattern | Return end-of-word status |

### Complexity Analysis

Let:

- `L` = Length of the search word.
- `D` = Number of wildcard characters.
- `A` = Alphabet size, 26 for lowercase English letters.
- `T` = Total number of Trie nodes.

| Operation | Time | Additional Space |
|---|---|---|
| AddWord | O(L) | O(L) worst case |
| Normal Search | O(L) | O(L) |
| Wildcard Search | O(L × 26ᴰ) upper bound | O(L) |

A tighter upper bound for search is:

```text
O(min(T, L × 26^D))
```

The search cannot visit more nodes than actually exist in the Trie.

### Why Wildcard Search Can Be Expensive

| Number of Dots | Maximum Branch Combinations |
|---:|---:|
| 0 | 1 |
| 1 | 26 |
| 2 | 676 |
| 3 | 17,576 |
| 4 | 456,976 |

LC 211 allows at most two wildcard characters per search.

### Complexity Comparison

| Approach | AddWord | Search | Search Auxiliary Space |
|---|---|---|---|
| List | O(1) amortized | O(N × L) | O(1) |
| Trie without wildcard | O(L) | O(L) | O(L) recursive |
| Trie with wildcard | O(L) | O(L × 26ᴰ) upper bound | O(L) |

### Edge Cases

Assume the stored words are `["bad", "dad", "mad"]`.

| Search Pattern | Output |
|---|---|
| `"bad"` | True |
| `"pad"` | False |
| `".ad"` | True |
| `"b.d"` | True |
| `"ba."` | True |
| `"b.."` | True |
| `".a."` | True |
| `"ba"` | False |
| `".."` | False |
| `"bad."` | False |
| `".az"` | False |

### Key Takeaways

- Dictionary word storage suggests a Trie.
- Wildcard matching introduces branching.
- DFS explores multiple possible matching paths.
- A normal character explores one child.
- A wildcard explores all possible children until a match is found.
- Every recursive call consumes one character.
- Any successful branch is sufficient.
- Check `isEnd` only after consuming the entire search pattern.
- Use an index to avoid repeatedly copying substrings.

### Pattern Connection

| Problem | Recursive Logic |
|---|---|
| LC 98 – Validate BST | All branches must succeed using AND |
| LC 211 – Wildcard Search | Any branch can succeed using OR |

### Memory Trick

```text
Normal Character → ONE path.
Wildcard         → MULTIPLE paths.
Missing Character → False.
End of Word      → Check isEnd.

One branch succeeds → True.
All branches fail   → False.
```

---

# 6.3 LC 1268 – Search Suggestions System

**Problem:** [LeetCode 1268](https://leetcode.com/problems/search-suggestions-system/)

**Difficulty:** Medium

**Pattern:** Trie + Sorting + Prefix Matching + Cached Suggestions

### Problem Statement

Given an array of product names and a search word, return at most three matching product suggestions after every character of the search word is typed.

### Important Conditions

- Suggestions must start with the currently typed prefix.
- Suggestions must be in lexicographical order.
- Return at most three suggestions for each prefix.
- Return an empty list when no product matches.
- The answer must contain one list for every character of the search word.

### Example 1

```python
products = ["mobile", "mouse", "moneypot", "monitor", "mousepad"]
searchWord = "mouse"
```

| Character | Prefix | Suggestions |
|---|---|---|
| m | m | mobile, moneypot, monitor |
| o | mo | mobile, moneypot, monitor |
| u | mou | mouse, mousepad |
| s | mous | mouse, mousepad |
| e | mouse | mouse, mousepad |

```python
[
    ["mobile", "moneypot", "monitor"],
    ["mobile", "moneypot", "monitor"],
    ["mouse", "mousepad"],
    ["mouse", "mousepad"],
    ["mouse", "mousepad"]
]
```

### Example 2

```python
products = ["bags", "baggage", "banner", "box", "cloths"]
searchWord = "bagsy"
```

```python
[
    ["baggage", "bags", "banner"],
    ["baggage", "bags", "banner"],
    ["bags", "baggage"],
    ["bags"],
    []
]
```

The lexicographically sorted suggestions for `"bag"` are `["baggage", "bags"]`, so the correct complete output is:

```python
[
    ["baggage", "bags", "banner"],
    ["baggage", "bags", "banner"],
    ["baggage", "bags"],
    ["bags"],
    []
]
```

---

### Approach 1 – Brute Force Using Sorting + Linear Search

#### Intuition

Sort the products first so matching products are encountered in lexicographical order.

For every prefix, scan the sorted products and collect the first three matches.

#### Algorithm

1. Sort all products lexicographically.
2. Initialize an empty prefix.
3. Add each character of the search word to the prefix.
4. Traverse the sorted products and collect matching products.
5. Stop once three matching products are found.
6. Append the current suggestions to the answer.

#### Code

```python
class Solution:
    def suggestedProducts(
        self, products: list[str], searchWord: str
    ) -> list[list[str]]:

        products.sort()
        ans = []
        prefix = ""

        for ch in searchWord:
            prefix += ch
            suggestions = []

            for product in products:
                if product.startswith(prefix):
                    suggestions.append(product)

                if len(suggestions) == 3:
                    break

            ans.append(suggestions)

        return ans
```

### Dry Run

```text
Sorted Products:

["mobile", "moneypot", "monitor", "mouse", "mousepad"]
```

| Prefix | Matching Products Collected |
|---|---|
| m | mobile, moneypot, monitor |
| mo | mobile, moneypot, monitor |
| mou | mouse, mousepad |
| mous | mouse, mousepad |
| mouse | mouse, mousepad |

### Complexity

Let:

- `N` = Number of products.
- `L` = Maximum product length.
- `M` = Length of searchWord.
- `S` = Total number of characters across all products.

| Operation | Time Complexity |
|---|---|
| Sorting products | O(N × L × log N) worst case |
| Checking every prefix | O(N × M²) upper bound |
| Total | O(N × L × log N + N × M²) |

**Auxiliary Space:** O(N + M), including sorting workspace and prefix construction.

**Bottleneck:** Repeated scanning and comparison of products for every new prefix.

---

### Approach 2 – Sorting + Binary Search

#### Intuition

After sorting the products, all products sharing a common prefix appear consecutively.

Binary search can locate the first product that is lexicographically greater than or equal to the current prefix.

We only need to check the next three products.

#### Algorithm

1. Sort the products.
2. Build the current prefix character by character.
3. Use binary search to find the insertion position of the prefix.
4. Check at most three products starting from that position.
5. Append products that start with the prefix.

#### Code

```python
from bisect import bisect_left

class Solution:
    def suggestedProducts(
        self, products: list[str], searchWord: str
    ) -> list[list[str]]:

        products.sort()
        ans = []
        prefix = ""
        left = 0

        for ch in searchWord:
            prefix += ch

            # Locate the first possible matching product
            left = bisect_left(products, prefix, left)

            suggestions = []

            for product in products[left:left + 3]:
                if product.startswith(prefix):
                    suggestions.append(product)

            ans.append(suggestions)

        return ans
```

### Dry Run

```text
Index | Product
------|------------
  0   | mobile
  1   | moneypot
  2   | monitor
  3   | mouse
  4   | mousepad
```

| Prefix | Lower Bound Index | Suggestions |
|---|---:|---|
| m | 0 | mobile, moneypot, monitor |
| mo | 0 | mobile, moneypot, monitor |
| mou | 3 | mouse, mousepad |
| mous | 3 | mouse, mousepad |
| mouse | 3 | mouse, mousepad |

### Why Check Only Three Products?

All matching products appear together in sorted order.

Once the first possible matching product is located, only the next three positions can contribute to the required answer.

### Complexity

- **Sorting:** O(N × L × log N) worst case.
- **Prefix searching:** O(M² × log(N + 1)) upper bound including string comparisons.
- **Auxiliary Space:** O(N + M), including sorting workspace and prefix construction.

---

### Approach 3 – Sorting + Two Pointers

#### Intuition

After sorting the products, maintain a range containing products that match the current prefix.

For each additional character, shrink the range from both ends until the boundary products match the required character.

#### Algorithm

1. Sort all products.
2. Initialize left and right pointers at opposite ends.
3. Process the search word character by character.
4. Remove products from the left that are too short or have a mismatching character.
5. Remove products from the right using the same conditions.
6. Collect at most three products from the remaining range.

#### Code

```python
class Solution:
    def suggestedProducts(
        self, products: list[str], searchWord: str
    ) -> list[list[str]]:

        products.sort()

        left, right = 0, len(products) - 1
        ans = []

        for i, ch in enumerate(searchWord):

            while left <= right and (
                len(products[left]) <= i
                or products[left][i] != ch
            ):
                left += 1

            while left <= right and (
                len(products[right]) <= i
                or products[right][i] != ch
            ):
                right -= 1

            # Collect at most three products from the valid range
            ans.append(products[left:min(left + 3, right + 1)])

        return ans
```

### Dry Run

```text
Sorted Products:

["mobile", "moneypot", "monitor", "mouse", "mousepad"]
```

| Prefix | Left | Right | Suggestions |
|---|---:|---:|---|
| m | 0 | 4 | mobile, moneypot, monitor |
| mo | 0 | 4 | mobile, moneypot, monitor |
| mou | 3 | 4 | mouse, mousepad |
| mous | 3 | 4 | mouse, mousepad |
| mouse | 3 | 4 | mouse, mousepad |

### Complexity

- **Sorting:** O(N × L × log N) worst case.
- **Searching after sorting:** O(N + M).
- **Search Auxiliary Space:** O(1), excluding output.
- **Python Sorting Workspace:** O(N) worst case.

Each pointer moves in only one direction throughout the entire traversal.

---

### Approach 4 – Sorting + Trie + Cached Suggestions

#### Intuition

Instead of performing a separate search for matching products every time a character is typed, calculate the suggestions while constructing the Trie.

Sort the products before insertion.

Whenever a product passes through a prefix node, store the complete product if that node contains fewer than three suggestions.

Since products are inserted in sorted order, every node automatically stores the three lexicographically smallest matching products.

### Modified TrieNode Structure

```python
class TrieNode:
    def __init__(self):
        self.children = {}
        self.suggestions = []
```

### Why Is `isEnd` Unnecessary?

This problem requires retrieving matching products for a prefix.

It does not require determining whether the prefix itself is a complete word.

Each node directly stores the required matching products.

### Phase 1 – Build the Trie

1. Sort all products lexicographically.
2. Create a root TrieNode.
3. Define an insertion helper function.
4. Traverse each product character by character.
5. Create missing child nodes.
6. Move to the corresponding child.
7. Store the complete product if the suggestions list contains fewer than three products.
8. Continue until every character is processed.

### Phase 2 – Search Suggestions

1. Initialize the current pointer to the root.
2. Create an empty answer array.
3. Traverse the search word character by character.
4. If the character exists, move to its child.
5. Append the current node's suggestions list.
6. If a character is missing, set the current pointer to None.
7. Append an empty list for that prefix and every remaining prefix.
8. Return the final answer.

### Important Conditions

```python
# Maintain at most three suggestions
if len(curr.suggestions) < 3:
    curr.suggestions.append(word)
```

```python
# Verify that the prefix still exists
if curr and ch in curr.children:
```

### Optimal Trie Code

```python
class TrieNode:
    def __init__(self):
        self.children = {}
        self.suggestions = []


class Solution:
    def suggestedProducts(
        self, products: list[str], searchWord: str
    ) -> list[list[str]]:

        root = TrieNode()

        def insert(word):
            curr = root

            for ch in word:
                if ch not in curr.children:
                    curr.children[ch] = TrieNode()

                curr = curr.children[ch]

                # Cache the first three alphabetical matches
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
```

---

### Dry Run 1 – Building the Trie

```python
products = ["mobile", "mouse", "moneypot", "monitor", "mousepad"]

searchWord = "mouse"
```

#### Step 1 – Sort Products

```python
["mobile", "moneypot", "monitor", "mouse", "mousepad"]
```

#### Step 2 – Insert `"mobile"`

| Prefix Node | Stored Suggestions |
|---|---|
| m | [mobile] |
| mo | [mobile] |
| mob | [mobile] |
| mobi | [mobile] |
| mobil | [mobile] |
| mobile | [mobile] |

#### Step 3 – Insert `"moneypot"`

| Prefix Node | Stored Suggestions |
|---|---|
| m | [mobile, moneypot] |
| mo | [mobile, moneypot] |
| mon | [moneypot] |
| mone | [moneypot] |
| money | [moneypot] |
| moneyp | [moneypot] |
| moneypo | [moneypot] |
| moneypot | [moneypot] |

#### Step 4 – Insert `"monitor"`

| Prefix Node | Stored Suggestions |
|---|---|
| m | [mobile, moneypot, monitor] |
| mo | [mobile, moneypot, monitor] |
| mon | [moneypot, monitor] |
| moni | [monitor] |
| monit | [monitor] |
| monito | [monitor] |
| monitor | [monitor] |

#### Step 5 – Insert `"mouse"`

| Prefix Node | Action |
|---|---|
| m | Already contains three suggestions |
| mo | Already contains three suggestions |
| mou | Store mouse |
| mous | Store mouse |
| mouse | Store mouse |

#### Step 6 – Insert `"mousepad"`

| Prefix Node | Stored Suggestions |
|---|---|
| m | [mobile, moneypot, monitor] |
| mo | [mobile, moneypot, monitor] |
| mou | [mouse, mousepad] |
| mous | [mouse, mousepad] |
| mouse | [mouse, mousepad] |
| mousep | [mousepad] |
| mousepa | [mousepad] |
| mousepad | [mousepad] |

### Simplified Trie Representation

```text
                         Root
                           |
                           m
                           |
                          mo
                       /   |   \
                    mob   mon   mou
                     |    / \     |
                   mobi mone moni mous
                     |    |   |    |
                   mobil ... ... mouse
                     |             |
                   mobile        mousep
                                   |
                                mousepa
                                   |
                                mousepad
```

Each displayed prefix represents a separate TrieNode.

### Important Observation

Even when the suggestions list at `m` and `mo` is full, insertion must continue.

Otherwise, deeper prefix nodes such as `mou`, `mous` and `mouse` would never receive their matching products.

---

### Dry Run 2 – Searching the Trie

```text
searchWord = "mouse"

Initially:
curr = root
ans = []
```

| Character | Prefix | Stored Suggestions |
|---|---|---|
| m | m | [mobile, moneypot, monitor] |
| o | mo | [mobile, moneypot, monitor] |
| u | mou | [mouse, mousepad] |
| s | mous | [mouse, mousepad] |
| e | mouse | [mouse, mousepad] |

### Final Output

```python
[
    ["mobile", "moneypot", "monitor"],
    ["mobile", "moneypot", "monitor"],
    ["mouse", "mousepad"],
    ["mouse", "mousepad"],
    ["mouse", "mousepad"]
]
```

---

### Dry Run 3 – Missing Prefix

```python
products = ["apple", "app", "apply", "banana"]
searchWord = "apxyz"
```

After sorting:

```python
["app", "apple", "apply", "banana"]
```

### Stored Suggestions

| Prefix Node | Suggestions |
|---|---|
| a | [app, apple, apply] |
| ap | [app, apple, apply] |
| app | [app, apple, apply] |
| appl | [apple, apply] |
| apple | [apple] |
| apply | [apply] |

### Search Execution

| Character | Prefix | Exists? | Current Pointer | Suggestions |
|---|---|---|---|---|
| a | a | Yes | Node a | [app, apple, apply] |
| p | ap | Yes | Node ap | [app, apple, apply] |
| x | apx | No | None | [] |
| y | apxy | No | None | [] |
| z | apxyz | No | None | [] |

```python
[
    ["app", "apple", "apply"],
    ["app", "apple", "apply"],
    [],
    [],
    []
]
```

### Why Set `curr = None`?

Once a prefix fails, every longer prefix must also fail.

```text
"apx" does not exist.

Therefore:

"apxy"  cannot exist.
"apxyz" cannot exist.
```

Setting the current pointer to None preserves this failed state.

### Why Use Short-Circuit Evaluation?

```python
if curr and ch in curr.children:
```

If `curr` is None, Python skips evaluation of the second condition.

This prevents accessing the children attribute of a missing node.

---

### Why Sort Products Before Insertion?

Suppose products are inserted in their original order.

```python
["mobile", "mouse", "moneypot", "monitor", "mousepad"]
```

The first three suggestions stored at node `m` would be:

```python
["mobile", "mouse", "moneypot"]
```

These are not the three lexicographically smallest products.

After sorting:

```python
["mobile", "moneypot", "monitor", "mouse", "mousepad"]
```

The first three suggestions become:

```python
["mobile", "moneypot", "monitor"]
```

Sorting guarantees that every node receives matching products in the correct order.

### Why Store the Complete Product at Every Prefix Node?

Suppose we insert `"apple"`.

| Prefix | Stored Product |
|---|---|
| a | apple |
| ap | apple |
| app | apple |
| appl | apple |
| apple | apple |

Whenever a user types any prefix, the corresponding node already contains its suggestions.

A separate DFS traversal is unnecessary.

### Why Limit Suggestions to Three?

The problem requires at most three matching products.

Since products are inserted in sorted order, additional products cannot improve a full node's suggestions list.

However, insertion must still continue towards deeper nodes.

---

### Trie Complexity Analysis

Let:

- `N` = Number of products.
- `L` = Maximum product length.
- `M` = Length of searchWord.
- `S` = Total characters across all products.

| Operation | Time Complexity |
|---|---|
| Sorting products | O(N × L × log N) worst case |
| Building Trie | O(S) |
| Searching prefixes | O(M) |
| Total | O(N × L × log N + S + M) |

### Space Complexity

| Component | Space |
|---|---|
| Trie nodes | O(S) |
| Cached suggestions | O(S) string references |
| Search auxiliary space | O(1) |
| Output | O(M) |
| Total auxiliary space | O(S) |

Each suggestion list contains at most three references to existing product strings.

Python does not copy the complete product string when appending its reference to a list.

### Complete Approach Comparison

| Approach | Search Time After Sorting / Preprocessing | Additional Search Space |
|---|---|---|
| Linear Search | O(N × M²) upper bound | O(M) |
| Binary Search | O(M² × log(N + 1)) upper bound | O(M) |
| Two Pointers | O(N + M) | O(1) |
| Trie + Cached Suggestions | O(M) | O(1) |

The Trie requires O(S) additional preprocessing time and storage after sorting.

### When to Choose Each Approach

| Situation | Recommended Approach |
|---|---|
| Small input and simple implementation | Linear Search |
| Already sorted products | Binary Search |
| Single search query with limited memory | Two Pointers |
| Repeated queries against a stable catalog | Prebuilt Trie |
| Frequent product updates | Trie with maintained rankings or another dynamic index |

### Edge Cases

| Products | Search Word | Output |
|---|---|---|
| `["apple"]` | `"app"` | `[["apple"],["apple"],["apple"]]` |
| `["apple","banana"]` | `"xyz"` | `[[],[],[]]` |
| `["a","ab","abc","abcd"]` | `"a"` | `[["a","ab","abc"]]` |
| `["cat"]` | `"cats"` | `[["cat"],["cat"],["cat"],[]]` |
| `["app","apple"]` | `"ap"` | `[["app","apple"],["app","apple"]]` |
| `["bat","ball"]` | `"ba"` | `[["ball","bat"],["ball","bat"]]` |

### Key Takeaways

- Autocomplete and search suggestions indicate prefix-based searching.
- Sort products before inserting them.
- Store complete products at every prefix node.
- Maintain at most three suggestions per node.
- Move to the corresponding child before storing suggestions.
- Continue insertion even when the suggestions list is full.
- An end-of-word flag is unnecessary for this particular implementation.
- Cached suggestions eliminate repeated DFS traversal.
- Once a prefix fails, all remaining prefixes fail.
- The answer length must equal the search word length.

### Memory Trick

```text
Sort First.
Build Trie.
Cache Top 3.
Search Prefixes.
Append Empty Lists After Failure.
```

---

## 7. Important Python Tricks

### 7.1 Dictionary Membership

```python
if ch not in curr.children:
    curr.children[ch] = TrieNode()
```

Dictionary membership checks keys directly.

Calling `.keys()` is unnecessary.

### 7.2 Moving Between TrieNodes

```python
curr = curr.children[ch]
```

Equivalent in concept to moving through a linked list or binary tree.

```python
curr = curr.next
```

```python
curr = curr.left
```

### 7.3 Accessing Children Safely

```python
curr = curr.children.get(ch)
```

Returns None when the character is missing.

Useful for simplifying search implementations.

```python
def search(self, word):
    curr = self.root

    for ch in word:
        curr = curr.children.get(ch)

        if curr is None:
            return False

    return curr.isEnd
```

### 7.4 Iterating Through Child Nodes

```python
for child in curr.children.values():
    pass
```

Useful for wildcard matching and recursive exploration.

### 7.5 Using `any()` for Wildcard Matching

```python
if ch == ".":
    return any(
        dfs(child, index + 1)
        for child in curr.children.values()
    )
```

Equivalent to:

```python
if ch == ".":
    for child in curr.children.values():
        if dfs(child, index + 1):
            return True

    return False
```

Both versions stop when a successful branch is found.

### 7.6 Short-Circuit Evaluation

```python
if curr and ch in curr.children:
```

Prevents accessing `curr.children` when the current pointer is None.

### 7.7 Sorting Before Insertion

```python
products.sort()
```

Sorts the original input list in place.

```python
for product in sorted(products):
    insert(product)
```

Creates a sorted list while preserving the original input order.

### 7.8 Maintaining Top K Suggestions

```python
if len(curr.suggestions) < k:
    curr.suggestions.append(word)
```

Works when products are inserted in the required ranking order.

### 7.9 Avoid Repeated Substring Creation

```python
# Preferred
dfs(child, index + 1)
```

```python
# Creates a new string
dfs(child, word[1:])
```

### 7.10 Using `setdefault()`

```python
curr = curr.children.setdefault(ch, TrieNode())
```

This creates a missing dictionary entry automatically.

However, Python evaluates `TrieNode()` before calling `setdefault`, even when the character already exists.

Explicit membership checks avoid these unnecessary temporary node allocations.

---

## 8. Common Mistakes

### Mistake 1 – Incorrect Constructor Name

```python
# Incorrect
def __int__(self):
    self.children = {}
```

```python
# Correct
def __init__(self):
    self.children = {}
```

---

### Mistake 2 – Treating a TrieNode as a Dictionary

```python
# Incorrect
curr[ch] = TrieNode()
```

```python
# Correct
curr.children[ch] = TrieNode()
```

---

### Mistake 3 – Moving Only When a New Node Is Created

```python
# Incorrect
if ch not in curr.children:
    curr.children[ch] = TrieNode()
    curr = curr.children[ch]
```

```python
# Correct
if ch not in curr.children:
    curr.children[ch] = TrieNode()

curr = curr.children[ch]
```

The current pointer must move even when the child already exists.

---

### Mistake 4 – Marking Every Character as a Complete Word

```python
# Incorrect
for ch in word:
    if ch not in curr.children:
        curr.children[ch] = TrieNode()

    curr = curr.children[ch]
    curr.isEnd = True
```

```python
# Correct
for ch in word:
    if ch not in curr.children:
        curr.children[ch] = TrieNode()

    curr = curr.children[ch]

curr.isEnd = True
```

Only mark the final node after processing all characters.

---

### Mistake 5 – Returning True for Every Existing Path

```python
# Incorrect for exact word search
return True
```

```python
# Correct
return curr.isEnd
```

A prefix may exist without being a complete word.

---

### Mistake 6 – Checking `isEnd` for Prefix Search

```python
# Incorrect for startsWith
return curr.isEnd
```

```python
# Correct
return True
```

Successfully traversing the entire prefix is sufficient.

---

### Mistake 7 – Returning True Immediately for a Wildcard

```python
# Incorrect
if ch == ".":
    return True
```

```python
# Correct
if ch == ".":
    for child in curr.children.values():
        if dfs(child, index + 1):
            return True

    return False
```

Every remaining character must also match.

---

### Mistake 8 – Returning False After the First Failed Branch

```python
# Incorrect
for child in curr.children.values():
    return dfs(child, index + 1)
```

```python
# Correct
for child in curr.children.values():
    if dfs(child, index + 1):
        return True

return False
```

A different branch may contain the required word.

---

### Mistake 9 – Returning `isEnd` for a Missing Character

```python
# Incorrect
if ch not in curr.children:
    return curr.isEnd
```

```python
# Correct
if ch not in curr.children:
    return False
```

A missing character means the complete search pattern cannot match.

---

### Mistake 10 – Forgetting to Increment the Wildcard Index

```python
# Incorrect
dfs(child, index)
```

```python
# Correct
dfs(child, index + 1)
```

A wildcard consumes exactly one character.

---

### Mistake 11 – Storing Suggestions Outside the Insertion Loop

```python
# Incorrect
for ch in word:
    if ch not in curr.children:
        curr.children[ch] = TrieNode()

    curr = curr.children[ch]

if len(curr.suggestions) < 3:
    curr.suggestions.append(word)
```

This stores suggestions only at the final node.

```python
# Correct
for ch in word:
    if ch not in curr.children:
        curr.children[ch] = TrieNode()

    curr = curr.children[ch]

    if len(curr.suggestions) < 3:
        curr.suggestions.append(word)
```

Suggestions must be available at every prefix node.

---

### Mistake 12 – Stopping Insertion When Suggestions Are Full

```python
# Incorrect
if len(curr.suggestions) == 3:
    break
```

```python
# Correct
if len(curr.suggestions) < 3:
    curr.suggestions.append(word)
```

Continue traversing the remaining characters even when the current node is full.

---

### Mistake 13 – Incorrect Membership Check

```python
# Incorrect
if ch in curr.children[ch]:
```

```python
# Correct
if ch in curr.children:
```

Check the dictionary before accessing the child.

---

### Mistake 14 – Collecting Suggestions Before Moving

```python
# Incorrect
ans.append(curr.suggestions)
curr = curr.children[ch]
```

```python
# Correct
curr = curr.children[ch]
ans.append(curr.suggestions)
```

The suggestions must correspond to the newly typed prefix.

---

### Mistake 15 – Forgetting to Handle Missing Prefixes

```python
# Incorrect
if ch in curr.children:
    curr = curr.children[ch]
    ans.append(curr.suggestions)
```

```python
# Correct
if curr and ch in curr.children:
    curr = curr.children[ch]
    ans.append(curr.suggestions)
else:
    curr = None
    ans.append([])
```

All remaining prefixes require empty suggestion lists.

---

## 9. Important Edge Cases

| Edge Case | What to Verify |
|---|---|
| Empty dictionary | Search returns False |
| Single-character word | Correct end-of-word marking |
| Repeated characters | Separate nodes at different depths |
| Duplicate insertion | Existing path is reused |
| Multiple shared prefixes | Common nodes are reused |
| Complete word is also a prefix | Maintain `isEnd` |
| Prefix longer than stored word | Return False |
| Missing first character | Terminate search immediately |
| Missing final character | Return False |
| Wildcard at beginning | Explore root children |
| Wildcard in middle | Explore possible branches |
| Multiple wildcards | Recursive exploration |
| All wildcard branches fail | Return False |
| First wildcard branch fails | Continue remaining branches |
| Zero matching suggestions | Append an empty list |
| More than three suggestions | Keep first three |
| Missing prefix halfway | Remaining prefixes receive empty lists |
| Search word longer than product | Return empty lists for unmatched prefixes |
| Deep Trie | Consider iterative traversal |

---

## 10. Time and Space Complexity

### Variables

| Variable | Meaning |
|---|---|
| N | Number of stored words or products |
| L | Length of the current word, or maximum product length for sorting |
| M | Maximum stored word length, or searchWord length for LC 1268 |
| P | Prefix length |
| S | Total characters across all stored words |
| D | Number of wildcard characters |
| A | Alphabet size |
| T | Total number of Trie nodes |

### Standard Trie Complexity

| Operation | Time | Additional Space |
|---|---|---|
| Initialize | O(1) | O(1) |
| Insert | O(L) | O(L) worst case |
| Exact Search | O(L) | O(1) iterative |
| Prefix Search | O(P) | O(1) iterative |
| Build Trie | O(S) | O(S) |
| Recursive DFS Search | O(L) without wildcards | O(L) |
| Wildcard Search | O(L × Aᴰ) upper bound | O(L) |
| Cached Prefix Suggestions | O(P) | O(1) excluding output |

Dictionary operations assume expected constant-time lookup.

### Problems Complexity Summary

| LC | Approach | Time | Auxiliary Space |
|---|---|---|---|
| 208 | HashSet Insert | O(L) expected | O(1) excluding stored word |
| 208 | HashSet Prefix Search | O(N × P) | O(1) |
| 208 | Trie Insert | O(L) | O(L) worst case |
| 208 | Trie Search | O(L) | O(1) |
| 208 | Trie StartsWith | O(P) | O(1) |
| 211 | List Search | O(N × L) | O(1) |
| 211 | Recursive Trie Search | O(L × 26ᴰ) upper bound | O(L) |
| 1268 | Sorting + Linear Search | O(N × L × log N + N × M²) | O(N + M) |
| 1268 | Sorting + Binary Search | O(N × L × log N + M² × log(N + 1)) | O(N + M) |
| 1268 | Sorting + Two Pointers | O(N × L × log N + N + M) | O(N) sorting workspace |
| 1268 | Sorting + Trie | O(N × L × log N + S + M) | O(S) |

### Why Does Trie Search Take O(L)?

Each character requires one dictionary lookup and movement to the corresponding child.

```text
Number of characters = L
Expected work per character = O(1)

Total Time = O(L)
```

### Why Does Trie Storage Take O(S)?

Every inserted character creates at most one new node.

```text
Maximum character nodes = Total inserted characters

Maximum Trie nodes = S + 1
```

The additional node represents the root.

Shared prefixes reduce the actual number of allocated nodes.

### Why Does Wildcard Search Take O(L × 26ᴰ)?

Every wildcard can introduce up to 26 possible branches.

```text
D wildcard characters
26 possible lowercase letters

Maximum combinations = 26^D
```

Each candidate path requires at most L character checks.

### Why Does Cached Autocomplete Take O(M) Search Time?

The required suggestions are calculated during preprocessing.

For each typed character:

1. Perform a dictionary lookup.
2. Move to the corresponding child.
3. Append a suggestion list containing at most three references.

Each step requires expected constant time.

```text
Total Search Time = O(M)
```

---

## 11. Important Formulas and Cheat Sheet

### Standard TrieNode

```python
class TrieNode:
    def __init__(self):
        self.children = {}
        self.isEnd = False
```

### Autocomplete TrieNode

```python
class TrieNode:
    def __init__(self):
        self.children = {}
        self.suggestions = []
```

### Create a Child

```python
if ch not in curr.children:
    curr.children[ch] = TrieNode()
```

### Move to a Child

```python
curr = curr.children[ch]
```

### Mark Complete Word

```python
curr.isEnd = True
```

### Exact Search

```python
return curr.isEnd
```

### Prefix Search

```python
return True
```

### Missing Character

```python
if ch not in curr.children:
    return False
```

### Recursive Search Base Case

```python
if index == len(word):
    return curr.isEnd
```

### Normal Character

```python
return dfs(curr.children[ch], index + 1)
```

### Wildcard Character

```python
for child in curr.children.values():
    if dfs(child, index + 1):
        return True

return False
```

### Cache Top K Suggestions

```python
if len(curr.suggestions) < k:
    curr.suggestions.append(word)
```

### Handle Missing Prefix

```python
if curr and ch in curr.children:
    curr = curr.children[ch]
    ans.append(curr.suggestions)
else:
    curr = None
    ans.append([])
```

### Fixed Alphabet Index

```python
index = ord(ch) - ord("a")
```

### Quick Reference

| Requirement | Formula / Technique |
|---|---|
| Initialize traversal | `curr = self.root` |
| Create child | `curr.children[ch] = TrieNode()` |
| Move to child | `curr = curr.children[ch]` |
| Check character | `ch in curr.children` |
| Mark complete word | `curr.isEnd = True` |
| Exact word exists | `return curr.isEnd` |
| Prefix exists | `return True` |
| Retrieve all children | `curr.children.values()` |
| Recursive starting point | `dfs(self.root, 0)` |
| Consume character | `index + 1` |
| Wildcard matching | DFS + OR |
| Cache suggestions | `len(curr.suggestions) < 3` |
| Missing prefix | `curr = None` |
| Alphabet index | `ord(ch) - ord("a")` |

---

## 12. Interview Follow-Up Questions

### Q1. Why use a Trie instead of a HashSet?

A HashSet is efficient for exact word lookup.

A Trie provides efficient prefix searching, wildcard matching and autocomplete operations by sharing paths between words.

### Q2. Why does each TrieNode require its own children dictionary?

Every TrieNode represents a different prefix.

Its children represent the characters that can immediately follow that particular prefix.

Independent dictionaries allow the same character to appear at different depths and under different prefixes.

### Q3. Why do we need an end-of-word flag?

A complete word can also be a prefix of another word.

For example, `"app"` and `"apple"` share the same first three characters.

The end-of-word flag distinguishes complete inserted words from intermediate prefixes.

### Q4. What happens when the same word is inserted multiple times?

All existing nodes are reused.

The final node's `isEnd` flag remains True.

If duplicate frequency tracking is required, replace the Boolean flag with a counter.

### Q5. How can we count how many words start with a particular prefix?

Maintain a counter at every TrieNode.

Increment it whenever a word passes through the node during insertion.

```python
class TrieNode:
    def __init__(self):
        self.children = {}
        self.prefixCount = 0
        self.endCount = 0
```

```python
def insert(self, word):
    curr = self.root

    for ch in word:
        if ch not in curr.children:
            curr.children[ch] = TrieNode()

        curr = curr.children[ch]
        curr.prefixCount += 1

    curr.endCount += 1
```

For the words:

```python
["apple", "app", "apply", "ape"]
```

| Prefix | Prefix Count |
|---|---:|
| a | 4 |
| ap | 4 |
| app | 3 |
| appl | 2 |
| apple | 1 |

Repeated insertions are counted separately in this implementation.

### Q6. How can we delete a word from a Trie?

Deletion requires preserving shared prefixes.

1. Verify that the complete word exists.
2. Remove its end-of-word marker.
3. Traverse backwards through the path.
4. Remove nodes that have no children and do not represent another complete word.
5. Stop when a shared or required node is encountered.

For example:

```text
Stored Words = ["app", "apple"]

Delete "apple"

Remaining Word = "app"
```

The nodes representing `"app"` must remain.

### Q7. Why use DFS for wildcard matching?

A wildcard can represent multiple possible characters.

DFS allows us to explore these alternatives and return immediately when one complete matching path is found.

### Q8. Can wildcard matching be implemented using BFS?

Yes.

Maintain a queue containing possible TrieNodes and their corresponding pattern positions.

For a normal character, enqueue the matching child.

For a wildcard, enqueue all possible children.

DFS generally requires less auxiliary memory when the number of possible branches is large.

### Q9. Why pass an index instead of the remaining substring?

Passing an index avoids creating new strings during recursive calls.

This reduces unnecessary memory allocation and string-copying overhead.

### Q10. Why is `nonlocal` unnecessary in LC 211?

The nested DFS helper reads the search word without modifying it.

The current node and character index are passed as arguments.

Therefore, no enclosing variable needs to be reassigned.

### Q11. Why sort products before Trie insertion in LC 1268?

Sorting guarantees that every prefix node receives matching products in lexicographical order.

The first three products reaching that node are automatically the required suggestions.

### Q12. Can we solve LC 1268 without sorting products initially?

Yes.

Possible alternatives include:

- Maintain a sorted list of at most three products per TrieNode.
- Maintain a bounded ranking structure at each TrieNode.
- Perform lexicographically ordered DFS from each matching prefix.
- Store products in an ordered search structure.

These approaches introduce additional implementation or processing costs.

### Q13. Why is DFS unnecessary in the cached autocomplete approach?

The required suggestions are stored during insertion.

Every prefix node already contains its top three matching products.

Searching requires only following the prefix path and retrieving the stored suggestions.

### Q14. How would you design an autocomplete system based on popularity?

Each suggestion would have a frequency or popularity score.

Possible design:

1. Maintain a Trie for prefix searching.
2. Maintain frequency information for complete search terms.
3. Store the highest-ranked suggestions at each prefix node.
4. Update rankings when a word's frequency changes.
5. Break frequency ties using lexicographical order.

This combines:

```text
Trie + HashMap + Top K + Ranking
```

### Q15. How would you handle frequent product additions and deletions?

A static list containing only three cached products can become insufficient after deletions.

Possible solutions include:

- Maintain additional candidates at each prefix.
- Maintain ordered candidate sets.
- Recalculate affected prefix suggestions after updates.
- Periodically rebuild the search index.

### Q16. How can we retrieve all words beginning with a prefix?

1. Traverse the Trie until the prefix node is reached.
2. Perform DFS from that node.
3. Maintain the current character path.
4. Collect every path ending at a complete word.
5. Explore available child nodes recursively.

```python
def getWordsWithPrefix(self, prefix):
    curr = self.root

    for ch in prefix:
        if ch not in curr.children:
            return []

        curr = curr.children[ch]

    ans = []
    path = list(prefix)

    def dfs(node):
        if node.isEnd:
            ans.append("".join(path))

        for ch in sorted(node.children):
            path.append(ch)
            dfs(node.children[ch])
            path.pop()

    dfs(curr)
    return ans
```

This combines Trie searching, DFS and backtracking.

### Q17. What is a Binary Trie?

A Binary Trie stores binary representations of integers.

Each node has at most two children.

```text
0 → One branch
1 → Another branch
```

Binary Tries are commonly used for maximum XOR problems.

To maximize XOR, prefer the opposite bit whenever available.

```python
opposite = bit ^ 1
```

### Q18. What are the disadvantages of a Trie?

- Additional memory for child references.
- Potentially large numbers of nodes.
- More complex implementation than a HashSet.
- Wildcard queries may explore many branches.
- Cached rankings increase update complexity.

### Q19. What is the difference between Trie and BST?

| Property | Trie | BST |
|---|---|---|
| Primary organization | Character prefixes | Value ordering |
| Children | Alphabet-dependent | At most two |
| Search complexity | O(L) | O(h) node comparisons |
| Prefix searching | Naturally supported | Requires additional ordering logic |
| Main application | Strings and prefixes | Ordered data |
| Height depends on | Longest word | Tree structure |

---

## 13. Practice Tracker

### Core and Additional Problems Covered

- [x] [208. Implement Trie (Prefix Tree)](https://leetcode.com/problems/implement-trie-prefix-tree/) – Trie Fundamentals
- [x] [211. Design Add and Search Words Data Structure](https://leetcode.com/problems/design-add-and-search-words-data-structure/) – Trie + DFS
- [x] [1268. Search Suggestions System](https://leetcode.com/problems/search-suggestions-system/) – Trie + Sorting

### Alternative Approaches for Revision

- [ ] LC 208 – HashSet implementation.
- [ ] LC 208 – Common traversal helper.
- [ ] LC 208 – Fixed-size array implementation.
- [ ] LC 211 – Implement wildcard search independently.
- [ ] LC 211 – Hybrid iterative traversal and recursive wildcard search.
- [ ] LC 1268 – Sorting + Binary Search.
- [ ] LC 1268 – Sorting + Two Pointers.
- [ ] Implement prefix counting.
- [ ] Implement word deletion.
- [ ] Retrieve all words matching a given prefix.

### Advanced Revision Problems

| LC | Problem | Difficulty | Pattern | Priority |
|---|---|---|---|---|
| 212 | [Word Search II](https://leetcode.com/problems/word-search-ii/) | Hard | Trie + DFS + Backtracking | High |
| 642 | [Design Search Autocomplete System](https://leetcode.com/problems/design-search-autocomplete-system/) | Hard 🔒 | Trie + Frequency + Top K | High |
| 648 | [Replace Words](https://leetcode.com/problems/replace-words/) | Medium | Shortest Prefix Matching | Medium |
| 421 | [Maximum XOR of Two Numbers in an Array](https://leetcode.com/problems/maximum-xor-of-two-numbers-in-an-array/) | Medium | Binary Trie + Bit Manipulation | High |
| 677 | [Map Sum Pairs](https://leetcode.com/problems/map-sum-pairs/) | Medium | Trie + Prefix Aggregation | Medium |
| 1804 | [Implement Trie II](https://leetcode.com/problems/implement-trie-ii-prefix-tree/) | Medium 🔒 | Prefix Counting + Deletion | High |
| 720 | [Longest Word in Dictionary](https://leetcode.com/problems/longest-word-in-dictionary/) | Easy | Trie + DFS | Optional |
| 820 | [Short Encoding of Words](https://leetcode.com/problems/short-encoding-of-words/) | Medium | Reverse Trie | Medium |
| 1048 | [Longest String Chain](https://leetcode.com/problems/longest-string-chain/) | Medium | String Processing + DP | Related |
| 472 | [Concatenated Words](https://leetcode.com/problems/concatenated-words/) | Hard | Trie + DFS + DP | High |
| 745 | [Prefix and Suffix Search](https://leetcode.com/problems/prefix-and-suffix-search/) | Hard | Trie + Prefix/Suffix Indexing | High |

### Recommended Revision Order

| Stage | Problems | Focus |
|---|---|---|
| Fundamentals | 208 | Basic Trie implementation |
| Recursive Searching | 211 | Wildcard matching |
| Autocomplete | 1268 | Cached suggestions |
| Prefix Variations | 648, 677, 1804 | Prefix matching and aggregation |
| Backtracking | 212 | Matrix traversal with Trie |
| Ranking | 642 | Frequency-based autocomplete |
| Bit Manipulation | 421 | Binary Trie |
| Advanced | 472, 745 | Combined patterns |

---

## 14. Quick Revision Before Interviews

### LC 208 – Implement Trie

**How to explain the brute-force approach**

> I could maintain a HashSet containing all inserted words. This would allow efficient insertion and exact word lookup. However, prefix searching could require iterating through every stored word, which becomes expensive when we have many prefix queries.

**How to explain the optimal approach**

> I would use a Trie where every node contains a dictionary of child nodes and a Boolean flag indicating whether a complete word ends there. During insertion, I create missing nodes and reuse existing prefix paths. During search, I traverse the required characters and verify the end-of-word flag. For prefix searching, successfully traversing the complete prefix is sufficient.

**Complexity**

```text
Insert     → O(L)
Search     → O(L)
StartsWith → O(P)
Storage    → O(S)
```

---

### LC 211 – Design Add and Search Words Data Structure

**How to explain the brute-force approach**

> I could store all words in a list and compare each search pattern against every stored word of the same length. During comparison, a dot would match any character. In the worst case, this requires O(N × L) time per search.

**How to explain the optimal approach**

> I would use a Trie with recursive DFS. For a normal character, I follow its corresponding child. When I encounter a wildcard, I recursively explore all available children while advancing the pattern index. If any branch successfully matches the remaining pattern, I return True immediately. Once all characters are consumed, I check whether the current node represents a complete word.

**Complexity**

```text
Insertion       → O(L)
Normal Search   → O(L)
Wildcard Search → O(L × 26^D) upper bound
Recursion Stack → O(L)
```

---

### LC 1268 – Search Suggestions System

**How to explain the brute-force approach**

> I would initially sort all products lexicographically. For every character typed, I would build the current prefix and traverse the sorted products until I find three matches. This is straightforward, but repeatedly scanning the products makes it expensive for large catalogs.

**How to explain the Trie approach**

> I would sort all products before inserting them into a Trie. Each TrieNode would maintain a list of at most three matching products. Since insertion happens in sorted order, the first three products reaching each node are already the required suggestions. During search, I simply follow the prefix path and retrieve the cached suggestions. If a prefix is missing, every remaining prefix receives an empty list.

**Complexity**

```text
Sorting       → O(N × L × log N) worst case
Building Trie → O(S)
Searching     → O(M)
Trie Storage  → O(S)
```

**How to explain the two-pointer alternative**

> Since products are sorted, all products matching a prefix appear consecutively. I can maintain left and right boundaries and shrink the matching range as each character is typed. Both pointers move in only one direction, so the search takes O(N + M) time after sorting.

---

### Quick Comparison

| Problem | Main Observation | Important Condition |
|---|---|---|
| LC 208 | Reuse common prefixes | `ch not in curr.children` |
| LC 208 Search | Verify complete word | `return curr.isEnd` |
| LC 208 StartsWith | Verify path existence | `return True` |
| LC 211 | Explore multiple branches | `ch == "."` |
| LC 211 | Consume complete pattern | `index == len(word)` |
| LC 1268 | Cache first three products | `len(curr.suggestions) < 3` |
| LC 1268 | Handle missing prefixes | `curr and ch in curr.children` |

### Five Questions Before Solving Any Trie Problem

1. Does the problem require exact word searching or prefix searching?
2. What information should each TrieNode store?
3. Do I need to explore one child or multiple children?
4. Should information be calculated during insertion or during searching?
5. Can I terminate searching immediately when a character is missing?

### Additional Questions for Advanced Problems

- Are duplicate words allowed?
- Do we need to support deletion?
- Do we need to maintain insertion frequencies?
- Are suggestions alphabetical or popularity-based?
- Can a wildcard represent multiple characters?
- Is the dictionary static or frequently updated?
- Are there multiple search queries?
- Can repeated prefix calculations be cached?
- Can an iterative approach avoid recursion depth limitations?

---

## 15. Final Memory Tricks

### Trie Fundamentals

```text
Root            → Empty prefix.
Edge            → Character.
Node            → Prefix.
Children        → Possible next characters.
isEnd           → Complete word.
Suggestions     → Cached matching products.
```

### Insertion

```text
Start from Root.

Character Missing?
    → Create a new node.

Character Exists?
    → Reuse existing node.

Move to child.

After processing all characters:
    → Mark isEnd as True.
```

### Exact Search

```text
Missing Character → Return False.

All characters found:
    → Return isEnd.
```

### Prefix Search

```text
Missing Character → Return False.

All characters found:
    → Return True.
```

### Wildcard Search

```text
Normal Character:
    → Explore one child.

Wildcard:
    → Explore all possible children.

Any branch succeeds:
    → Return True.

All branches fail:
    → Return False.

End of pattern:
    → Return isEnd.
```

### Autocomplete

```text
Sort products first.

During insertion:
    → Create or reuse child.
    → Move to child.
    → Store complete product if suggestions < 3.

During searching:
    → Move to child.
    → Collect cached suggestions.

Missing prefix:
    → All remaining suggestions are empty.
```

### Important Differences Between All Three Problems

| Property | LC 208 | LC 211 | LC 1268 |
|---|---|---|---|
| Children Dictionary | Yes | Yes | Yes |
| End-of-Word Flag | Yes | Yes | No |
| Suggestions List | No | No | Yes |
| Sorting Required | No | No | Yes, for this approach |
| Recursive DFS | No | Yes | No |
| Wildcard Support | No | Yes | No |
| Prefix Matching | Yes | Internally | Yes |
| Multiple Branch Exploration | No | Yes | No |
| Shared Prefix Reuse | Yes | Yes | Yes |
| Main Output | Boolean | Boolean | List of Lists |

### Universal Trie Thinking

```text
1. Identify the required prefix operation.

2. Decide what each node should store.

3. Initialize the root.

4. Create missing children during insertion.

5. Reuse existing prefix paths.

6. Decide whether traversal requires one or multiple branches.

7. Determine the final return condition.

8. Consider caching frequently requested results.
```

### Complexity Memory Trick

```text
Insert Word          → O(Word Length)
Search Word          → O(Word Length)
Search Prefix        → O(Prefix Length)
Build Entire Trie    → O(Total Characters)
Wildcard Search      → O(L × 26^D) upper bound
Cached Suggestions   → O(Search Word Length)
```

### Pattern Connection

```text
LC 208:
    Trie + Dictionary
    → Store and search complete words.

LC 211:
    Trie + Dictionary + DFS
    → Explore wildcard matching paths.

LC 1268:
    Trie + Dictionary + Sorting + Caching
    → Retrieve alphabetical suggestions.

LC 212:
    Trie + DFS + Backtracking
    → Find multiple words in a matrix.

LC 642:
    Trie + Frequency + Top K
    → Design popularity-based autocomplete.

LC 421:
    Binary Trie + Bit Manipulation
    → Find maximum XOR.
```

> **The most important observation in Trie problems is that the underlying insertion and traversal logic remains almost identical. The main challenge is deciding what additional information each node should store and when that information should be updated.**

---

## Pattern Completion Summary

| Metric | Status |
|---|---|
| Pattern | 12 – Trie (Prefix Tree) |
| Problems Covered | 3/3 |
| Medium Problems | 3 |
| Trie Fundamentals | ✅ Completed |
| Dictionary-Based Implementation | ✅ Completed |
| Word Insertion | ✅ Completed |
| Exact Word Search | ✅ Completed |
| Prefix Search | ✅ Completed |
| Wildcard Matching | ✅ Covered |
| Recursive DFS + Trie | ✅ Covered |
| Autocomplete System | ✅ Completed |
| Cached Prefix Suggestions | ✅ Completed |
| Binary Search Alternative | 📝 Documented for Revision |
| Two-Pointer Alternative | 📝 Documented for Revision |
| Prefix Counting | 📝 Advanced Revision |
| Trie Deletion | 📝 Advanced Revision |
| Trie + Backtracking | 📝 Advanced Revision |
| Binary Trie | 📝 Advanced Revision |
| Pattern Status | ✅ Completed |

**Previous Pattern:** Pattern 11 – Binary Search Trees (BST)

**Next Pattern:** Pattern 13 – Graphs (BFS and DFS)
