#2390. Removing Stars From a String

# Time Complexity: O(n) , Space Complexity: O(n)
# The core concept is using stack

class Solution:
    def removeStars(self, s):
        stack = [] # empty stack

        for ch in s:
            if ch == '*':
                stack.pop() # if star found pop 
            else:
                stack.append(ch) # else append

        return ''.join(stack)

# The core concept is we process the string from left to right and store characters in a stack. Whenever we see a normal character, we add it to the stack. Whenever we see *, it means we need to remove the closest character to its left, so we simply pop() the last character from the stack. After processing the entire string, the characters remaining in the stack form the answer.