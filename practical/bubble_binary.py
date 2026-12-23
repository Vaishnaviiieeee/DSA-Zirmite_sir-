swaps = 0

def Bubble_Sort(arr):

    global swaps

    n = len(arr)

    for i in range(n):

        for j in range(n-i-1):

            if arr[j] > arr[j+1]:

                arr[j], arr[j+1] = arr[j+1], arr[j]

                swaps += 1

    return arr


def Binary_Search(arr, key):

    low = 0
    high = len(arr)-1

    while low <= high:

        mid = (low + high)//2

        if arr[mid] == key:
            return mid

        elif arr[mid] < key:
            low = mid+1

        else:
            high = mid-1

    return -1


n = int(input("Enter number of elements: "))

arr = []

for i in range(n):
    x = int(input("Enter element: "))
    arr.append(x)

print("Original Array:", arr)

Bubble_Sort(arr)

print("Sorted Array:", arr)
print("Number of Swaps:", swaps)

key = int(input("Enter element to search: "))

result = Binary_Search(arr, key)

if result == -1:
    print("Element not found")
else:
    print("Element found at position:", result+1)