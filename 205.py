# 406. Queue Reconstruction by Height

# Optimal Approach: Sorting + Greedy + Insertion
# Complexity: Time: O(n²), Space: O(n)

class Solution:
    def reconstructQueue(self, people):
        # Sort by height descending, then k ascending
        people.sort(key=lambda x: (-x[0], x[1]))

        queue = []

        for person in people:
            # Insert person at their required position
            queue.insert(person[1], person)

        return queue

# Sort people by decreasing height and, for equal heights, increasing k value. Insert each person at index k in the queue. Since taller people are placed first, inserting shorter people later does not affect the relative positions of taller people.