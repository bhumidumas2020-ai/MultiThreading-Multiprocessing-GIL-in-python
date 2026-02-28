import threading
import time

def brew_chai():
    print(f"{threading.current_thread().name} started brewing..")
    count = 0
    for _ in range(100_000_000):
        count += 1
    print(f"{threading.current_thread().name} finished brewing..")

t1=threading.Thread(target=brew_chai,name="barista1")
t2=threading.Thread(target=brew_chai,name="barista2")

start = time.time()
t1.start()
t2.start()
t1.join()
t2.join()

end = time.time()

print(f"total time taken : {end - start:.2f} seconds ")
