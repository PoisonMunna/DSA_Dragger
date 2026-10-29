# 621. Task Scheduler

# The optimal approach is to use Greedy and a Mathematical Formula.
# Complexity: Time: O(N), Space: O(1) for 26 uppercase English letters

from collections import Counter

class Solution:
    def leastInterval(self, tasks, n):

        # Count the occurrences of every task
        freq = Counter(tasks)

        # Find the maximum frequency among all tasks
        max_freq = max(freq.values())

        # Count how many different tasks share that frequency
        max_count = sum(
            count == max_freq
            for count in freq.values()
        )

        # Calculate the minimum intervals required
        # based on the most frequent task(s)
        intervals = (
            (max_freq - 1) * (n + 1) + max_count
        )

        # If there are enough tasks to fill all cooldown gaps,
        # no idle time is required.
        # Otherwise, use the calculated intervals.
        return max(len(tasks), intervals)

# The core concept is Greedy + Mathematical Formula. Find the maximum task frequency and count how many task types share that frequency. Use (max_freq - 1) * (n + 1) + max_count to calculate the minimum intervals required by the most frequent tasks. The final answer is the maximum of this value and the total number of tasks.