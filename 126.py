# 19. Remove Nth Node From End of List

# Time Complexity: O(n), Space Complexity: O(1)
# The optimal approach is Linked List (fast and slow pointers)

class Solution:
    def removeNthFromEnd(self, head, n):

        # Create a dummy node before the head
        # This helps when we need to remove the first node
        dummy = ListNode(0, head)

        # Both pointers start from dummy
        slow = dummy
        fast = dummy

        # Move fast n + 1 steps ahead
        # This creates a gap of n nodes between slow and fast
        for _ in range(n + 1):
            fast = fast.next

        # Move both pointers together
        # When fast reaches None, slow will be
        # just before the node we need to remove
        while fast:
            slow = slow.next
            fast = fast.next

        # Skip the node after slow
        # This removes the nth node from the end
        slow.next = slow.next.next

        # Return the actual head
        # (dummy.next points to the original head)
        return dummy.next

# The core concept is the two-pointer technique. Keep fast and slow pointers with a gap of n nodes between them. When fast reaches the end, slow will be just before the node that needs to be removed. Then simply skip that node using slow.next = slow.next.next.