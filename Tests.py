import unittest
from Main import *

"""
Version 0.06
"""


class MyStackTestCase(unittest.TestCase):
    def test_stack_size(self):
        stack = MyStack()
        count = 9000000
        while count > 0:
            stack.push(count)
            count -= 1
        self.assertEqual(stack.len(), 9000000, 'stack should be 9 mill in length')

    def test_clear(self):
        stack = MyStack()
        stack.push(1)
        stack.push(2)
        stack.clear()
        self.assertEqual(stack.len(), 0, 'the stack is not empty')

    def test_look(self):
        stack = MyStack()
        stack.push(1)
        stack.push(2)
        stack.push(3)
        stack.push(4)
        stack.push(5)
        stack.push(6)
        self.assertEqual(stack.look(), 6, 'answer should be 6')

    def test_look2(self):
        stack = MyStack()
        stack.push(1)
        stack.push(2)
        stack.push(3)
        stack.push(4)
        self.assertEqual(stack.look(3), 1, 'answer should be 1')

    def test_look3(self):
        stack = MyStack()
        stack.push(1)
        stack.push(2)
        stack.push(3)
        stack.push(4)
        stack.push(5)
        stack.push(6)
        self.assertEqual(stack.look(2), 4, 'answer should be 4')

    def test_peek(self):
        stack = MyStack()
        stack.push(1)
        stack.push(2)
        stack.push(3)
        stack.push(4)
        stack.push(5)
        stack.push(6)
        self.assertEqual(stack.peek(), 6, 'answer should be 6')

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

    def test_sort(self):
        stack = MyStack()
        stack.push('d')
        stack.push('b')
        stack.push('z')
        stack.push('a')
        stack.push('c')
        stack.sort()
        self.assertEqual(stack.pop(), 'a', 'should return b')

    def test_list(self):
        stack = MyStack()
        stack.push(1)
        stack.push(2)
        stack.push(3)
        stack.push(4)
        stack.push(5)
        self.assertEqual(stack.list(), [1, 2, 3, 4, 5], "should be [1,2,3,4,5]")

    def test_isempty(self):
        stack = MyStack()
        self.assertEqual(stack.isempty(), True, 'stack should be empty')

    def test_isempty2(self):
        stack = MyStack()
        stack.push(1)
        self.assertEqual(stack.isempty(), False, 'stack should not be empty')

    def test_clean(self):
        stack = MyStack()
        stack.push(1)
        stack.push(None)
        stack.push(2)
        stack.clean()
        self.assertEqual(stack.len(), 2, '"None" object should be removed')

    def test_clean2(self):
        stack = MyStack()
        stack.push(1)
        stack.push(None)
        stack.push(2)
        stack.clean()
        stack.pop()
        self.assertEqual(stack.pop(), 1, '"None" object should be removed')

    def test_filter(self):
        stack = MyStack()
        stack.push(1)
        stack.push(2)
        stack.filter(2)
        self.assertEqual(stack.pop(), 1, "2 should be removed")

    def test_filter2(self):
        stack = MyStack()
        stack.push(1)
        stack.push('this')
        stack.push(55)
        stack.push('thing')
        stack.push(55)
        stack.push(5)
        stack.filter(55)
        self.assertEqual(stack.list(), [1, 'this', 'thing', 5])


class MyQueTestCase(unittest.TestCase):
    def test_que_size(self):
        que = MyQue()
        count = 9000000
        while count > 0:
            que.push(count)
            count -= 1
        self.assertEqual(que.len(), 9000000, 'que should be 9 mill in length')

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

    def test_look(self):
        que = MyQue()
        que.push(1)
        que.push(2)
        que.push(3)

        self.assertEqual(que.look(), 1, 'should be 1')

    def test_look2(self):
        que = MyQue()
        que.push(1)
        que.push(2)
        que.push(3)

        self.assertEqual(que.look(2), 3, 'should be 3')

    def test_look3(self):
        que = MyQue()
        que.push(1)
        que.push(2)
        que.push(3)

        self.assertEqual(que.look(1), 2, 'should be 2')

    def test_letter_sort(self):
        que = MyQue()
        que.push("z")
        que.push("b")
        que.push("c")
        que.sort()
        self.assertEqual(que.look(), 'b', 'result should be b')

    def test_number_sort(self):
        que = MyQue()
        que.push(2)
        que.push(3)
        que.push(1)
        que.sort()
        self.assertEqual(que.look(), 1, 'result should be 1')

    def test_list(self):
        que = MyQue()
        que.push(1)
        que.push(2)
        que.push(3)
        que.push(4)
        que.push(5)
        self.assertEqual(que.list(), [1, 2, 3, 4, 5], "should be [1,2,3,4,5]")

    def test_isempty(self):
        que = MyQue()
        que.push(1)
        self.assertEqual(que.isempty(), False, "Que should not be empty")

    def test_isempty2(self):
        que = MyQue()
        self.assertEqual(que.isempty(), True, "que should be empty")

    def test_filter(self):
        que = MyQue()
        que.push(1)
        que.push(2)
        que.filter(2)
        self.assertEqual(que.pop(), 1, "2 should be removed")

    def test_filter2(self):
        que = MyQue()
        que.push(1)
        que.push('this')
        que.push(55)
        que.push('thing')
        que.push(55)
        que.push(5)
        que.filter(55)
        self.assertEqual(que.list(), [1, 'this', 'thing', 5])


if __name__ == '__main__':
    unittest.main()
