# 128. Longest Consecutive Sequence

# Time Complexity: O(n) , Space Complexity: O(n)
# The optimized approach is to use a set to store the numbers and then iterate through the set to find the longest consecutive sequence.

class Solution(object):
    def longestConsecutive(self, nums):
        num_set = set(nums) # Create a set from the input list to eliminate duplicates and allow for O(1) lookups
        longest=0

        for num in num_set:
            if num-1 not in num_set: # Check if the current number is the start of a sequence by checking if num-1 is not in the set
                current = num
                length = 1

                while current+1 in num_set: # Running loop to count the length of the consecutive sequence.
                    current+=1
                    length+=1
                longest=max(longest,length)
        return longest

# Core concept of this approach is to use a set to store the numbers and then iterate through the set to find the longest consecutive sequence. We check if the current number is the start of a sequence by checking if num-1 is not in the set. If it is the start, we then check for consecutive numbers by incrementing the current number and checking if current+1 is in the set. We keep track of the length of the current sequence and update the longest sequence found so far. This approach has a time complexity of O(n) since we are iterating through the set and a space complexity of O(n) since we are using a set to store the numbers.