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


count = 0

def merge_sort(arr):

    global count

    if len(arr) > 1:

        mid = len(arr) // 2

        left = arr[:mid]
        right = arr[mid:]

        merge_sort(left)
        merge_sort(right)

        i = 0
        j = 0
        k = 0

        while i < len(left) and j < len(right):

            if left[i] < right[j]:
                arr[k] = left[i]
                i += 1
            else:
                arr[k] = right[j]
                j += 1

            k += 1

        while i < len(left):
            arr[k] = left[i]
            i += 1
            k += 1

        while j < len(right):
            arr[k] = right[j]
            j += 1
            k += 1

        count += 1


arr = [28, 17, 44, 5, 10, 81, 11]

print("Original Array:", arr)

merge_sort(arr)

print("Sorted Array:", arr)
print("Number of Merges:", count)
