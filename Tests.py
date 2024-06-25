import unittest
from Main import *


class MyStackTestCase(unittest.TestCase):
    def test_clear(self):
        stack = MyStack()
        stack.push(1)
        stack.push(2)
        stack.clear()
        self.assertEqual(stack.len(), 0, 'the stack is not empty')  # add assertion here

    def test_push_pop(self):
        stack = MyStack()
        stack.push(5)
        stack.push(True)
        stack.push("this is a test, this is only a test")
        self.assertEqual(stack.pop(), "this is a test, this is only a test")

    def test_len(self):
        stack = MyStack()
        stack.push(4)
        stack.push(4)
        stack.pop()
        stack.push(4)
        stack.push(4)
        stack.pop()
        stack.push(4)
        stack.push(4)
        self.assertEqual(stack.len(), 4, 'stack size should be 4')

class MyQueTestCase(unittest.TestCase):
    def test_push_pop(self):
        que = MyQue()

        que.push(1)
        que.push(2)
        que.push(3)
        que.push(4)
        self.assertEqual(que.pop(), 1)

    def test_len(self):
        que = MyQue()
        que.push(1)
        que.push(2)
        que.push(3)
        self.assertEqual(que.len(), 3, 'que should have 3 items')

    def test_clear(self):
        que = MyQue()

        que.push(1)
        que.push(2)
        que.push(3)
        que.push(4)
        que.clear()
        self.assertEqual(que.len(), 0, 'que should be empty')


if __name__ == '__main__':
    unittest.main()
