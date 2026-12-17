# class Node:
#     def __init__(self,data):
#         self.data = data
#         self.next=None

# new_node = Node(10)

# print(new_node.data)    
# print(new_node.next)

# class Node:
#     def __init__(self,data):
#         self.data=data
#         self.next=None

# node1 = Node(10)
# node2 = Node(20)
# node3 = Node(30)

# node1.next=node2
# node2.next=node3

# print(node1.data)
# print(node1.next.data)
# print(node1.next.next.data)

class Node:
    def __init__(self,data):
        self.data=data
        self.next=None

class sll:
    def __init__(self):
        self.Head = None

    def insert_beg(self,data):
        new_node = Node(data)
        new_node.next =self.head
        self.head = new_node

    def display(self):
        temp=self.head

        while temp is not None:
            print(temp.head, end= "->")
            temp.next=temp    

l1=sll()

l1.insert_beg(30)
l1.insert_beg(40)
l1.insert_beg(10)
l1.insert_beg(50)

l1.display()

