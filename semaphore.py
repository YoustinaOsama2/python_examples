#semaphore

import threading
import time

examinationroom = threading.Semaphore(1)

def enter_examinationroom(num):

    print(f"Patient {num} is waiting for his turn")
    examinationroom.acquire()  
    print(f"Patient {num} enter the examination room")
    time.sleep(2)  
    print(f"Patient {num} leave the examination room")
    examinationroom.release()  


Patients = []
for i in range (10):
    P = threading.Thread(target = enter_examinationroom ,args=(i,) )
    Patients.append(P)
    P.start()

