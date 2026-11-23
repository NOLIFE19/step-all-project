class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class SinglyLinkedList:
    def __init__(self):
        self.head = None
        self.tail = None
        self._size = 0

    def __len__(self):
        return self._size

    def __iter__(self):
        current = self.head
        while current is not None:
            yield current.data
            current = current.next

    def _node_at(self, index):
        
        current = self.head
        for _ in range(index):
            current = current.next
        return current

    def append(self, data):
        new_node = Node(data)

        if self.tail is None:
            self.head = new_node
        else:
            self.tail.next = new_node

        self.tail = new_node
        self._size += 1

    def insert_at(self, index, data):
        if not 0 <= index <= self._size:
            raise IndexError("ჩასმის ინდექსი საზღვრებს გარეთაა")

        if index == self._size:
            self.append(data)
            return

        new_node = Node(data)

        if index == 0:
            new_node.next = self.head
            self.head = new_node
        else:
            previous = self._node_at(index - 1)
            new_node.next = previous.next
            previous.next = new_node

        self._size += 1

    def delete_at(self, index):
        if not 0 <= index < self._size:
            raise IndexError("წაშლის ინდექსი საზღვრებს გარეთაა")

        if index == 0:
            removed = self.head
            self.head = removed.next

            if self.head is None:
                self.tail = None
        else:
            previous = self._node_at(index - 1)
            removed = previous.next
            previous.next = removed.next

            if removed is self.tail:
                self.tail = previous

        self._size -= 1
        return removed.data


class TextEditor:
    def __init__(self):
        self._lines = SinglyLinkedList()
        self._undo_stack = []
        self._redo_stack = []

    def add_line(self, text):
        self.insert_line(len(self._lines), text)

    def insert_line(self, index, text):
        self._lines.insert_at(index, text)
        self._undo_stack.append(("insert", index, text))
        self._redo_stack.clear()

    def delete_line(self, index):
        text = self._lines.delete_at(index)
        self._undo_stack.append(("delete", index, text))
        self._redo_stack.clear()

    def undo(self):
        if not self._undo_stack:
            return

        action = self._undo_stack.pop()
        operation, index, text = action

     
        if operation == "insert":
            self._lines.delete_at(index)
        else:
            self._lines.insert_at(index, text)

        self._redo_stack.append(action)

    def redo(self):
        if not self._redo_stack:
            return

        action = self._redo_stack.pop()
        operation, index, text = action

    
        if operation == "insert":
            self._lines.insert_at(index, text)
        else:
            self._lines.delete_at(index)

        self._undo_stack.append(action)

    def show(self):
        for number, text in enumerate(self._lines, start=1):
            print(f"{number}: {text}")


if __name__ == "__main__":
    ed = TextEditor()
    ed.add_line("A")
    ed.add_line("B")
    ed.add_line("C")
    ed.delete_line(1)  
    ed.undo()         
    ed.undo()    
    ed.redo()         
    ed.add_line("D") 
    ed.redo()          

    ed.show()
