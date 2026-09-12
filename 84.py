# 1004. Max Consecutive Ones III

# Time Complexity: O(n) , Space Complexity: O(1)
# The optimal approach is Longest subarray + at most k bad elements → Sliding Window.

class Solution(object):
    def longestOnes(self, nums, k):
        left=0
        ans=0
        zeros=0

        for right in range(len(nums)):

            # if zeros found 
            if nums[right] ==0:
                zeros+=1

            # till zeros count equals k
            while zeros>k:
                if nums[left]==0:
                    zeros-=1
                left+=1

            # max value store in ans
            x = right - left + 1
            if x>ans:
                ans=x

        return ans

# The core concept is Sliding Window. We maintain a window containing at most k zeros, treating zeros as the elements we are allowed to flip. Expand the window using right, and whenever the number of zeros becomes greater than k, move left forward until the window becomes valid again. At each valid window, calculate its length and keep the maximum.