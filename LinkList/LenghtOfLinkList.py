class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
        
    
class LinkList:
    def __init__(self):
        self.head = None
        
    def insert_at_beginning(self, data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node
         
    
    def print_list_list(self):
        current = self.head
        counter = 0
        while current is not None and current.data != 30:
            current = current.next
        print("The Number present" , current.data )
        
        print(f"length of The LinkList is { counter}")
        
        
s1 = LinkList()
s1.insert_at_beginning(50)
s1.insert_at_beginning(40)
s1.insert_at_beginning(30)
s1.insert_at_beginning(20)
s1.insert_at_beginning(10)
s1.print_list_list()
            
    
    


        
        