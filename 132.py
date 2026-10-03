# 234. Palindrome Linked List

# Time Complexity: O(n), Space Complexity: O(1)
# The optimal approach is Fast & Slow Pointers with In-Place Reversal

class Solution:
    def isPalindrome(self, head):
        slow = fast = head

        # Find the middle of the linked list
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        # Reverse the second half of the list
        prev = None
        while slow:
            nxt = slow.next
            slow.next = prev
            prev = slow
            slow = nxt

        # Compare the first half and the reversed second half
        left = head
        right = prev
        while right:
            if left.val != right.val:
                return False
            left = left.next
            right = right.next

        return True

# The core concept is to locate the middle of the linked list using a slow and fast pointer, and then reverse the second half of the list in-place to avoid using extra memory. Once reversed, you use two pointers—one at the original head and one at the newly reversed tail—to compare values step-by-step moving inwards. If all the compared values match before the second half ends, the list is a valid palindrome.