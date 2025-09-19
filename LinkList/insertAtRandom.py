class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
        
    
node1 = Node(12)
node2 = Node(24)
node3 = Node(54)


node1.next = node2
node2.next = node3

new_node = Node(34)
current = node1

while current is not None and current.data != 24:
    current = current.next
new_node.next = current.next
current.next = new_node
    

current = node1
while current is not None:
    print(current.data , end=' -> ')
    current = current.next
print(None)