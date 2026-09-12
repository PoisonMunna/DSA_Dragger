# 1208. Get Equal Substrings Within Budget

# Time Complexity: O(n) , Space Complexity: O(1)
# The optimal approach is Sliding Window 

class Solution(object):
    def equalSubstring(self, s, t, maxCost):
        left = 0
        cost = 0
        ans = 0

        for right in range(len(s)):
            cost += abs(ord(s[right]) - ord(t[right]))

            while cost > maxCost:
                cost -= abs(ord(s[left]) - ord(t[left]))
                left += 1

            # max value store in ans
            x=right - left + 1
            if x>ans:
                ans=x

        return ans

# The core concept is Variable-Size Sliding Window. We maintain a window [left ... right] and keep track of the total conversion cost between s and t. Move right → add the new character's conversion cost. If cost > maxCost → move left forward and subtract the removed character's cost.Keep the maximum valid window length.