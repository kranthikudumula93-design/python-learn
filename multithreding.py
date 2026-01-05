import threading
from threading import Thread as thread
from time import sleep

class hello(thread):
    def run(self):
        for i in range(5):  
            sleep(1)            
            print("hello world from multithreading")

class hi(thread):
    def run(self):
        for i in range(5):     
            sleep(1)         
            print(" world from multithreading")

t1 = hello()
t2 = hi()
t1.start()
t2.start()  
t1.join()
t2.join()       
print("bye from multithreading")    
