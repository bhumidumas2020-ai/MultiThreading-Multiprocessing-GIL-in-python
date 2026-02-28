import threading
import time

def take_order():
    for i in range(1,4):
        print("taking order for ", i)
        time.sleep(1)

def brew_chai():
     for i in range(1,4):
        print("brewing chai  for ", i)
        time.sleep(2)

# create thread

order_thread=threading.Thread(target=take_order)
brew_thread=threading.Thread(target=brew_chai)

order_thread.start()
brew_thread.start()

order_thread.join()
brew_thread.join()

print("all orders taken and chai brewed")
