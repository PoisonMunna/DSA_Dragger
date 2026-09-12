# 904. Fruit Into Baskets

# Time Complexity: O(n) , Space Complexity: O(1)
# The optimal approach is Sliding Window + Hashmap

class Solution(object):
    def totalFruit(self, fruits):
        left = 0
        count = {}
        ans = 0

        for right in range(len(fruits)):
            count[fruits[right]] = count.get(fruits[right], 0) + 1

            # More than 2 fruit types
            while len(count) > 2:
                count[fruits[left]] -= 1

                if count[fruits[left]] == 0: # If fruit count is 0 remove fruit
                    del count[fruits[left]]

                left += 1 # left window update

            # max value store in ans
            x=right - left + 1
            if ans<x:
                ans=x

        return ans
    
# The core concept is Sliding Window + HashMap. The `right` pointer expands the window, while the HashMap keeps track of the fruit types and their frequencies. If the window contains more than 2 distinct fruit types, move the `left` pointer forward until only 2 types remain. At each step, keep track of the maximum window length.
