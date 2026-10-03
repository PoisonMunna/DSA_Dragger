# 148. Sort List

# Time Complexity: O(n log n), Space Complexity: O(log n)
# The optimal approach is Merge Sort (Divide and Conquer)

class Solution:
    def sortList(self, head):
        # Base case: if the list is empty or has only one node, it's already sorted
        if not head or not head.next:
            return head

        # Use fast and slow pointers to find the middle of the list
        slow = head
        fast = head.next

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        # Split the list into two independent halves
        mid = slow.next
        slow.next = None

        # Recursively sort both the left and right halves
        left = self.sortList(head)
        right = self.sortList(mid)

        # Merge the two sorted halves back together using a dummy node
        dummy = ListNode(0)
        curr = dummy

        while left and right:
            # Compare the nodes and attach the smaller one to the merged list
            if left.val < right.val:
                curr.next = left
                left = left.next
            else:
                curr.next = right
                right = right.next
            
            curr = curr.next

        # If any nodes are left in either half, append them to the end
        curr.next = left if left else right

        # Return the actual head of the sorted list
        return dummy.next

# The core concept is to apply the classic Divide and Conquer strategy of Merge Sort directly to a linked list. By utilizing the fast and slow pointer technique, you find the middle of the list and sever it into two independent halves. You recursively break these halves down into single nodes, and then systematically merge them back together in ascending order, achieving a highly efficient O(n log n) sorting time.