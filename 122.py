# 21. Merge Two Sorted List

# Time Complexity: O(n), Space Complexity: O(1)
# The optimal approach is Linked List

class Solution:
    def mergeTwoLists(self, list1, list2):
        dummy = ListNode(0)  # Temporary starting node
        curr = dummy   # Pointer to build the list

        while list1 and list2:
            if list1.val <= list2.val:
                curr.next = list1
                list1 = list1.next
            else:
                curr.next = list2
                list2 = list2.next

            curr = curr.next

        curr.next = list1 or list2

        return dummy.next  # Return actual head

# The core concept is to merge two sorted linked lists into one sorted linked list. We compare the values of the current nodes of both lists and attach the smaller node to the merged list. A dummy node is used as a temporary starting point to simplify list construction, while curr tracks the last node. After one list ends, we attach the remaining nodes of the other list and return dummy.next as the merged list's head.