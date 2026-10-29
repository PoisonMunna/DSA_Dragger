# 767. Reorganize String

# The optimal approach is to use a Greedy Algorithm with a Max-Heap.
# Complexity: Time: O(N + U log U), Space: O(U)
# U = number of distinct characters

from collections import Counter
import heapq

class Solution:
    def reorganizeString(self, s):

        # Count the frequency of every character
        freq = Counter(s)

        n = len(s)

        # If one character occurs too frequently,
        # arranging all characters without adjacent
        # duplicates is impossible
        if max(freq.values()) > (n + 1) // 2:
            return ""

        # Store negative frequencies to simulate a max-heap
        # Each entry contains (-frequency, character)
        heap = [
            (-count, char)
            for char, count in freq.items()
        ]

        heapq.heapify(heap)

        result = []

        # Keep the previously used character outside the heap
        # for one iteration to prevent adjacent duplicates
        prev_count = 0
        prev_char = ""

        while heap:

            # Select the most frequent available character
            count, char = heapq.heappop(heap)

            # Append the selected character
            result.append(char)

            # Decrease its frequency.
            # Because count is negative, adding 1 moves it
            # closer to zero.
            count += 1

            # Reinsert the previously used character
            # only after selecting a different character
            if prev_count < 0:
                heapq.heappush(
                    heap,
                    (prev_count, prev_char)
                )

            # Save the current character for the next iteration
            prev_count = count
            prev_char = char

        # Convert the character list into a string
        return "".join(result)

# The core concept is Greedy + Max-Heap. Always select the most frequent available character to reduce the chance of leaving characters that cannot be placed. Temporarily hold the previously used character outside the heap to prevent adjacent duplicates. If a character occurs more than (n + 1) // 2 times, a valid arrangement is impossible.