# 560. Subarray Sum Equals K

# Time Complexity: O(n), Space Complexity: O(n)
# The optimized approach is to use a prefix sum and a hash map to keep track of the count of each prefix sum.

class Solution:
    def subarraySum(self, nums, k):
        prefix = 0
        count = 0

        # prefix_sum : count
        mp = {0: 1} # Initialize with 0 to handle subarrays starting from index 0

        for num in nums:
            prefix += num

            if prefix - k in mp: # If the prefix sum minus k has been seen before, it means there exists a subarray that sums to k
                count += mp[prefix - k] # Update the count of subarrays that sum to k by adding the count of the prefix sum minus k

            mp[prefix] = mp.get(prefix, 0) + 1 # Store the count of the current prefix sum in the hash map 

        return count

# Core concept of this approach is to use a prefix sum and a hash map to keep track of the count of each prefix sum. We iterate through the array and update the prefix sum by adding the current number. If we encounter a prefix sum that minus k has been seen before, it means that there exists a subarray that sums to k. We update the count of subarrays that sum to k by adding the count of the prefix sum minus k. If we encounter a new prefix sum, we store its count in the hash map.

# sum=prefix[i]−prefix[j]