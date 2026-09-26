# 142. Linked List Cycle II

# Time Complexity: O(n), Space Complexity: O(1)
# The optimal approach is Linked List (fast and slow pointers)

class Solution:
    def detectCycle(self, head):
        slow = head
        fast = head

        # Floyd's Cycle Detection Algorithm
        # Step 1: Detect cycle
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

            if slow == fast:
                break
        else:
            return None

        # Step 2: Find cycle starting node
        slow = head

        while slow != fast:
            slow = slow.next
            fast = fast.next

        return slow

# The core concept is to find the starting node of a cycle using Floyd's Cycle Detection Algorithm. First, slow moves one step and fast moves two steps until they meet, confirming a cycle. Then, reset slow to the head and move both pointers one step at a time; the node where they meet again is the cycle's starting point. If no cycle exists, return None.