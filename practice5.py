class Node:
    def __init__(self, value):
        self.value = value
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    def push_front(self, value):
        new_node = Node(value)
        new_node.next = self.head
        self.head = new_node

    def print_all(self):
        current = self.head
        while current is not None:
            print(current.value, end=" -> ")
            current = current.next
        print("None")


#testing
chain = LinkedList()
chain.push_front("Meron")
chain.push_front("Bekele")
chain.push_front("Selam")
chain.push_front("Almaz")

chain.print_all()