# 150. Evaluate Reverse Polish Notation

# Time Complexity: O(n) , Space Complexity: O(n)
# The optimal approach is Stack function

class Solution(object):
    def evalRPN(self, tokens):
        stack = []

        for token in tokens:
            if token not in "+-*/":
                stack.append(int(token))
            else:
                b = stack.pop()
                a = stack.pop()

                if token == "+":
                    stack.append(a + b)

                elif token == "-":
                    stack.append(a - b)

                elif token == "*":
                    stack.append(a * b)

                elif token == "/":
                    result = abs(a) // abs(b)

                    if (a < 0) != (b < 0):
                        result = -result

                    stack.append(result)

        return stack[-1]

# The core concept is Stack-based expression evaluation. In Reverse Polish Notation (RPN), the operator comes after its operands. So we use a stack: push every number, and whenever an operator appears, pop the last two numbers, perform the operation in the correct order (a operator b), and push the result back.