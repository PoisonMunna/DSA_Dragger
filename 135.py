# 23. Merge k Sorted Lists

# Time Complexity: O(N log k), Space Complexity: O(k) 
# The optimal approach is Min-Heap (Priority Queue)

import heapq

class Solution:
    def mergeKLists(self, lists):
        heap = []

        # Push the head node of each linked list into the min-heap
        # We use 'i' (index) as a tie-breaker so Python doesn't compare ListNode objects
        for i, node in enumerate(lists):
            if node:
                heapq.heappush(heap, (node.val, i, node))

        dummy = ListNode(0)
        curr = dummy

        # Repeatedly extract the smallest node and push its next node
        while heap:
            val, i, node = heapq.heappop(heap)

            # Attach the smallest node to our merged list
            curr.next = node
            curr = curr.next

            # If the extracted node has a next node, add it to the heap
            if node.next:
                heapq.heappush(
                    heap,
                    (node.next.val, i, node.next)
                )

        return dummy.next

# The core concept is to use a Min-Heap to efficiently track and retrieve the smallest current node across all k linked lists. By initially pushing the head of every list into the heap, you can repeatedly pop the absolute smallest node to build your final merged list. Whenever a node is popped, its immediate next node is pushed back into the heap, ensuring continuous, highly efficient sorting until every single node is processed.