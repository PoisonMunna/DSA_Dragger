# 430. Flatten a Multilevel Doubly Linked List

# Time Complexity: O(n), Space Complexity: O(1)
# The optimal approach is Iterative Pointer Manipulation

class Solution:
    def flatten(self, head):
        # Base case: if the list is empty, return None
        if not head:
            return head

        curr = head

        # Traverse the list node by node
        while curr:
            # Whenever a node has a child, we need to merge it into the main level
            if curr.child:
                child = curr.child
                nxt = curr.next

                # Find the tail node of this immediate child list
                tail = child
                while tail.next:
                    tail = tail.next

                # Connect the child list to the current node
                curr.next = child
                child.prev = curr
                
                # Nullify the child pointer as it's now part of the main list
                curr.child = None

                # Connect the tail of the child list back to the original next node
                tail.next = nxt
                if nxt:
                    nxt.prev = tail

            # Move to the next node (which will now include the newly inserted child nodes)
            curr = curr.next

        return head

# The core concept is to iteratively traverse the linked list and actively look for nodes that have a child pointer. When a child is discovered, you find the tail of that child's list and horizontally splice the entire child list between the current node and its original next node. Because the traversal continues sequentially, any deeply nested sub-levels within the newly inserted child nodes are automatically found and flattened in subsequent iterations.