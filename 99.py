# 71. Simplify Path

# Time Complexity: O(n), Space Complexity: O(n)
# The optimal approach is stack approach

class Solution(object):
    def simplifyPath(self, path):
        stack = []

        for part in path.split("/"):
            if part == "" or part == ".": # if . or emptyString found skip
                continue

            elif part == "..": # if .. found pop stack
                if stack:
                    stack.pop()

            else:   # either append
                stack.append(part)

        return "/" + "/".join(stack)  

# The core concept is to use a stack to keep track of valid directories while processing the path. Push normal directory names, ignore "." and empty parts, and use pop() for ".." to move back one directory. Finally, join the stack with / to form the simplified path.