class Stack:
    def __init__(self, capacity = 0):
        self.stk = []
        self.stack_capacity = capacity
        print('Empty Stack is created')

    def push(self):
        element = input('Enter the element to be pushed: ')
        self.stk.append(element)

    def pop(self):
        if len(self.stk) == 0:
            print('Stack is empty')
            return
        print('Popped element is ', self.stk.pop())

    def list_elements(self):
        if len(self.stk) == 0:
            print('Stack is empty')
            return
        print('Stack elements are', self.stk[::-1])

    def top_element(self):
        if len(self.stk) == 0:
            print('Stack is empty')
            return
        print('Top element is ', self.stk[-1])

    


        