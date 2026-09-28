# 138. Copy List with Random Pointer

# Time Complexity: O(n), Space Complexity: O(n)
# The optimal approach is Linked List

class Solution:
    def copyRandomList(self, head):
        if not head:
            return None

        # Original node -> copied node
        mp = {}

        curr = head
        while curr:
            mp[curr] = Node(curr.val)
            curr = curr.next

        # Connect next and random
        curr = head
        while curr:
            mp[curr].next = mp.get(curr.next)
            mp[curr].random = mp.get(curr.random)
            curr = curr.next

        return mp[head]

# The core concept is to create a deep copy of each node while preserving both next and random relationships. Use a hash map to store the mapping between each original node and its copied node, then make a second pass to connect the copied nodes correctly.