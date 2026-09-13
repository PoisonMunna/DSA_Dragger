# 20. Valid Parentheses

# Time Complexity: O(n) , Space Complexity: O(n)
# The optimal approach is Stack

class Solution(object):
    def isValid(self, s):
        stack=[]

        # pairs
        pairs = {
            '(': ')',
            '{': '}',
            '[': ']'
        }

        # each character transversal
        for ch in s:
            if ch in pairs:
                # add pair in stack
                stack.append(pairs[ch])
            else:
                # founded pair remove
                if not stack or stack.pop() != ch:
                    return False
                    
        return len(stack) == 0

# The core concept is to use a stack to keep track of opening brackets. Whenever an opening bracket like (, {, or [ is found, we push it into the stack. When a closing bracket like ), }, or ] is found, we check the top element of the stack to make sure it is the corresponding opening bracket; if it matches, we pop it from the stack. If the stack is empty when a closing bracket appears or the top bracket does not match, the parentheses are invalid, so we return False. After processing the entire string, the stack must be empty for the parentheses to be valid, so we return True.

