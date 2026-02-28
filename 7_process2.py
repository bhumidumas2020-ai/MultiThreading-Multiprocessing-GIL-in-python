from multiprocessing import Process
import time

def cpu_heavy():
    print("crunching some numbers ..")
    total = 0
    for i in range(10**7):
        total += i
    print("done")

if __name__ == "__main__":
    start = time.time()

    processes = [Process(target=cpu_heavy) for _ in range(2)]

    for p in processes:
        p.start()

    for p in processes:
        p.join()

    print(f"time taken {time.time() - start:.2f} seconds")
