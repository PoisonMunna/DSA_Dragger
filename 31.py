# 454. 4Sum II

# Time Complexity: O(n²), Space Complexity: O(n²)
# The optimal approach is Hash Map + Pair Sums.

class Solution(object):
    def fourSumCount(self, nums1, nums2, nums3, nums4):
        count={}
        for a in nums1:
            for b in nums2:
                total = a+b # Pair sum of first two nums.
                count[total]=count.get(total,0)+1 # Store pair sum in hashmap (pair sum : count)
        
        ans = 0
        for c in nums3:
            for d in nums4:
                total = d+c # Pair sum of another two nums.
                ans+=count.get(-total,0) # check -ve of pair sum in hashmap
                
        return ans

# The core concept is to divide the four arrays into two groups: A + B and C + D. First, calculate every possible sum of elements from A and B, and store how many times each sum occurs in a dictionary. Then calculate every sum from C and D. For each C + D sum, we need A + B = -(C + D) so that all four numbers add up to zero. If that complementary sum exists in the dictionary, we add its frequency to the answer.