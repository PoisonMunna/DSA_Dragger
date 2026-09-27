# 25. Reverse Nodes in k-Group

# Time Complexity: O(n), Space Complexity: O(1)
# The optimal approach is Linked List

class Solution:
    def reverseKGroup(self, head, k):
        dummy = ListNode(0)
        dummy.next = head
        prevGroup = dummy

        while True:
            # Find the kth node
            kth = prevGroup
            for _ in range(k):
                kth = kth.next
                if not kth:
                    return dummy.next

            groupNext = kth.next

            # Reverse the group
            prev = groupNext
            curr = prevGroup.next

            while curr != groupNext:
                temp = curr.next
                curr.next = prev
                prev = curr
                curr = temp

            # Connect previous group to reversed group
            temp = prevGroup.next
            prevGroup.next = kth
            prevGroup = temp

# The core concept is to reverse the linked list in groups of k nodes while keeping the remaining nodes unchanged if fewer than k nodes are left. First, check whether a complete group of k nodes exists, then reverse that group and connect it to the next group. The process continues until the list ends.