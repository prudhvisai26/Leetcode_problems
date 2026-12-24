"""
LC 380 - Insert Delete GetRandom O(1)
Pattern: Arrays and Hashing + Data Structure Design
Difficulty: Medium

BRUTE FORCE:

Approach 1 - Using only a List:
- Insert: Check whether the element exists before appending.
- Remove: Search for the element and remove it.
- GetRandom: Use random.choice().

Insert: O(N)
Remove: O(N)
GetRandom: O(1)

Approach 2 - Using only a HashSet:
- Insert and remove elements using set operations.
- Convert the set into a list to select a random element.

Insert: O(1) average
Remove: O(1) average
GetRandom: O(N)

OPTIMAL APPROACH:
- Maintain a list to support random access.
- Maintain a dictionary mapping each value to its list index.

INSERT:
- Check whether the value already exists in the dictionary.
- Store the current length of the list as its index.
- Append the value to the list.
- Return True.

REMOVE:
- Check whether the value exists in the dictionary.
- Retrieve its index and the last element of the list.
- Replace the element being removed with the last element.
- Update the dictionary index of the moved element.
- Pop the last element from the list.
- Delete the removed value from the dictionary.
- Return True.

GET RANDOM:
- Use random.choice() to select a random list element.
- Each element appears exactly once, ensuring equal probability.

DRY RUN:

Initially:
a = []
d = {}

insert(10) → True
a = [10]
d = {10: 0}

insert(20) → True
a = [10, 20]
d = {10: 0, 20: 1}

insert(30) → True
a = [10, 20, 30]
d = {10: 0, 20: 1, 30: 2}

insert(40) → True
a = [10, 20, 30, 40]
d = {10: 0, 20: 1, 30: 2, 40: 3}

insert(20) → False (Already exists)

remove(20):

Step 1: Find index and last element
index = 1
last_ele = 40

Step 2: Replace element at index 1
a = [10, 40, 30, 40]

Step 3: Update dictionary
d[40] = 1

Step 4: Pop last element
a = [10, 40, 30]

Step 5: Delete dictionary entry
d = {10: 0, 30: 2, 40: 1}

Return True

getRandom():
Returns 10, 40 or 30 with equal probability.

remove(30) → True (Removing the last element)
a = [10, 40]
d = {10: 0, 40: 1}

remove(50) → False (Does not exist)

KEY TAKEAWAYS:
- List provides O(1) random access.
- HashMap provides O(1) average lookup.
- Store value → index in the dictionary.
- Removing an arbitrary list element directly costs O(N).
- When order does not matter, replace with the last
  element and pop to achieve O(1) amortized list removal.
- Always update the moved element's dictionary index.
- Always pop the last element after replacement.
- The same logic works when removing the last element.
- A normal dictionary is sufficient.
- Use self to maintain state across method calls.
- random.choice() selects an element uniformly.

IMPORTANT INVARIANT:
For every valid index i:
self.d[self.a[i]] == i

TIME COMPLEXITY:
Insert    → O(1) average/amortized
Remove    → O(1) average/amortized
GetRandom → O(1) average

SPACE COMPLEXITY: O(N)
"""

import random


class RandomizedSet:

    def __init__(self):
        self.a = []
        self.d = {}  # Maps value to its index in the list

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

        # Replace the element with the last element
        self.a[index] = last_ele
        self.d[last_ele] = index

        # Remove the last element and dictionary entry
        self.a.pop()
        del self.d[val]

        return True

    def getRandom(self) -> int:
        return random.choice(self.a)