swaps = 0
partitions = 0

def partition(arr, low, high):

    global swaps, partitions

    pivot = arr[high]
    i = low - 1

    partitions += 1

    for j in range(low, high):

        if arr[j] <= pivot:

            i += 1

            if i != j:
                arr[i], arr[j] = arr[j], arr[i]
                swaps += 1

    if i + 1 != high:
        arr[i+1], arr[high] = arr[high], arr[i+1]
        swaps += 1

    return i + 1


def quick_sort(arr, low, high):

    if low < high:

        p = partition(arr, low, high)

        quick_sort(arr, low, p-1)
        quick_sort(arr, p+1, high)


n = int(input("Enter number of elements: "))

arr = []

for i in range(n):
    x = int(input("Enter element: "))
    arr.append(x)

print("Original Array:", arr)

quick_sort(arr, 0, n-1)

print("Sorted Array:", arr)
print("Number of Swaps:", swaps)
print("Number of Partitions:", partitions)