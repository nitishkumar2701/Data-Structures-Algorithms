class Node:
    def __init__(self,data):
        self.data = data
        self.prev = None
        self.next = None
        
node1 = Node(77)
node2 = Node(55)
node3 = Node(43)
node4 = Node(90)
node5 = Node(62)

head = node1

node1.next = node2 # type: ignore

node2.prev = node1 # type: ignore
node2.next = node3 # type: ignore

node3.prev = node2 # type: ignore
node3.next = node4 # type: ignore

node4.prev = node3 # type: ignore
node4.next = node5 # type: ignore

node5.prev = node4 # type: ignore


current = head

while current:
    if(current.next != None):
        print(current.data, end=" <-> ")
        current = current.next
    else:
        print(current.data, "<->", head.data)
        current.next = head # type: ignore
        break