# 227. Basic Calculator II

# Time Complexity: O(n), Space Complexity: O(n)
# The optimal approach is stack approach

class Solution(object):
    def calculate(self, s):
        stack = []
        num = 0
        sign = '+'

        for i, ch in enumerate(s):
            if ch.isdigit(): # check for digit in a string
                num = num * 10 + int(ch)

            if (not ch.isdigit() and ch != ' ') or i == len(s) - 1:

                if sign == '+':
                    stack.append(num) # direct append

                elif sign == '-':
                    stack.append(-num) # -ve value append

                elif sign == '*':
                    stack.append(stack.pop() * num)   # direct mul 
 
                elif sign == '/':
                    top = stack.pop()  # check condition for +ve and -ve number

                    if top < 0:
                        stack.append(-((-top) // num))
                    else:
                        stack.append(top // num)

                sign = ch
                num = 0

        return sum(stack)

# The core concept is to evaluate an arithmetic expression while maintaining operator precedence using a stack. We process the string from left to right, storing numbers for + and -, while immediately calculating * and / with the previous number in the stack. At the end, we simply sum all values in the stack to get the final result.