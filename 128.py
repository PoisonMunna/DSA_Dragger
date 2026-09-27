# 143. Reorder List

# Time Complexity: O(n), Space Complexity: O(1)
# The optimal approach is Linked List

class Solution:
    def reorderList(self, head):
        if not head or not head.next:
            return

        # 1. Find middle
        slow = fast = head

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        # 2. Reverse second half
        second = slow.next
        slow.next = None

        prev = None

        while second:
            temp = second.next
            second.next = prev
            prev = second
            second = temp

        second = prev

        # 3. Merge both halves
        first = head

        while second:
            temp1 = first.next
            temp2 = second.next

            first.next = second
            second.next = temp1

            first = temp1
            second = temp2

# The core concept (Reorder List) is to find the middle of the linked list using slow and fast pointers, then reverse the second half and finally merge the two halves alternately.

# Use 3 steps:
#  Find the middle using slow & fast pointers
#  Reverse the second half
#  Merge the two halves alternately