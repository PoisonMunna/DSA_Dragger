# 82. Remove Duplicates from Sorted List II

# Time Complexity: O(n), Space Complexity: O(1)
# The optimal approach is Two Pointers with a Dummy Node

class Solution:
    def deleteDuplicates(self, head):
        # Create a dummy node to handle cases where the head itself is a duplicate
        dummy = ListNode(0)
        dummy.next = head

        # 'prev' tracks the last known unique node; 'curr' scans the list
        prev = dummy
        curr = head

        while curr:
            # Check if the current node is the start of a duplicate sequence
            if curr.next and curr.val == curr.next.val:
                # Store the duplicate value to skip all its occurrences
                value = curr.val

                # Move 'curr' forward until we are past all nodes with this value
                while curr and curr.val == value:
                    curr = curr.next

                # Rewire the last unique node to point to the next potential unique node
                prev.next = curr

            else:
                # If it's a unique node, just advance both pointers
                prev = curr
                curr = curr.next

        # Return the actual head, bypassing the dummy node
        return dummy.next

# The core concept is to use a dummy node to seamlessly handle edge cases where the very first nodes in the list are duplicates that need to be removed. By anchoring a 'prev' pointer at the last known unique node and scanning forward with 'curr', you can identify blocks of identical values. Once a duplicate block is detected, you simply advance 'curr' past all of them and rewire 'prev.next' to completely bypass and sever the duplicate cluster from the list.