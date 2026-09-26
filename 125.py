# 876. Middle of the Linked List

# Time Complexity: O(n), Space Complexity: O(1)
# The optimal approach is Linked List (fast and slow pointers)

class Solution:
    def midlleNode(self, head):
        slow = head
        fast = head

        # Floyd's Cycle Detection Algorithm
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        return slow

# The core concept is to find the middle node of a linked list using two pointers. The slow pointer moves one step at a time, while the fast pointer moves two steps at a time. When the fast pointer reaches the end, the slow pointer will be at the middle node. For an even-length list, it returns the second middle node.