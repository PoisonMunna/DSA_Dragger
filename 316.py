# 705: Design HashSet

# Optimal Approach: Direct Addressing
# Complexity: Time: (O(1)) average, Space: (O(N)), where N is the key range.

class MyHashSet:

    def __init__(self):
        self.set = [False] * 1000001

    def add(self, key):
        self.set[key] = True

    def remove(self, key):
        self.set[key] = False

    def contains(self, key):
        return self.set[key]

# Core Concept: A HashSet stores unique elements without duplicates. Here, a Boolean array is used where each index represents a key. True means the key exists, and False means it does not exist. This approach provides constant-time operations for the given key range.