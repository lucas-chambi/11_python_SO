import platform
import subprocess
import multiprocessing

def processo(sistop, site):
    comvet: str = []*5
    proc: str = ''
    saida: str = ''
    procvet: str = []

    if (sistop == 'Windows'):
        com = 'ping -4 -n 10 ' + site
        comvet = com.split(' ')
    elif (sistop == 'Linux'):
        com = 'ping -4 -c 10 ' + site
        comvet = com.split(' ')
    try:
        if (sistop == 'Windows'):
            proc = subprocess.run(comvet, capture_output=True, text=True)
            saida = proc.stdout
            procvet = saida.split(' ')
            procvet = procvet[-1].strip()
            procvet = procvet.split('m')
            print (f"Média do site {site} = {procvet[0]} ms")
        elif (sistop == 'Linux'):
            proc = subprocess.run(comvet, capture_output=True, text=True)
            saida = proc.stdout
            procvet = saida.split('/')
            print (f"Média do site {site} = {procvet[-3]} ms")
    except Exception:
        print("Algo deu errado!")

def main():
    os: str = ''
    arg = [('', '')]*3

    os = platform.system()
    print (f"SO: {os}")
    arg = [(os, 'www.uol.com.br'), (os, 'www.terra.com.br'), (os, 'www.google.com.br')]

    with multiprocessing.Pool(processes=3) as pool:
        pool.starmap(processo, arg)

if __name__ == '__main__':
    main()