import threading
import time
import random

N = 5
PENSANDO, FAMINTO, COMENDO = 0, 1, 2

estado = [PENSANDO] * N
lock = threading.Lock()
condicoes = [threading.Condition(lock) for _ in range(N)]


def tentar_comer(i):
    esq = (i - 1) % N
    dir = (i + 1) % N
    if estado[i] == FAMINTO and estado[esq] != COMENDO and estado[dir] != COMENDO:
        estado[i] = COMENDO
        condicoes[i].notify()


def pegar_garfos(i):
    with lock:
        estado[i] = FAMINTO
        tentar_comer(i)
        while estado[i] != COMENDO:
            condicoes[i].wait()


def soltar_garfos(i):
    with lock:
        estado[i] = PENSANDO
        tentar_comer((i - 1) % N) 
        tentar_comer((i + 1) % N)


def filosofo(i):
    for _ in range(3):
        print(f"Filósofo {i} pensando...")
        time.sleep(random.uniform(0.5, 1.5))

        pegar_garfos(i)
        print(f"Filósofo {i} COMENDO")
        time.sleep(random.uniform(0.5, 1))

        soltar_garfos(i)
        print(f"Filósofo {i} terminou de comer")


threads = [threading.Thread(target=filosofo, args=(i,)) for i in range(N)]
for t in threads:
    t.start()
for t in threads:
    t.join()

print("Jantar encerrado!")
