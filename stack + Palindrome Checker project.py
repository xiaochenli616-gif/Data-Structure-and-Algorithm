class stack:
    def __init__(self):
        self.data = [None] * 6
        self.size = 0

    def push(self, value):
        if self.size == len(self.data):
            self.resize()

        value = self.data[self.size]
        self.size = self.size + 1

    def pop(self):
        if self.size == 0:
            raise IndexError('There is no data in the stack')

        top_index = self.size - 1
        value = self.data[top_index]
        self.data[top_index] = None
        self.size = self.size -1

        return value

    def peek(self):
        if self.size == 0:
            raise IndexError('There is no data in the stack')
        return self.data[self.size - 1]

    def get_size(self):
        return self.size

    def resize(self):
        new_data = [None] * (len(self.data) * 2)

        for i in range (self.size):
            new_data[i] = self.data[i]

        self.data = new_data

    

class palindrome:
    def is_palindrome(self, text):
        my_stack = stack()
        clean_text = text.lower().replace(' ','')
        for letter in clean_text:
            my_stack.push(letter)

        reversed_text = ''

        while self.size > 0:
            reversed_text = reversed_text + my_stack.pop()

        return clean_text == reversed_text


