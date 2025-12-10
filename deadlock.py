#Deadlock.py

import threading
import time

resourse_1 = threading.Lock()
resourse_2 = threading.Lock()

def first_thread():
    with resourse_1:
        print("thread 1 acquired resourse 1")
        time.sleep(2)
        print("thread 1 waiting for resourse 2")
    with resourse_2:
        print("thread 1 acquired resourse 2")

def second_thread():
    with resourse_2:
        print("thread 2 acquired resourse 2")
        time.sleep(2)
        print("thread 2 waiting for resourse 1")
    with resourse_2:
        print("thread 2 acquired resourse 1")
        
        
a = threading.Thread(target = first_thread )
b = threading.Thread(target = second_thread)

a.start()
b.start()
