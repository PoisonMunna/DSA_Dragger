# 92. Reverse Linked List II

# Time Complexity: O(n), Space Complexity: O(1)
# The optimal approach is Linked List

class Solution:
    def reverseBetween(self, head, left, right):
        dummy = ListNode(0)
        dummy.next = head

        prev = dummy

        # Move prev to node before left
        for _ in range(left - 1):
            prev = prev.next

        curr = prev.next

        # Reverse the sublist
        for _ in range(right - left):
            temp = curr.next
            curr.next = temp.next
            temp.next = prev.next
            prev.next = temp

        return dummy.next

# The core concept is to reverse only the portion of the linked list between positions left and right, while keeping the rest unchanged. Use a dummy node to handle cases where reversal starts at the head, then repeatedly move the next node to the front of the reversing section.