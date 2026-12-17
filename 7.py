def RotateRight(arr,pos):
    for i in range(pos % (len(arr))):
        j = 0
        for i in range(len(arr)-1,0,-1):
            temp = arr[i] 
            arr[i] = arr[j]
            arr[j] = temp
    return arr
arr = [5,10,15,20,25,30,40]
pos = 4
print(RotateRight(arr,pos))