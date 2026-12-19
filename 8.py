def armstrongInRange(start,end):
    arr = []
    for i in range(start,end+1):
        count = len(str(i))
        arm = 0
        temp = i
        while(temp > 0):
            dig = temp % 10
            arm += dig ** count
            temp = temp // 10
        if arm == i:
            arr.append(i)
    return arr
start = 301
end = 407
print("All Armstrong number is : ",armstrongInRange(start,end))