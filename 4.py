arr = [5,10,15,20,25,30]
pos = 3
def delete_element_pos(arr,pos):
    for i in range(pos,len(arr)-1):
        arr[i] = arr[i + 1]
    arr[len(arr)-1] = 0
    return arr
print(delete_element_pos(arr,pos))
    