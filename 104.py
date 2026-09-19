# 402. Remove K Digits

# Time Complexity: O(n), Space Complexity: O(n)
# The optimal approach is monotonic increasing stack approach + Greedy 

class Solution(object):
    def removeKdigits(self, num, k):
        stack = []  # Empty stack

        for digit in num:
            while k > 0 and stack and stack[-1] > digit: # if last stack element greater than current index element
                stack.pop()  # check till current element became greater than stack last element
                k -= 1

            stack.append(digit)

        while k > 0: # last element elimination
            stack.pop()
            k -= 1

        result = ''.join(stack).lstrip('0')  # final result 

        return result if result else '0'  

# The core concept is We want the smallest number, so whenever a smaller digit comes after a larger digit, remove the larger digit. Use a stack to efficiently remove these previous larger digits while k > 0. If k remains after traversal, remove digits from the end.