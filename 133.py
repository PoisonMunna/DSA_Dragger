# 160. Intersection of Two Linked Lists

# Time Complexity: O(m + n), Space Complexity: O(1)
# The optimal approach is Two Pointers

class Solution:
    def getIntersectionNode(self, headA, headB):
        # Initialize two pointers at the heads of both lists
        a = headA
        b = headB

        # Loop until both pointers meet (at intersection or both hit None)
        while a != b:
            # Move to the next node, or jump to the other list's head if at the end
            a = a.next if a else headB
            b = b.next if b else headA

        # Return the intersection node, or None if they never intersect
        return a

# The core concept is to compensate for the difference in lengths of the two lists by having each pointer traverse both paths. By redirecting pointer 'a' to list B's head and vice versa when they reach the end, both pointers travel the exact same total distance. This perfectly aligns them so they reach the intersection node at the exact same step, or hit None simultaneously if there is no intersection.