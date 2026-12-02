# LeetCode 677 – Map Sum Pairs

# Optimal Approach: Trie (Prefix Tree) + Hash Map
# Complexity: Time: O(L) for insert and sum, Space: O(N × L)

class TrieNode:
    def __init__(self):
        # Initialize the children dictionary
        self.children = {}

        # Store the sum of values passing through this node
        self.total = 0


class MapSum(object):

    def __init__(self):
        # Initialize the Trie root
        self.root = TrieNode()

        # Store previously inserted key-value pairs
        self.map = {}

    def insert(self, key, val):
        # Calculate the difference from the previous value
        diff = val - self.map.get(key, 0)

        # Update the key-value pair
        self.map[key] = val

        # Start traversal from the root
        node = self.root

        # Traverse each character of the key
        for char in key:

            # Create a new Trie node if it does not exist
            if char not in node.children:
                node.children[char] = TrieNode()

            # Move to the next node
            node = node.children[char]

            # Update the prefix sum using the difference
            node.total += diff

    def sum(self, prefix):
        # Start traversal from the root
        node = self.root

        # Traverse each character of the prefix
        for char in prefix:

            # Return 0 if the prefix does not exist
            if char not in node.children:
                return 0

            # Move to the next node
            node = node.children[char]

        # Return the total sum of keys with this prefix
        return node.total


# The core concept is to use a Trie (Prefix Tree) to store keys and maintain the sum of values associated with every prefix. First, initialize a Trie where each node stores its children and the total value of all keys passing through it. During insertion, calculate the difference between the new value and the previously stored value using a Hash Map. Add this difference to every node along the key's path. This prevents double-counting when an existing key is updated. During the sum operation, traverse the Trie using the given prefix. If the prefix exists, return the total stored at its final node; otherwise, return 0.