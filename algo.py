# arr =  [5, 9, 17, 23, 25, 45, 59, 63, 71 ,89]
# key = 59
# low = 0
# high = len(arr) - 1
# while low <= high:
#     mid = (low + high) // 2
#     if arr[mid] == key:
#         print(f"Key found at index: {mid}")
#         break
#     elif arr[mid] < key:
#         low = mid + 1
#     else:
#         high = mid - 1

def binary_search(arr, target):
    low = 0
    high = len(arr) - 1

    while low <= high:
        mid = (low + high) // 2

        if arr[mid] == target:
            return mid  # Target found at index mid
        elif arr[mid] < target:
            low = mid + 1  # Search in the right half
        else:
            high = mid - 1  # Search in the left half

    return -1  # Target not found in the array

numbers = [5, 9, 17, 23, 25, 45, 59, 63, 71, 89]
target_value = 59
result = binary_search(numbers, target_value)
if result != -1:
    print(f"Key found at index: {result}")
else:
    print("Key not found in the array.")