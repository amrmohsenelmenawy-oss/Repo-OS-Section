import threading
import time


def print_1 ():
    print("start of the :  ", threading.current_thread().name)
    time.sleep(2)
    print("the end for the :  ", threading.current_thread().name)

def print_2():
    print("start thraed2 ",threading.current_thread().name)
    print("the end thread2",threading.current_thread().name)


b=threading.Thread(target=print_2,name="thread2")
b.start()
a=threading.Thread(target=print_1,name="thread1")
a.start()
    
  
                       
   
                       
   
    
   
    