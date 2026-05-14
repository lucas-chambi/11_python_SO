import multiprocessing
import time

def processo(param):
    time.sleep(0.5)
    print (f"Thread #{param}")

def main():
    thr: int = 5
    params: int = [0]*5
    i: int = 0
    
    for i in range(5):
        params[i] = i + 1
    with multiprocessing.Pool(processes=thr) as pool:
        pool.map(processo, params)

if __name__ == '__main__':
    main()