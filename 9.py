# 169. Majority Element

# Time complexity: O(n) Space complexity: O(1)
# The optimized approach is to use the Boyer-Moore Voting Algorithm. 
class Solution(object):
    def majorityElement(self, nums):
        candidate = None
        count = 0

        for num in nums:
            if count==0:
                candidate = num
            
            if num == candidate:
                count += 1
            else:
                count -= 1
        
        return candidate

# The core concept of this approach is to maintain a count of the current candidate for the majority element. If the count reaches zero, we select a new candidate. If the current element matches the candidate, we increment the count; otherwise, we decrement it. By the end of the iteration, the candidate will be the majority element since it appears more than n/2 times in the array.

# Boyer-Moore Voting Algorithm states that if we pair each occurrence of the majority element with a different element, the majority element will still remain unpaired at the end. Thus, it guarantees that the candidate found is indeed the majority element.

# Example:
# For nums = [3,3,2,3,4], Here in the first iteration, candidate is 3 and count is 1. In the second iteration, candidate is still 3 and count is 2. In the third iteration, candidate is still 3 and count is 1. In the fourth iteration, candidate is still 3 and count is 2. In the fifth iteration, candidate is still 3 and count is 1. At the end of the loop, candidate is 3 which is the majority element.