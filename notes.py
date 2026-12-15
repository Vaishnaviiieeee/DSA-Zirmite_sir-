arr = [5, 9, 17, 23, 25, 45, 59, 63, 71 ,89]
low = 0
high = len(arr) - 1
mid = (low + high) // 2

# condition1: key = array[mid] find if its the mid itself
# condition2: key > arr[mid] ckeck if key is greater than mid
# low=mi+d + 1  # condition2: key > arr[mid] check if key is greater than mid
# condition3: high = mid - 1  # condition3: key < arr[mid] check if key is less than mid 

low | high |mid
0   |9     | 0+9/2 = 4.5  #but we take floor value so mid = 4
5   |9     | 5+9/2 = 7    #we checked condition 2 and applied low = mid + 1
5   |6    | 5+6/2 = 5.5   #we checked condition 2 and applied low = mid + 1 
6   |6     | 6+6/2 = 6    # we checked condition 1 and found the key at index 6  and condition matched so we return the index 6 

# write program to implement binary search algorithm in python

arr =  [5, 9, 17, 23, 25, 45, 59, 63, 71 ,89]
key = 59
low = 0
high = len(arr) - 1
while low <= high:
    mid = (low + high) // 2
    if arr[mid] == key:
        print(f"Key found at index: {mid}")
        break
    elif arr[mid] < key:
        low = mid + 1
    else:
        high = mid - 1
# print("Key not found in the array.")
