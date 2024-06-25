"""
this is a project for some basic tools i make for myself. none are really ment to be functional
"""


class MyStack:
    """
    this should follow first in last out.
    functions
    push() add an object to the stack
    pop() return the last item put on the stack and remove it
    len() return the size of the stack
    clear() empty the stack
    """
    def __init__(self):
        self.stack = []

    def push(self, x):
        self.stack.append(x)

    def pop(self):
        return self.stack.pop()

    def clear(self):
        self.stack = []
        return self.stack

    def len(self):
        return len(self.stack)

    def look(self, x=0):
        temp = self.stack.reverse()
        return self.stack[x]

    def sort(self):
        self.stack.sort()
        self.stack.reverse()
        return self.stack




class MyQue:
    """
    should have a first in first out class
    push() add item to the end of the line
    pop() returns item at the front of the line
    clear() empties the que
    len() returns the size of the que
    """

    def __init__(self):
        self.que = []

    def push(self,x):
        self.que.append(x)

    def pop(self):
        # len = len(self.que)
        return self.que.pop(0)

    def clear(self):
        self.que = []

    def len(self):
        return len(self.que)

    def look(self, x=0):
        return self.que[x]
