from multiprocessing import Process
import time

def brew_chai(name, number):
    print(name, number, "serve chai")
    time.sleep(3)
    print("end of", name, number, "chai brewing")

if __name__ == "__main__":
    chai_makers = [
        Process(target=brew_chai, args=("chai maker", i+1))
        for i in range(3)
    ]

    # start processes
    for p in chai_makers:
        p.start()

    # wait for completion
    for p in chai_makers:
        p.join()
