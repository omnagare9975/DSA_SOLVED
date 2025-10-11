class Node:
    def __init__(self , data):
        self.data = data
        self.next = None
        self.prev = None
        
        

class LinkList:
    def __init__(self):
        self.head = None
        
    def insert_at_beginning(self, data):
        new_node = Node(data)
        new_node.next = self.head
        if self.head:
            self.head.prev = new_node
        
        self.head = new_node
        
    def insert_at_random(self , pos ,data):
        new_node = Node(data)
        current = self.head
        count = 0
        while current != None and count < pos - 1:
            current = current.next
            count +=1
        new_node.prev = current.prev
        current.prev.next = new_node
        new_node.next = current
        current.prev = new_node
        
    def insert_at_end(self, data):
        new_node = Node(data)
        current = self.head
        while current.next != None:
            current = current.next
        current.next = new_node
        new_node.prev = current
        
        
        
    def delete_fist_node(self):
        temp = self.head
        temp.next.prev = None
        self.head = temp.next
        
        del temp
        
    def delete_at_random(self , pos):
        current = self.head
        count = 0
        while current != None and count < pos - 1:
            current = current.next
            count +=1
            
        temp = current
        temp.prev.next = temp.next
        temp.next.prev =  temp.prev
        
        del temp
        
    
        
        
        
    def print_the_list(self):
        current = self.head
        
        while current is not None:
            print(current.data , end=" -> ")
            current = current.next
        print("None")
        

s1 = LinkList()
s1.insert_at_beginning(10)
s1.insert_at_beginning(20)
s1.insert_at_beginning(30)
s1.insert_at_beginning(40)
s1.insert_at_beginning(50)
s1.insert_at_random(2,45)
# s1.delete_at_random(2)
s1.insert_at_end(100)
s1.print_the_list()