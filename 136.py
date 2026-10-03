# 61. Rotate List

# Time Complexity: O(n), Space Complexity: O(1)
# The optimal approach is Circular Linked List

class Solution:
    def rotateRight(self, head, k):
        # Handle edge cases where rotation isn't needed or list is too small
        if not head or not head.next or k == 0:
            return head

        # Traverse to find the total length and the original tail node
        length = 1
        tail = head
        while tail.next:
            tail = tail.next
            length += 1

        # Optimize k to avoid unnecessary full rotations
        k %= length
        if k == 0:
            return head

        # Connect the tail to the head to form a continuous circle
        tail.next = head

        # Calculate steps to the new tail and traverse to that node
        steps = length - k
        newTail = head
        for _ in range(steps - 1):
            newTail = newTail.next

        # The new head is the node immediately following the new tail
        newHead = newTail.next

        # Break the circular link to finalize the newly rotated list
        newTail.next = None

        return newHead

# The core concept is to temporarily turn the linked list into a continuous circle by connecting the original tail to the head. By calculating the effective rotations needed (k % length), you can easily locate the new tail's exact position without redundant loops. You then sever the circular link at that specific node and establish the very next node as your new head.