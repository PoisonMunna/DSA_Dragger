# 155. Min Stack

# Time Complexity: O(1) , Space Complexity: O(1)
# The optimal approach is Stack function

class MinStack(object):

    def __init__(self):
        self.stack=[]
        self.minStack=[]

    def push(self, value):
        self.stack.append(value)

        if not self.minStack:
            self.minStack.append(value)
        else:
            self.minStack.append(min(value, self.minStack[-1]))
        

    def pop(self):
        self.stack.pop()
        self.minStack.pop()
        

    def top(self):
        return self.stack[-1]
        

    def getMin(self):
        return self.minStack[-1]

