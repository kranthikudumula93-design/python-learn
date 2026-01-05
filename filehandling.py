f = open("test.txt", "w")

f.write("Hello, World!")
f.write("hehe Welcome to file handling in Python.")
f.writelines(["\nThis is line 1", "\nThis is line 2", "\nThis is line 3"])
f.close()   
f = open("test.txt", "r")
for line in f:
    print(line, end="")
f.close()

f = open("test.txt", "r")
content = f.readline()
print(content)
f.close()


f = open("test.txt", "r")
f2 = open("test_copy.txt", "w")

for line in f:
    f2.write(line)  
f2.close()
f.close()
f2 = open("test_copy.txt", "r")
for line in f2:
    print(line, end="")
