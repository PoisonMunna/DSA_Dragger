# 86. Partition List

# Time Complexity: O(n), Space Complexity: O(1)
# The optimal approach is Two Dummy Nodes (Two Pointers)

class Solution:
    def partition(self, head, x):
        # Create dummy heads to start the two separate lists
        lessDummy = ListNode(0)
        greaterDummy = ListNode(0)

        # Pointers to build and track the tails of the two lists
        less = lessDummy
        greater = greaterDummy

        # Traverse the original list node by node
        while head:
            # Route the node to the 'less' list if it's smaller than x
            if head.val < x:
                less.next = head
                less = less.next
            # Route to the 'greater' list if it's equal to or larger than x
            else:
                greater.next = head
                greater = greater.next

            # Move to the next node in the original list
            head = head.next

        # Terminate the 'greater' list to prevent cycles (infinite loops)
        greater.next = None
        
        # Connect the end of the 'less' list to the start of the 'greater' list
        less.next = greaterDummy.next

        # Return the actual head of the newly partitioned combined list
        return lessDummy.next

# The core concept is to construct two separate linked lists using dummy nodes: one for elements strictly less than x, and another for elements greater than or equal to x. As you traverse the original list, you simply append each node to its respective list, which naturally preserves the original relative order of the elements. Finally, you connect the two lists together and explicitly set the new tail's next pointer to None to prevent any cyclical links.