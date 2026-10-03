# 147. Insertion Sort List

# Time Complexity: O(n^2), Space Complexity: O(1)
# The optimal approach is Insertion Sort with a Dummy Node

class Solution:
    def insertionSortList(self, head):
        # Create a dummy node that acts as the start of the newly sorted list
        dummy = ListNode(0)
        curr = head

        # Traverse the original unsorted list node by node
        while curr:
            # Start scanning from the dummy head for the correct insertion point
            prev = dummy

            # Move 'prev' forward until we find where 'curr' should be placed
            while prev.next and prev.next.val < curr.val:
                prev = prev.next

            # Save the next node in the original list before overwriting pointers
            nxt = curr.next

            # Insert the current node into its correct spot in the sorted portion
            curr.next = prev.next
            prev.next = curr

            # Advance to the next unsorted node
            curr = nxt

        # Return the actual head of the fully sorted list
        return dummy.next

# The core concept is to simulate the standard insertion sort algorithm by maintaining a continuously growing sorted list anchored by a dummy node. As you iterate through the original list, you extract one node at a time, scan the sorted portion from the very beginning to find its correct chronological position, and rewire the pointers to insert it. This step-by-step extraction and re-insertion completely sorts the list in-place without utilizing any additional data structures.