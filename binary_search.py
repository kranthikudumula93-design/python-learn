pos = -1
def search(list, num):
    l = 0
    u = len(list) - 1
    while (l<u):
        mid = (l+u) //2
        if list[mid] == num:
            globals()['pos'] = mid
            print("mid:",mid)
            return True
        elif list[mid] < num:
              l = mid 
        else:
              u = mid
    return False

def sorted(list):
     for i in range(len(list)):
         for j in range(i+1, len(list)):
             if list[i] > list[j]:
                 temp = list[i]
                 list[i] = list[j]
                 list[j] = temp
     return list


list = [10,20,30,40,50,60,70,80,9,2,4,6,8]
num = 6


sorted_list = sorted(list)
print("Sorted List:", sorted_list)
if search(sorted_list,num):
    print("Found at position", pos) 
else:
    print("Not Found")  