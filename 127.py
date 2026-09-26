# 19. Remove Nth Node From End of List

# Time Complexity: O(n), Space Complexity: O(1)
# The optimal approach is Linked List

class Solution:
    def swapPairs(self, head):

        # Dummy node helps handle swapping from the head
        dummy = ListNode(0)
        dummy.next = head

        # prev points to the node before the pair
        prev = dummy

        # Continue while there are at least 2 nodes to swap
        while prev.next and prev.next.next:

            # First and second nodes of the pair
            first = prev.next
            second = first.next

            # Swap the two nodes
            first.next = second.next
            second.next = first
            prev.next = second

            # Move prev to the end of the swapped pair
            prev = first

        # Return the new head
        return dummy.next

# The core concept is pointer manipulation in pairs. Take two adjacent nodes, change their next pointers to swap them, and then move to the next pair. A dummy node makes swapping the first pair easier and avoids special cases.