# 706: Design HashMap

# Optimal Approach: Hashing + Separate Chaining
# Complexity: Time: O(1) average, Space: O(N)

class MyHashMap:

    def __init__(self):
        self.size = 1000
        self.buckets = [[] for _ in range(self.size)]

    def put(self, key, value):
        index = key % self.size

        for pair in self.buckets[index]:
            if pair[0] == key:
                pair[1] = value
                return

        self.buckets[index].append([key, value])

    def get(self, key):
        index = key % self.size

        for k, v in self.buckets[index]:
            if k == key:
                return v

        return -1

    def remove(self, key):
        index = key % self.size

        for pair in self.buckets[index]:
            if pair[0] == key:
                self.buckets[index].remove(pair)
                return

# Core Concept: A HashMap stores key-value pairs. A hash function converts each key into an array index using modulo. If multiple keys map to the same index, separate chaining stores them in a list. This allows efficient insertion, searching and deletion.