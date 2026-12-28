# ============================================================
# 622. Design Circular Queue
# Difficulty: Medium
# Pattern: Queue | Design | Circular Array | Modulo
# ============================================================


# ------------------------------------------------------------
# 1. BRUTE FORCE APPROACH
# ------------------------------------------------------------
#
# Intuition:
# Use a normal Python list to simulate FIFO behavior.
#
# Approach:
# 1. Initialize an empty list and store the maximum capacity.
# 2. Use append() to insert elements at the rear.
# 3. Use pop(0) to remove elements from the front.
# 4. Use index 0 and index -1 to retrieve front and rear.
# 5. Compare the current length with the capacity to
#    determine whether the queue is empty or full.
#
# Example:
#
# Queue = [1, 2, 3]
#
# deQueue() -> pop(0)
#
# Queue = [2, 3]
#
# Every remaining element shifts one position towards
# the beginning of the array.
#
# Time Complexity:
#
# enQueue()  -> O(1) amortized
# deQueue()  -> O(k)
# Front()    -> O(1)
# Rear()     -> O(1)
# isEmpty()  -> O(1)
# isFull()   -> O(1)
#
# Space Complexity: O(k)
#
# Where k is the maximum queue capacity.
#
# Bottleneck:
# Removing the first element using pop(0) requires
# shifting all remaining elements.
#
# Repeated front removals can become expensive.


# ------------------------------------------------------------
# 2. OPTIMAL APPROACH - FIXED-SIZE CIRCULAR ARRAY
# ------------------------------------------------------------
#
# Intuition:
# Instead of physically shifting elements after deletion,
# maintain pointers representing the logical front and
# the next available insertion position.
#
# Use modulo arithmetic to wrap around the array and
# reuse previously occupied positions.
#
# The queue maintains FIFO ordering even when its physical
# array order differs from its logical queue order.
#
# ------------------------------------------------------------
# STEP 1 - INITIALIZE VARIABLES
# ------------------------------------------------------------
#
# arr:
# Fixed-size array used to store queue elements.
#
# capacity:
# Maximum number of elements allowed in the queue.
#
# head:
# Points to the current front element when non-empty.
#
# tail:
# Points to the next insertion position.
#
# size:
# Stores the current number of elements in the queue.
#
# Initial State:
#
# head = 0
# tail = 0
# size = 0
# capacity = k
# arr = [0] * k
#
# ------------------------------------------------------------
# STEP 2 - ENQUEUE OPERATION
# ------------------------------------------------------------
#
# 1. Check whether the queue is full.
# 2. If full, return False.
# 3. Insert the value at the tail index.
# 4. Move tail circularly to the next position.
# 5. Increment size and return True.
#
# Important Formula:
#
# tail = (tail + 1) % capacity
#
# ------------------------------------------------------------
# STEP 3 - DEQUEUE OPERATION
# ------------------------------------------------------------
#
# 1. Check whether the queue is empty.
# 2. If empty, return False.
# 3. Move head circularly to the next position.
# 4. Decrement size.
# 5. Return True.
#
# Important Formula:
#
# head = (head + 1) % capacity
#
# ------------------------------------------------------------
# STEP 4 - FRONT OPERATION
# ------------------------------------------------------------
#
# If the queue is empty, return -1.
#
# Otherwise, return the element at the head index.
#
# Formula:
#
# Front = arr[head]
#
# ------------------------------------------------------------
# STEP 5 - REAR OPERATION
# ------------------------------------------------------------
#
# If the queue is empty, return -1.
#
# The tail pointer represents the next insertion position.
# Therefore, the last inserted element is one position
# before the tail.
#
# Formula:
#
# Rear Index = (tail - 1) % capacity
#
# Rear = arr[(tail - 1) % capacity]
#
# ------------------------------------------------------------
# STEP 6 - EMPTY AND FULL CONDITIONS
# ------------------------------------------------------------
#
# Empty Queue:
# size == 0
#
# Full Queue:
# size == capacity
#
# ------------------------------------------------------------
# IMPORTANT OBSERVATIONS
# ------------------------------------------------------------
#
# Why use a fixed-size array?
#
# - The maximum capacity is already known.
# - Every position can be reused.
# - No dynamic resizing is required.
# - Insertion and deletion take constant time.
#
#
# Why use modulo?
#
# Modulo allows pointers to wrap around when they reach
# the end of the array.
#
# Example:
#
# capacity = 3
#
# (0 + 1) % 3 = 1
# (1 + 1) % 3 = 2
# (2 + 1) % 3 = 0
#
# Circular movement:
#
# 0 -> 1 -> 2 -> 0 -> 1 -> 2 -> 0
#
#
# Why maintain a separate size variable?
#
# Both empty and full queues can have head == tail.
#
# Empty Queue:
#
# head = 0
# tail = 0
# size = 0
#
# Full Queue:
#
# head = 0
# tail = 0
# size = 3
#
# The size variable allows us to distinguish between
# these two states.
#
#
# Why don't we physically remove elements during deQueue?
#
# Example:
#
# arr = [1, 2, 3]
# head = 0
# tail = 0
# size = 3
#
# After deQueue():
#
# arr = [1, 2, 3]
# head = 1
# tail = 0
# size = 2
#
# Logical Queue = [2, 3]
#
# Although 1 still exists in the physical array, it is
# outside the logical queue.
#
# A future insertion can overwrite that position.
#
#
# Why does tail point to the next insertion position?
#
# We insert at the current tail position and immediately
# advance tail to prepare for the next insertion.
#
# Therefore:
#
# Next Insertion Index = tail
# Last Inserted Index  = (tail - 1) % capacity
#
#
# Why does self.arr[self.tail - 1] also work in Python?
#
# Python supports negative indexing.
#
# If tail = 0:
#
# arr[tail - 1] = arr[-1]
#
# This accesses the last element of the array.
#
# Using modulo makes the circular indexing explicit.
#
#
# Why can't we use len(arr) to determine the current size?
#
# The array is initialized with a fixed capacity.
#
# len(arr) always returns the maximum capacity,
# regardless of how many elements are logically present.
#
#
# Why can't we use zero to identify empty positions?
#
# Zero is a valid input value.
#
# We must rely on the size variable to determine
# whether the queue is empty.
#
#
# Important Invariant:
#
# tail = (head + size) % capacity
#
# This relationship remains valid after every enqueue
# and dequeue operation.
#
#
# Time Complexity:
#
# Initialization -> O(k)
# enQueue()      -> O(1)
# deQueue()      -> O(1)
# Front()        -> O(1)
# Rear()         -> O(1)
# isEmpty()      -> O(1)
# isFull()       -> O(1)
#
# Space Complexity: O(k)
#
# The fixed-size array stores k elements.
# All pointers and counters require constant space.


# ------------------------------------------------------------
# 3. DRY RUN
# ------------------------------------------------------------
#
# Input:
#
# capacity = 3
#
# Operations:
# enQueue(1), enQueue(2), enQueue(3), enQueue(4),
# Rear(), isFull(), deQueue(), enQueue(4),
# Front(), Rear()
#
# Initial:
#
# arr = [0, 0, 0]
# head = 0
# tail = 0
# size = 0
#
# --------------------------------------------------------------
# Operation  | Physical Array | Head | Tail | Size | Return
# --------------------------------------------------------------
# Initialize | [0, 0, 0]      |  0   |  0   |  0   | None
# enQueue(1) | [1, 0, 0]      |  0   |  1   |  1   | True
# enQueue(2) | [1, 2, 0]      |  0   |  2   |  2   | True
# enQueue(3) | [1, 2, 3]      |  0   |  0   |  3   | True
# enQueue(4) | [1, 2, 3]      |  0   |  0   |  3   | False
# Rear()     | [1, 2, 3]      |  0   |  0   |  3   | 3
# isFull()   | [1, 2, 3]      |  0   |  0   |  3   | True
# deQueue()  | [1, 2, 3]      |  1   |  0   |  2   | True
# enQueue(4) | [4, 2, 3]      |  1   |  1   |  3   | True
# Front()    | [4, 2, 3]      |  1   |  1   |  3   | 2
# Rear()     | [4, 2, 3]      |  1   |  1   |  3   | 4
# --------------------------------------------------------------
#
# Detailed Explanation:
#
# Operation 1 - enQueue(1)
#
# arr[0] = 1
# tail = (0 + 1) % 3 = 1
# size = 1
#
# Physical Array = [1, 0, 0]
# Logical Queue  = [1]
#
#
# Operation 2 - enQueue(2)
#
# arr[1] = 2
# tail = (1 + 1) % 3 = 2
# size = 2
#
# Physical Array = [1, 2, 0]
# Logical Queue  = [1, 2]
#
#
# Operation 3 - enQueue(3)
#
# arr[2] = 3
# tail = (2 + 1) % 3 = 0
# size = 3
#
# Physical Array = [1, 2, 3]
# Logical Queue  = [1, 2, 3]
#
# The tail wraps around to index 0.
#
#
# Operation 4 - enQueue(4)
#
# size == capacity
#
# Queue is full.
# Return False.
#
# Existing elements remain unchanged.
#
#
# Operation 5 - Rear()
#
# Rear Index = (tail - 1) % capacity
#            = (0 - 1) % 3
#            = 2
#
# Return arr[2] = 3
#
#
# Operation 6 - isFull()
#
# size = 3
# capacity = 3
#
# Return True
#
#
# Operation 7 - deQueue()
#
# head = (0 + 1) % 3 = 1
# size = 2
#
# Physical Array = [1, 2, 3]
# Logical Queue  = [2, 3]
#
# Index 0 is now available for reuse.
#
#
# Operation 8 - enQueue(4)
#
# arr[0] = 4
# tail = (0 + 1) % 3 = 1
# size = 3
#
# Physical Array = [4, 2, 3]
# Logical Queue  = [2, 3, 4]
#
#
# Operation 9 - Front()
#
# head = 1
#
# Return arr[1] = 2
#
#
# Operation 10 - Rear()
#
# Rear Index = (1 - 1) % 3 = 0
#
# Return arr[0] = 4
#
#
# Final State:
#
# Physical Array = [4, 2, 3]
# Logical Queue  = [2, 3, 4]
#
# Front = 2
# Rear = 4
# Head = 1
# Tail = 1
# Size = 3
#
# isEmpty() = False
# isFull() = True


# ------------------------------------------------------------
# 4. EDGE CASES
# ------------------------------------------------------------
#
# Empty Queue:
#
# Front()   -> -1
# Rear()    -> -1
# deQueue() -> False
# isEmpty() -> True
# isFull()  -> False
#
#
# Capacity of One:
#
# capacity = 1
#
# enQueue(5) -> True
# enQueue(6) -> False
# Front()    -> 5
# Rear()     -> 5
# isFull()   -> True
# deQueue()  -> True
# isEmpty()  -> True
#
#
# Inserting Zero:
#
# capacity = 3
#
# enQueue(0) -> True
# Front()    -> 0
# Rear()     -> 0
#
#
# Queue Becomes Full:
#
# capacity = 2
#
# enQueue(1) -> True
# enQueue(2) -> True
# enQueue(3) -> False
#
#
# Queue Becomes Empty Again:
#
# enQueue(1)
# enQueue(2)
# deQueue()
# deQueue()
#
# Front()   -> -1
# Rear()    -> -1
# isEmpty() -> True
#
#
# Circular Wraparound:
#
# capacity = 3
#
# enQueue(1)
# enQueue(2)
# enQueue(3)
# deQueue()
# deQueue()
# enQueue(4)
# enQueue(5)
#
# Physical Array = [4, 5, 3]
# Logical Queue  = [3, 4, 5]
#
# Front() -> 3
# Rear()  -> 5
#
#
# Duplicate Elements:
#
# enQueue(5)
# enQueue(5)
# enQueue(5)
#
# Front() -> 5
# Rear()  -> 5


# ------------------------------------------------------------
# 5. KEY TAKEAWAYS
# ------------------------------------------------------------
#
# Pattern Recognition:
# - First In First Out (FIFO).
# - Fixed-size buffer.
# - Reusing previously occupied positions.
# - Circular traversal.
# - Constant-time insertion and deletion.
# - Avoiding unnecessary element shifting.
#
# Important Formulas:
#
# Next Circular Index:
# (index + 1) % capacity
#
# Previous Circular Index:
# (index - 1 + capacity) % capacity
#
# Move Tail:
# tail = (tail + 1) % capacity
#
# Move Head:
# head = (head + 1) % capacity
#
# Front Element:
# arr[head]
#
# Rear Element:
# arr[(tail - 1) % capacity]
#
# Empty Condition:
# size == 0
#
# Full Condition:
# size == capacity
#
# Available Positions:
# capacity - size
#
# Calculate Tail Using Head and Size:
# tail = (head + size) % capacity
#
# Calculate Rear Using Head and Size:
# rear = (head + size - 1) % capacity
#
# Access the ith Logical Element:
# arr[(head + i) % capacity]
#
# ------------------------------------------------------------
# CONNECTION WITH PREVIOUS PROBLEMS
# ------------------------------------------------------------
#
# LC 503 - Next Greater Element II:
#
# Circular Index = i % n
#
# LC 622 - Design Circular Queue:
#
# Circular Pointer = (pointer + 1) % capacity
#
# Both problems use modulo to wrap around the array
# without physically duplicating or shifting elements.
#
# ------------------------------------------------------------
# COMMON MISTAKES
# ------------------------------------------------------------
#
# - Using pop(0), which takes O(k) time.
# - Forgetting modulo during pointer updates.
# - Confusing tail with the last inserted element.
# - Returning arr[tail] instead of the previous position.
# - Using head == tail alone to identify an empty queue.
# - Using len(arr) to calculate the current queue size.
# - Forgetting to increment size after insertion.
# - Forgetting to decrement size after deletion.
# - Modifying pointers when insertion or deletion fails.
# - Using zero as an indicator of an empty position.
# - Physically shifting elements after deletion.
#
# ------------------------------------------------------------
# MEMORY TRICKS
# ------------------------------------------------------------
#
# Stack -> Last In First Out
# Queue -> First In First Out
#
# Head -> Current Front Element
# Tail -> Next Insertion Position
# Size -> Number of Active Elements
#
# Enqueue -> Insert at Tail, Move Tail, Increase Size
# Dequeue -> Move Head, Decrease Size
#
# Front -> Head
# Rear  -> Tail - 1
#
# Circular Movement -> Modulo
#
# Empty -> Size Equals Zero
# Full  -> Size Equals Capacity


# ------------------------------------------------------------
# 6. OPTIMAL IMPLEMENTATION
# ------------------------------------------------------------

class MyCircularQueue:

    def __init__(self, k: int):
        self.capacity = k
        self.arr = [0] * k
        self.head = 0
        self.tail = 0
        self.size = 0

    def enQueue(self, value: int) -> bool:
        if self.isFull():
            return False

        self.arr[self.tail] = value

        # Move to the next circular insertion position.
        self.tail = (self.tail + 1) % self.capacity
        self.size += 1

        return True

    def deQueue(self) -> bool:
        if self.isEmpty():
            return False

        # Remove logically without shifting elements.
        self.head = (self.head + 1) % self.capacity
        self.size -= 1

        return True

    def Front(self) -> int:
        if self.isEmpty():
            return -1

        return self.arr[self.head]

    def Rear(self) -> int:
        if self.isEmpty():
            return -1

        # Tail points one position beyond the rear element.
        return self.arr[(self.tail - 1) % self.capacity]

    def isEmpty(self) -> bool:
        return self.size == 0

    def isFull(self) -> bool:
        return self.size == self.capacity