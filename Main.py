"""
this is a project for some basic tools i make for myself. none are really ment to be functional fpr anyone other than me
Version 0.01
"""


class MyStack:
    """
    this should follow first in last out.
    functions
    push() add an object to the stack
    pop() return the last item put on the stack and remove it
    len() return the size of the stack
    clear() empty the stack
    look()
    sort() alphabetically sort the stack
    list() return a list of the content of the stack
    """
    def __init__(self):
        self.stack = []

    def push(self, x):
        """
        use this method to add data into the top of the stack. all data types are supported.
        this is the only way to enter data into the stack
        """
        self.stack.append(x)

    def pop(self):
        """
        this method removes an item from the top of the stack and returns it to the caller.
        """
        return self.stack.pop()

    def clear(self):
        """
        this method empties the stack and returns the empty stack to the caller
        """
        self.stack = []
        return self.stack

    def len(self):
        """
        this method returns to the caller the length of the stack
        """
        return len(self.stack)

    def look(self, x=0):
        """
        this method will show you an item on the stack. if there is no argument provided it will show the next item
        on the stack, otherwise the item in the position provided.
        """
        self.stack.reverse()
        return self.stack[x]

    def sort(self):
        """
        arrange the stack in alphabetical order. the stack MUST only contain strings
        """
        self.stack.sort()
        self.stack.reverse()
        return self.stack

    def list(self):
        """
        returns a list of the contents of the stack
        """
        temp = []
        for s in self.stack:
            temp.append(s)
        return temp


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

    def push(self, x):
        """
        use this method to add data into the back of the que. all data types are supported.
        this is the only way to enter data into the que
         """
        self.que.append(x)

    def pop(self):
        """
        this method removes an item from the front of the que and returns it to the caller.
        """
        return self.que.pop(0)

    def clear(self):
        """
        this method empties the que and returns it
        """
        self.que = []

    def len(self):
        """
        this method returns the length of the que
        """
        return len(self.que)

    def look(self, x=0):
        """
        this method will show you an item on the que. if there is no argument provided it will show the next item
        in the que, otherwise the item in the position provided.
        """
        return self.que[x]

    def sort(self):
        """
        arrange the stack in alphabetical order. the stack MUST only contain strings
        """
        self.que.sort()
        return self.que

    def list(self):
        """
        returns a list of the contents of the que
        """
        temp = []
        for s in self.que:
            temp.append(s)
        return temp
