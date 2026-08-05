class two_stack:
    def __init__(self,capacity):
        self.data = [None] * capacity

        self.front_top = 0
        self.back_top = len(self.data) - 1

    def full(self):
        return self.front_top > self.back_top


    def front_push(self,value):
        if self.front_top > self.back_top:
            raise OverflowError('There is no more space')
        self.data[self.front_top] = value
        self.front_top += 1


    def back_push(self,value):
        if self.back_top < self.front_top:
            raise OverflowError('There is no more space')
        self.data[self.back_top] = value
        self.back_top -= 1


    def front_pop(self):
        if self.front_top == 0:
            raise IndexError('There is no more space')
        self.front_top -= 1
        value = self.data[self.front_top]
        self.data[self.front_top] = None

        return value

    def back_pop(self):
        if self.back_top == len(self.data) - 1:
            raise IndexError('There is no more space')
        self.back_top += 1
        value = self.data[self.back_top]
        self.data[self.back_top] = None

        return value

    def top_peek(self):
        if self.front_top == 0:
            raise IndexError("Front stack is empty")
        return self.data[self.front_top - 1]

    def back_peek(self):
        if self.back_top == len(self.data) - 1:
            raise IndexError("Back stack is empty")
        return self.data[self.back_top + 1]

