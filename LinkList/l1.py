class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
        
        

class LinkList:
    def __init__(self):
        self.head = None
        
    
    def append(self , data):
        new_node = Node(data)
        
        if self.head is None:
            self.head = new_node
            return
        last = self.head
        
        while last.next:
            last = last.next
        last.next = new_node
        
    def display(self):
        current = self.head
        
        while current:
            print(current.data , end=' -> ')
            current  = current.next
        print("None")
        
        
    
    
l1 = LinkList()
        
l1.append(34)
l1.append(37)
l1.append(32)

l1.display()