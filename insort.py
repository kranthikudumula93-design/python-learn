
def isort(arr):
    for i in range(len(arr)-1):
        lower  = i
        for j in range(i,len(arr)):
            if arr[j] < arr[lower]:
                lower = j
            print("Sorted array is:", arr)
        temp = arr[i]
        arr[i] =  arr[lower]
        arr[lower] = temp
       # print("Sorted array is:", arr)





list = [9,8,2,11,1,12]

isort(list) 

