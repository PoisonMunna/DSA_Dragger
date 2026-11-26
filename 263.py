# 93. Restore IP Addresses

# Optimal Approach: Backtracking (DFS)
# Complexity: Time: O(1), Space: O(1)
# Since an IP address has exactly 4 segments,
# there are at most 3^4 = 81 possible partitions.

class Solution:
    def restoreIpAddresses(self, s):

        # Stores all valid IP addresses
        result = []

        # Recursive function to generate IP addresses
        def backtrack(index, path):

            # Base condition:
            # If 4 segments are created and all digits are used
            if len(path) == 4:
                if index == len(s):
                    result.append(".".join(path))
                return

            # Try segment lengths from 1 to 3
            for length in range(1, 4):

                # Check string boundary
                if index + length > len(s):
                    break

                # Extract current segment
                segment = s[index:index + length]

                # Reject leading zeros
                if len(segment) > 1 and segment[0] == "0":
                    continue

                # Reject values greater than 255
                if int(segment) > 255:
                    continue

                # Choose: Add current segment
                path.append(segment)

                # Explore: Process remaining digits
                backtrack(index + length, path)

                # Backtrack: Remove last segment
                path.pop()

        # Start recursion from index 0
        backtrack(0, [])

        # Return all valid IP addresses
        return result


# Core Concept: The core concept of this problem is Backtracking (Choose -> Explore -> Undo). We divide the given string into exactly 4 segments. Each segment must contain 1 to 3 digits, its value must be between 0 and 255, and it cannot have leading zeros. We recursively select valid segments and move to the next index. When 4 segments are created and all digits are used, we join them with dots and store the valid IP address. Using pop(), we backtrack and explore other possible partitions.