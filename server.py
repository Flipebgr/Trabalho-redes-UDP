import random
from socket import *

serverSocket = socket(AF_INET, SOCK_DGRAM)
serverSocket.bind(('', 12000))

print("Servidor UDP Ping escutando na porta 12000")
print("Pressione Ctrl+C para encerrar.\n")

while True:
    rand = random.randint(0, 10)
    message, address = serverSocket.recvfrom(1024)
    message = message.upper()
    # se rand < 4 (~40% dos casos), simula perda de pacote
    if rand < 4:
        print(f"  [SIMULADO] Pacote perdido: {message.decode()} de {address}")
        continue
    serverSocket.sendto(message, address)
    print(f"  Respondido: {message.decode()} para {address}")
