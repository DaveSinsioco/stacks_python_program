class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class Stack:
    def __init__(self):
        self.top = None

    def push(self, data):
        new_node = Node(data)
        if self.top:
            new_node.next = self.top
        self.top = new_node

    def pop(self):
        if self.top is None:
            return None
        else:
            popped_node = self.top
            self.top = self.top.next
            popped_node.next = None
            return popped_node.data

    def peek(self):
        if self.top:
            return self.top.data
        else:
            return None

    def print_stack(self):
        if self.top is None:
            print("Stack is empty")
        else:
            current = self.top
            print("Stack elements (top → bottom):")
            while current:
                print(current.data)
                current = current.next

    def infix_to_postfix(self, expression):
        precedence = {'+': 1, '-': 1, '*': 2, '/': 2, '^': 3}
        output = []
        op = Stack()

        for char in expression:
            if char.isalnum():
                output.append(char)
            elif char == '(':
                op.push(char)
            elif char == ')':
                while op.peek() != '(':
                    output.append(op.pop())
                op.pop()
            else:
                while (op.peek() is not None and op.peek() != '(' and
                    precedence[char] <= precedence[op.peek()]):
                    output.append(op.pop())
                op.push(char)
        while op.peek() is not None:
            output.append(op.pop())
        return ''.join(output)    
    
# run
if __name__ == "__main__":
        expr = input("Enter infix expression: ")
        stack = Stack()
        postfix = stack.infix_to_postfix(expr)
        print("Infix Expression: ", expr)
        print("Postfix Expression:", postfix)