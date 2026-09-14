# 739. Daily Temperatures

# Time Complexity: O(n) , Space Complexity: O(n)
# The optimal approach is Stack function

class Solution(object):
    def dailyTemperatures(self, temperatures):
        stack = []  # to store index number
        answer = [0] * len(temperatures) # to store answer of each index 

        for i in range(len(temperatures)):
            while stack and temperatures[i] > temperatures[stack[-1]]:
                prev = stack.pop()
                answer[prev] = i - prev
            stack.append(i)
        return answer
    
# The core concept is use a monotonic decreasing stack. Instead of checking every future day, keep the indices of temperatures that are waiting for a warmer day.
# For every index i:
# If current temperature is warmer than the temperature at the stack's top:
# Pop that index.
# The answer for that day is i - previous_index.
# Keep doing this while the current temperature is warmer.
# Push the current index.