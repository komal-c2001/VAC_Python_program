def shiftRight(arr,pos):
    for i in range(len(arr) - 1, pos - 1, -1):
        arr[i] = arr[i - pos]
    for i in range(pos):
        arr[i] = 0
    return arr
arr = [5,10,15,20,25,30,40]
pos = 3
print(shiftRight(arr,pos))