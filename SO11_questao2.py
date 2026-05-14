import multiprocessing
import time
import random

def processo(procid, proc1, proc2, proc3, proc4, proc5):
    soma: int = 0
    i: int = 0

    soma += proc1
    time.sleep(0.2)
    soma += proc2
    time.sleep(0.2)
    soma += proc3
    time.sleep(0.2)
    soma += proc4
    time.sleep(0.2)
    soma += proc5
    time.sleep(0.2)
    print (f"Linha #{procid}, soma: {soma}")
    #time.sleep(0.2)

def main():
    params = [(0, 0, 0, 0, 0, 0)]*3
    valor1: int = 0
    valor2: int = 0
    valor3: int = 0
    valor4: int = 0
    valor5: int = 0
    p: int = 0

    for p in range(3):
        valor1 = random.randint(1, 100)
        valor2 = random.randint(1, 100)
        valor3 = random.randint(1, 100)
        valor4 = random.randint(1, 100)
        valor5 = random.randint(1, 100)
        id = p + 1

        params[p] = (id, valor1, valor2, valor3, valor4, valor5)

    with multiprocessing.Pool(processes=3) as pool:
        pool.starmap(processo, params)


if __name__ == '__main__':
    main()