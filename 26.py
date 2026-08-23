# 525. Contiguous Array

# Time Complexity: O(n), Space Complexity: O(n)
# The optimum approach is to use a prefix sum and a hash map to keep track of the first occurrence of each prefix sum. 

class Solution(object):
    def findMaxLength(self, nums):
        prefix=0
        max_len=0
        
        # prefix_sum : first index
        first={0:-1} # Initialize with 0 to handle subarrays starting from index 0

        for i, num in enumerate(nums): # Update prefix sum: increment by 1 for 1 and decrement by 1 for 0
            prefix += 1 if num==1 else -1 # Take 0 string as -1 and 1 as +1 

            if prefix in first: # If the prefix sum has been seen before, it means the subarray between the first occurrence and the current index has equal number of 0s and 1s
                max_len = max(max_len, i-first[prefix]) # Update the maximum length if the current subarray is longer than the previous maximum
            else:
                first[prefix] = i # Store the first occurrence of the prefix sum in the hash map
        return max_len

# Core concept of this approach is to use a prefix sum and a hash map to keep track of the first occurrence of each prefix sum. We iterate through the array and update the prefix sum by incrementing it by 1 for each 1 and decrementing it by 1 for each 0. If we encounter a prefix sum that has been seen before, it means that the subarray between the first occurrence and the current index has an equal number of 0s and 1s. We update the maximum length if the current subarray is longer than the previous maximum. If we encounter a new prefix sum, we store its first occurrence in the hash map.
        