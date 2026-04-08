import threading
import time
import random

N = 5
garfos = [threading.Semaphore(1) for _ in range(N)]
mesa = threading.Semaphore(N - 1)


def filosofo(i):
    for _ in range(3):
        print(f"Filósofo {i} pensando...")
        time.sleep(random.uniform(0.5, 1.5))

        mesa.acquire()
        garfos[i].acquire()
        garfos[(i + 1) % N].acquire()
        print(f"Filósofo {i} COMENDO")

        time.sleep(random.uniform(0.5, 1))

        garfos[i].release()
        garfos[(i + 1) % N].release()
        mesa.release()
        print(f"Filósofo {i} terminou de comer")


threads = [threading.Thread(target=filosofo, args=(i,)) for i in range(N)]
for t in threads:
    t.start()
for t in threads:
    t.join()

print("Jantar encerrado!")
