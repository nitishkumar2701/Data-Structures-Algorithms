class Node:
    def __init__(self,data):
        self.data = data
        self.next = None
    
node1 = Node(10)
node2 = Node(5)
node3 = Node(18)
node4 = Node(7)
node5 = Node(20)

head = node1
node1.next = node2 # type: ignore
node2.next = node3 # type: ignore
node3.next = node4 # type: ignore
node4.next = node5 # type: ignore

current = head

while current:
    if(current.next != None):# type: ignore
        print(current.data, end = " -> ") # type: ignore
        current = current.next
    else:
        print(current.data,"->",head.data)
        current.next = head # type: ignore
        break
# print("None")
    