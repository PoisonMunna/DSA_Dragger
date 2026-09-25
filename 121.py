# 206. Reverse Linked List

# Time Complexity: O(n), Space Complexity: O(1)
# The optimal approach is Linked List

class Solution:
    def reverseList(self, head):
        prev = None
        curr = head

        while curr:
            next_node = curr.next # temporary store
            curr.next = prev 
            prev = curr
            curr = next_node

        return prev

# -------------------------------------------------------------------------------------------------------------------------------------------

class Solution:
    def reverseList(self, head):
        prev = None
        curr = head

        while curr:

            # Updates all three variables using their original values from before the assignment.
            curr.next, prev, curr = prev, curr, curr.next

        return prev

# The core concept is to reverse the direction of pointers in a linked list. We use two pointers, prev and curr, and a temporary variable next_node to save the next node before changing the link. We then point curr.next to prev and move both pointers forward until the list ends. Finally, prev becomes the new head of the reversed linked list.