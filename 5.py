arr = [5,10,15,20,25,30]
pos = 3
def insert_Zero_pos(arr,pos):
    for i in range(len(arr)-1,pos,-1):
        arr[i] = arr[i - 1]
    arr[pos] = 0
    return arr
print(insert_Zero_pos(arr,pos))
    