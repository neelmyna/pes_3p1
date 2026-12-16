class Queue:
    def __init__(self, capacity = 0):
        self.que = []
        self.queue_capacity = capacity
        print('Empty Queue is created')

    def en_queue(self):
        if len(self.que) >= self.queue_capacity:
            print('Queue is full')
            return
        element = input('Enter the element to be inserted: ')
        self.que.insert(0, element)

    def de_queue(self):
        if len(self.que) == 0:
            print('Queue is empty')
            return
        print('Deleted element is ', self.que[-1])
        del self.que[-1]

    def list_elements(self):
        if len(self.que) == 0:
            print('Queue is empty')
            return
        print('Queue elements are', self.que[::-1])

    def first_element(self):
        if len(self.que) == 0:
            print('Queue is empty')
            return
        print('First element in Queue is ', self.que[-1])

    


        