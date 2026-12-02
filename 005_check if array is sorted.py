def arraySortedOrNot(arr, n):
    for i in range(1, n):
        if arr[i] < arr[i - 1]:
            return False
    return True
print(arraySortedOrNot([5,4,6,7,8],5))