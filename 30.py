# 523. Continuous Subarray Sum

# Time Complexity: O(n), Space Complexity: O(min(n, k))
# The optimized approach is to use a prefix sum and a hash map .The key idea is to store the remainder of the prefix sum.

class Solution(object):
    def checkSubarraySum(self, nums, k):

        # PrefixSum : index
        reminder={0:-1}
        total=0

        for i,num in enumerate(nums):
            total+=num # Sum element in prefix
            r=total%k # Find reminder using modulus

            if r in reminder:
                if i-reminder[r]>=2: # Check length must equal or greater than 2
                    return True
            else:
                reminder[r]=i # mark new reminder with index in dictionary
        return False 

# The core concept is to use prefix sum, modulo, and a hash map. We keep calculating the running sum of the array and take its remainder when divided by k. If the same remainder appears again, it means the difference between those two prefix sums is divisible by k, so the elements between them form a subarray whose sum is divisible by k. We store the first index where each remainder occurs because this helps us get the longest possible subarray and check whether its length is at least 2.