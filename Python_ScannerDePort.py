import socket
import time
from concurrent.futures import ThreadPoolExecutor


def scPort(port , ip):
    sc = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sc.settimeout(1)

    res = sc.connect_ex((ip, port)) 
    sc.close()  

    if res == 0:
        return port
    else:
        return None



def main():
    services = {
    80: "HTTP",
    443: "HTTPS",
    22: "SSH",
    8000: "HTTP DEV"
} 

    count = 0
    cible = input("Entrez une IP ou un domaine :")
    try:
        ip = socket.gethostbyname(cible)
    except:
        print("Impossible de résoudre ce domaine.")
        return 0

    try:
        debut = int(input("Port de debut : "))
        fin = int(input("Port de fin : "))
    except ValueError:
        print("Erreur : Les ports doivent etre des chiffres")
        return 0

    if fin<debut:
        print("Le port de début doit être inférieur ou égal au port de fin.")
        return 0

    if not (1 <= debut <= 65535 and 1 <= fin <= 65535):
        print("Les ports doivent être entre 1 et 65535.")
        return 0
    
    ports=[]
    for i in range(debut,fin+1):
        ports.append(i)

    def scan_local(port):
        return scPort(port, ip)

    print("Domaine Résolu : ",cible,"-->",ip)
    print("Scan en cours...")
    start = time.time()



    with ThreadPoolExecutor(max_workers=100) as executor:
        results = executor.map(scan_local, ports)

    for port in results:
        if port is not None:
          serv = services.get(port, "inconnu")
          print("Port", port, "Ouvert -", serv)
          count += 1


    end = time.time()
    dureer = round(end - start,2)
    if count == 0:
        print('aucun Port trouvé')
    else:
        print("Scan terminé :",count,"port ouvert en seulement ",dureer,"s")
    return 0


main()