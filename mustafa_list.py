class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None

    def display(self):
        current = self.head
        while current:
            print(current.data, end=" -> ")
            current = current.next
        print("None")

    def add_beginning(self, data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node

    def add_end(self, data):
        new_node = Node(data)
        if not self.head:
            self.head = new_node
            return
        current = self.head
        while current.next:
            current = current.next
        current.next = new_node

    def remove_beginning(self):
        if not self.head:
            return None
        data = self.head.data
        self.head = self.head.next
        return data

    def remove_at_end(self):
        if not self.head:
            return None
        if not self.head.next:
            data = self.head.data
            self.head = None
            return data
        current = self.head
        while current.next.next:
            current = current.next
        data = current.next.data
        current.next = None
        return data

    def remove_at(self, data):
        if not self.head:
            return None
        if self.head.data == data:
            self.head = self.head.next
            return data
        current = self.head
        while current.next:
            if current.next.data == data:
                current.next = current.next.next
                return data
            current = current.next
        return None

ll = LinkedList()
ll.add_end(10)
ll.add_end(20)
ll.add_end(30)
ll.display()

print("Removed (beginning):", ll.remove_beginning())
ll.display()

print("Removed (end):", ll.remove_at_end())
ll.display()

print("Removed (specific 20):", ll.remove_at(20))
ll.display()
