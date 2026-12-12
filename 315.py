# 146: LRU Cache

# Optimal Approach: Hash Map + Doubly Linked List
# Complexity: Time: (O(1)) for get and put, Space: (O(capacity))

class Node:
    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.prev = None
        self.next = None


class LRUCache:

    def __init__(self, capacity):

        self.capacity = capacity
        self.cache = {}

        # Dummy head and tail
        self.left = Node(0, 0)
        self.right = Node(0, 0)

        self.left.next = self.right
        self.right.prev = self.left

    # Remove node from linked list
    def remove(self, node):

        prev = node.prev
        nxt = node.next

        prev.next = nxt
        nxt.prev = prev

    # Insert node at most recent position
    def insert(self, node):

        prev = self.right.prev

        prev.next = node
        node.prev = prev

        node.next = self.right
        self.right.prev = node

    def get(self, key):

        if key not in self.cache:
            return -1

        node = self.cache[key]

        self.remove(node)
        self.insert(node)

        return node.value

    def put(self, key, value):

        if key in self.cache:
            self.remove(self.cache[key])

        node = Node(key, value)
        self.cache[key] = node
        self.insert(node)

        if len(self.cache) > self.capacity:

            lru = self.left.next
            self.remove(lru)

            del self.cache[lru.key]

# Core Concept: LRU (Least Recently Used) Cache removes the least recently accessed item when capacity is full. A Hash Map provides O(1) lookup, while a Doubly Linked List maintains usage order. Recently used nodes move to the end, and the least recently used node stays at the beginning.