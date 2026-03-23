def BinarySearch(target_array,target_value):
    """Binary Search Algorithm

    Args:
        target_array (list): list of numbers
        target_value (int): target integer to find
    """
    
    left = 0
    right = len(target_array) - 1
    
    while left <= right:
        mid = (left + right) // 2
        
        if target_array[mid] == target_value:
            return mid
        
        if target_array[mid] < target_value:
            left = mid+1
        else:
            right = mid-1
            
    return -1


mylist = [1, 3, 5, 7, 9, 11, 13, 15, 17, 19]
x = 11

res = BinarySearch(mylist,x)

if res != -1:
    print(f"{x} value found at the index",res)
else:
    print(f"{x} value not found in the list")