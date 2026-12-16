class Stack:
    def __init__(self, capacity = 0):
        self.stk = []
        self.stack_capacity = capacity
        print('Empty Stack is created')

    def push(self):
        if len(self.stk) >= self.stack_capacity:
            print('Stack is full')
            return
        element = input('Enter the element to be pushed: ')
        self.stk.insert(0, element)

    def pop(self):
        if len(self.stk) == 0:
            print('Stack is empty')
            return
        print('Popped element is ', self.stk[0])
        del self.stk[0]

    def list_elements(self):
        if len(self.stk) == 0:
            print('Stack is empty')
            return
        print('Stack elements are', self.stk)

    def top_element(self):
        if len(self.stk) == 0:
            print('Stack is empty')
            return
        print('Top element is ', self.stk[0])

    


        