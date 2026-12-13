# 981: Time Based Key-Value Store

# Optimal Approach: HashMap + Binary Search
# Complexity: Time: O(1) for set, O(log N) for get,
# Space: O(N)

class TimeMap:

    def __init__(self):
        self.store = {}

    def set(self, key, value, timestamp):
        if key not in self.store:
            self.store[key] = []

        self.store[key].append((timestamp, value))

    def get(self, key, timestamp):
        if key not in self.store:
            return ""

        arr = self.store[key]
        left, right = 0, len(arr) - 1
        result = ""

        while left <= right:
            mid = (left + right) // 2

            if arr[mid][0] <= timestamp:
                result = arr[mid][1]
                left = mid + 1
            else:
                right = mid - 1

        return result

# Core Concept: A TimeMap stores multiple values for each key along with their timestamps. Binary Search finds the latest timestamp that is less than or equal to the requested timestamp. This makes searching efficient even when a key has many values.