# 2. Add Two Numbers

# Time Complexity: O(max(m, n)), Space Complexity: O(max(m, n))
# The optimal approach is Math Simulation with a Dummy Node

class Solution:
    def addTwoNumbers(self, l1, l2):
        dummy = ListNode(0)
        curr = dummy
        carry = 0

        # Continue looping while there are nodes or a leftover carry
        while l1 or l2 or carry:
            x = l1.val if l1 else 0
            y = l2.val if l2 else 0

            # Calculate the sum and update the carry for the next decimal place
            total = x + y + carry
            carry = total // 10

            # Create the new digit node and attach it to the result list
            curr.next = ListNode(total % 10)
            curr = curr.next

            # Move pointers forward if the nodes exist
            if l1:
                l1 = l1.next
            if l2:
                l2 = l2.next

        return dummy.next

# The core concept is to simulate elementary school addition digit by digit, starting from the least significant digits at the heads of the lists. By utilizing a dummy node, you cleanly construct the result linked list while tracking a `carry` variable to handle sums greater than 9. The loop intelligently handles lists of different lengths and ensures any final remaining carry is appended as a new node at the very end.