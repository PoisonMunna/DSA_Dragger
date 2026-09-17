# 224. Basic Calculator

# Time Complexity: O(n), Space Complexity: O(n)
# The optimal approach is stack approach

class Solution:
    def calculate(self, s):
        stack = []
        result = 0
        num = 0
        sign = 1

        for ch in s:
            if ch.isdigit():
                num = num * 10 + int(ch)  # digit to number formation in string

            elif ch in "+-":
                result += sign * num  # result sign
                num = 0

                if ch == "+":  # if positive
                    sign = 1
                else:   # if negative
                    sign = -1

            elif ch == "(":  # append result and sign
                stack.append(result)
                stack.append(sign)

                # reset
                result = 0
                sign = 1

            elif ch == ")":   # pop result and sign
                result += sign * num  # new result 
                num = 0
                
                sign = stack.pop()
                prev_result = stack.pop()

                result = prev_result + sign * result  # result update

        return result + sign * num

# The core concept is use num to build multi-digit numbers and sign to remember whether the number is + or -. When ( appears, save the current result and sign on the stack. When ) appears, restore the previous result and apply the saved sign. So the pattern is: number → calculate → save on ( → restore on ).
