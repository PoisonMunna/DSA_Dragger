# 141. Linked List Cycle

# Time Complexity: O(n), Space Complexity: O(1)
# The optimal approach is Linked List (fast and slow pointers)

class Solution:
    def hasCycle(self, head):
        slow = head
        fast = head

        # Floyd's Cycle Detection Algorithm
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

            if slow == fast:
                return True

        return False

# The core concept is to detect whether a linked list contains a cycle using two pointers. The slow pointer moves one step at a time, while the fast pointer moves two steps at a time. If a cycle exists, both pointers will eventually meet at the same node; if the fast pointer reaches None, there is no cycle.