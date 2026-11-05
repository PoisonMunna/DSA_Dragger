# 763. Partition Labels

# Optimal Approach: Greedy + Hash Map (Last Occurrence)
# Complexity: Time: O(n), Space: O(1)

class Solution:
    def partitionLabels(self, s):
        # Store last occurrence of every character
        last = {char: i for i, char in enumerate(s)}

        result = []
        start = 0
        end = 0

        for i, char in enumerate(s):
            # Extend partition to include last occurrence
            end = max(end, last[char])

            # Current partition is complete
            if i == end:
                result.append(end - start + 1)
                start = i + 1

        return result

# First, store the last occurrence of every character in the string. Traverse the string and extend the current partition's ending index whenever a character appears whose last occurrence is farther ahead. When the current index reaches the partition's ending index, complete that partition.