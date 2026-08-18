# 287. Find the Duplicate Number

# Time Complexity: O(n), Space Complexity: O(1)
# The optimized approach is to use the Floyd's Tortoise and Hare (Cycle Detection) algorithm to find the duplicate number in the array.
class Solution(object):
    def findDuplicate(self, nums):
        slow=nums[0] # Initialize the slow pointer to the first element of the array
        fast=nums[0] # Initialize the fast pointer to the first element of the array

        while True:
            slow=nums[slow] # Move the slow pointer by one step (i.e., to the next element in the array)
            fast=nums[nums[fast]] # Move the fast pointer by two steps (i.e., to the element after the next element in the array)

            if slow==fast: # If both pointers meet, we can break the loop
                break
        
        slow=nums[0] # Reset the slow pointer to the first element of the array

        while slow!=fast:
            fast=nums[fast] # Move the fast pointer by one step (i.e., to the next element in the array) from the meeting point
            slow=nums[slow] # Move the slow pointer by one step (i.e., to the next element in the array) From the start of the array

        return fast # Also return slow would work here since both pointers meet at the duplicate number.

# The core concept of this approach is to use two pointers (slow and fast) to traverse the array. The slow pointer moves one step at a time, while the fast pointer moves two steps at a time. If there is a duplicate number in the array, the two pointers will eventually meet at some point within the cycle formed by the duplicate number. After finding the meeting point, we reset one of the pointers to the start of the array and move both pointers one step at a time until they meet again. The meeting point will be the duplicate number in the array. This approach has a time complexity of O(n) and a space complexity of O(1).

# Floyd's Tortoise and Hare algorithm is a cycle detection algorithm that uses two pointers to traverse a linked list or an array. The slow pointer moves one step at a time, while the fast pointer moves two steps at a time. If there is a cycle in the linked list or array, the two pointers will eventually meet at some point within the cycle. This algorithm can be used to detect cycles in linked lists or arrays and can also be used to find the starting point of the cycle.

# Note : If their is cycle both pointer will meet at some point in the cycle. 
# Note : Also the distance from the start of the array to the start of the cycle is equal to the distance from the meeting point to the start of the cycle.  