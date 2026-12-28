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

# class Node:
#     def __init__(self,data):
#         self.data=data
#         self.next=None

# class sll:
#     def __init__(self):
#         self.Head = None

#     def insert_beg(self,data):
#         new_node = Node(data)
#         new_node.next =self.head
#         self.head = new_node

#     def display(self):
#         temp=self.head

#         while temp is not None:
#             print(temp.head, end= "->")
#             temp.next=temp    

# l1=sll()

# l1.insert_beg(30)
# l1.insert_beg(40)
# l1.insert_beg(10)
# l1.insert_beg(50)

# l1.display()

# Linked List

# class Node:
#     def __init__(self, data):
#         self.data = data
#         self.next = None

# head = None

# # Insert a node
# def insert(data):
#     global head
#     new = Node(data)

#     if head is None:
#         head = new
#     else:
#         temp = head
#         while temp.next:
#             temp = temp.next
#         temp.next = new

# # Display linked list
# def display():
#     temp = head

#     while temp:
#         print(temp.data, end=" -> ")
#         temp = temp.next

#     print("None")

# # Delete a node
# def delete(key):
#     global head
#     temp = head

#     if temp and temp.data == key:
#         head = temp.next
#         return

#     prev = None

#     while temp and temp.data != key:
#         prev = temp
#         temp = temp.next

#     if temp:
#         prev.next = temp.next
#     else:
#         print("Element not found")

# # Search an element
# def search(key):
#     temp = head

#     while temp:
#         if temp.data == key:
#             print("Element found")
#             return
#         temp = temp.next

#     print("Element not found")


# # Main program
# insert(10)
# insert(20)
# insert(30)

# print("Original Linked List:")
# display()

# delete(20)

# print("After Deletion:")
# display()

# print("Searching:")
# search(30)

# class Node:
#     def __init__(self,data):
#         self.data=data
#         self.next=None
# head = None

# def insert(data):
#     global head
#     new_node=Node(data)
#     if head is None:
#         head=new_node
#     else:
#         temp=head    
#         while temp.next:
#            temp=temp.next
#         temp.next = new_node
# def display():
#     temp=head
#     while temp:
#         print(temp.data,end="->")
#         temp=temp.next
#     print("None")
# insert(10)
# insert(20)
# insert(30)
# print("linked list:")    
# display()

stack = []
MAX = 5  # capacity


def push(data):  # add on top
    if len(stack) == MAX:
        print("Stack is full")
    else:
        stack.append(data)
        print("Inserted:", data)


def pop():  # remove top
    if len(stack) == 0:
        print("Stack is empty")
    else:
        print("Deleted:", stack.pop())


def peek():  # view top
    if len(stack) == 0:
        print("Stack is empty")
    else:
        print("Top element:", stack[-1])


def display():
    print("Stack:", stack)


def is_empty():
    if len(stack) == 0:
        print("Stack is empty")
    else:
        print("Stack is not empty")


def is_full():
    if len(stack) == MAX:
        print("Stack is full")
    else:
        print("Stack is not full")


def count():
    print("Total elements:", len(stack))


def total():
    print("Sum:", sum(stack))


def maximum():
    if len(stack) == 0:
        print("Stack is empty")
    else:
        print("Maximum:", max(stack))


def display_reverse():
    print("Top to bottom:")
    for i in range(len(stack) - 1, -1, -1):
        print(stack[i])


# --- calls and their output ---
push(10)  # push() -> Inserted: 10
push(20)  # push() -> Inserted: 20
push(30)  # push() -> Inserted: 30
display()  # display() -> Stack: [10, 20, 30]
peek()  # peek() -> Top element: 30
count()  # count() -> Total elements: 3
total()  # total() -> Sum: 60
maximum()  # maximum() -> Maximum: 30
is_empty()  # is_empty() -> Stack is not empty
is_full()  # is_full() -> Stack is not full
display_reverse()
# display_reverse() -> Top to bottom: | 30 | 20 | 10
pop()  # pop() -> Deleted: 30
display()  # display() -> Stack: [10, 20]
print("Average:", sum(stack)/len(stack))

# def selection_sort(arr): # pick the smallest
#     comparisons = 0
#     swaps = 0
#     n = len(arr)
#     for i in range(n):
#         min_index = i
#         for j in range(i + 1, n):
#             comparisons += 1
#         if arr[j] < arr[min_index]:
#             min_index = j
#         if min_index != i:
#             arr[i], arr[min_index] = arr[min_index], arr[i]
#         swaps += 1
#     print("Selection sorted:", arr)
#     print("Selection comparisons:", comparisons)
#     print("Selection swaps:", swaps)
# # --- main program ---
# arr = [5, 3, 8, 2, 1]
# print("List is:", arr)
# print("After selection sort:")
# selection_sort(arr)

# def selection_descending(arr):
#     n = len(arr)
#     for i in range(n):
#         max_index = i
#         for j in range(i + 1, n):
#             if arr[j] > arr[max_index]:
#                  max_index = j
#         arr[i], arr[max_index] = arr[max_index], arr[i]
#     print("Selection descending:", arr)
# # --- main program ---
# arr = [5, 3, 8, 2, 1]
# print("List is:", arr)
# print("In descending order:")
# selection_descending(arr)

