# 83. Remove Duplicates from Sorted List

# Time Complexity: O(n), Space Complexity: O(1)
# The optimal approach is Single Pointer Traversal

class Solution:
    def deleteDuplicates(self, head):
        # Start traversing from the head of the list
        curr = head

        # Loop until both the current node and the next node exist
        while curr and curr.next:
            # If the current value matches the next value, it is a duplicate
            if curr.val == curr.next.val:
                # Bypass the duplicate node by pointing to the one after it
                curr.next = curr.next.next
            else:
                # If the values are different, simply move forward
                curr = curr.next

        # Return the original head of the modified, duplicate-free list
        return head

# The core concept is to traverse the sorted linked list using a single pointer. Because the list is already sorted, any duplicate values are guaranteed to be directly adjacent to each other. Whenever the current node's value matches the next node's value, you simply rewire the current node's next pointer to completely skip the duplicate, continuing this process until all adjacent duplicates are removed.