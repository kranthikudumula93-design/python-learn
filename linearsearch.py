pos = 0 


def search(list, num):
    for i in range(len(list)):
        if list[i] == num:
            globals()['pos'] = i
            return True
    return False




list = [10,20,30,40,50,60,70,80,90]
num = 50

if search(list,num):
    print("Found at position", pos)
else:
    print("Not Found")
