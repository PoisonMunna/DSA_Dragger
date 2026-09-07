# 3. Longest Substring Without Repeating Characters

# Time Complexity: O(n) , Space Complexity: O(min(n,charset))
# The optimal approach is using Sliding Window + HashMap

class Solution(object):
    def lengthOfLongestSubstring(self, s):
        last_seen={} # hashmap
        left=0 # Starting window index
        ans=0 

        for right,ch in enumerate(s): # right is ending window index and ch is element value

            if ch in last_seen and last_seen[ch] >= left: # update ch if found
                left = last_seen[ch]+1

            last_seen[ch]=right # update ch value in hashmap

            ans=max(ans,right-left+1)  # max of value
        return ans

# The core concept is using a sliding window to maintain a substring with unique characters. Use a hashmap to store each charater last index, when a duplicate appear, move left just after its previous index.    