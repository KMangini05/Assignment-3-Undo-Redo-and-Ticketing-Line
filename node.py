# Implement your Node class here
class Node:
    def __init__(self, value):
        self.value = value
        self.next = None



#DESIGN MEMO
#Why is a stack the right choice for undo/redo?
#A stack is the right choice for the undo/redo system because it follows the Last In, First Out principle. The stack will ensure that only the most recent changes are reversed first, which is how the undo/redo function is expected to work.

#Why is a queue better suited for the help desk?
#A queue is better suited for the help desk because a queue follows the First In, First Out principle. When a customer comes in first, they expect to be helped before the customers that came in after them. By using a queue, it is easier to make a "list" of who came in which helps in figuring out who need to be helped first/last.
#Queue's basically ensure that the customer at the front is always the one who will be served next. Whereas new arrivals are added to the back of the line and will be expected to wait.

#How do your implementations differ from Python's built-in lists?
#My impementation differs from Python's built-in lists because I am implementing nodes and pointers which build the stacks and queues. While Python already has built-in methods that are similar to those of a stack or queue, my use of these is shaped more towards the stack and queues making them more versatile.
#By using the different implementation, there is a more clear picture as to how the structures work, without relying on the built-in lists.