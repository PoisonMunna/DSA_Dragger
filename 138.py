# 328. Odd Even Linked List

# Time Complexity: O(n), Space Complexity: O(1)
# The optimal approach is Two Pointers

class Solution:
    def oddEvenList(self, head):
        # Handle edge cases: empty list or list with only one node
        if not head or not head.next:
            return head

        # Initialize pointers for the odd and even chains
        odd = head
        even = head.next
        
        # Save the head of the even list so we can attach it at the end
        evenHead = even

        # Traverse the list, rewiring the pointers to skip alternate nodes
        while even and even.next:
            # Link the current odd node to the next odd node and move forward
            odd.next = even.next
            odd = odd.next

            # Link the current even node to the next even node and move forward
            even.next = odd.next
            even = even.next

        # Connect the tail of the odd list to the head of the even list
        odd.next = evenHead

        # Return the original head, which now leads the newly grouped list
        return head

# The core concept is to maintain two separate pointers to group odd-indexed and even-indexed nodes in-place. By traversing the list and consistently jumping each pointer to the next alternate node, you effectively weave the single list into two independent chains. Once the traversal is complete, you simply attach the head of the newly formed even chain to the tail of the odd chain to finalize the list.