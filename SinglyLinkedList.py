class Node:
    def __init__(self,data):
        self.data = data
        self.next = None
    
# creating nodes
node1 = Node(5)
node2 = Node(9)
node3 = Node(33)
node4 = Node(19)
node5 = Node(2)

# linking nodes
node1.next = node2 # type: ignore
node2.next = node3 # type: ignore
node3.next = node4 # type: ignore
node4.next = node5 # type: ignore

head = node1

current = head

while current:
    print(current.data, end = " -> ")
    current = current.next 
print("None")
    