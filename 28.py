# 974. Subarray Sums Divisible by K

# Time Complexity: O(n), Space Complexity: O(k)
# The optimized approach is to use a prefix sum and a hash map to keep track of the count of each prefix sum modulus of k

class Solution(object):
    def subarraysDivByK(self, nums, k):
        ans=0
        prefix=0

        # prefix[i]%k=prefix[j]%k
        mp={0:1} # Initialize with 0 to handle subarrays starting from index 0

        for num in nums:
            prefix+=num

            rem=prefix % k # Get the remainder of the prefix sum when divided by k

            if rem in mp: # If the remainder has been seen before, it means there exists a subarray that sums to a multiple of k
                ans+=mp[rem] # Update the count of subarrays that sum to a multiple of k by adding the count of the remainder
            
            mp[rem]=mp.get(rem,0)+1 # Store the count of the current remainder in the hash map
        
        return ans

#----------------------------------------------------------------------------------------------------------------------------------------------
class Solution:

    def subarraysDivByK(self, nums, k):

        count = [0] * k  # Store frequency of each prefix remainder
        count[0] = 1     # Handle subarrays starting from index 0

        prefix = 0
        ans = 0

        for num in nums:
            prefix = (prefix + num) % k  # Get current prefix remainder
            ans += count[prefix]         # Same remainder means divisible subarray
            count[prefix] += 1           # Store current remainder

        return ans

# The core concept of this approach is to use a Prefix Sum + Hash Map/Frequency Map using remainders. We calculate the prefix sum while traversing the array and take its remainder when divided by k. If two prefix sums have the same remainder, their difference (which represents the sum of the subarray between them) is divisible by k. Mathematically, if prefix[j] % k == prefix[i] % k, then (prefix[j] - prefix[i]) % k == 0. Therefore, we store how many times each remainder has appeared and add that frequency whenever the same remainder appears again.