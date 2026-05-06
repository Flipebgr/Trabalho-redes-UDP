import time
from socket import *

SERVER_HOST = '127.0.0.1'
SERVER_PORT = 12000
TIMEOUT     = 1.0
NUM_PINGS   = 10

clientSocket = socket(AF_INET, SOCK_DGRAM)
clientSocket.settimeout(TIMEOUT)

rtts    = []
perdas  = 0

print("=" * 55)
print(f"  Cliente UDP Ping  ->  {SERVER_HOST}:{SERVER_PORT}")
print("=" * 55)

for seq in range(1, NUM_PINGS + 1):
    mensagem = f"ping {seq}"

    try:
        t_envio = time.time()
        clientSocket.sendto(mensagem.encode(), (SERVER_HOST, SERVER_PORT))

        resposta, _ = clientSocket.recvfrom(1024)
        t_chegada   = time.time()

        rtt_ms = (t_chegada - t_envio) * 1000
        rtts.append(rtt_ms)

        print(f"  Ping {seq:>2} -> Resposta: {resposta.decode():<12}  RTT: {rtt_ms:.3f} ms")

    except timeout:
        perdas += 1
        print(f"  Ping {seq:>2} -> TIMEOUT (sem resposta em {TIMEOUT}s)")

print("=" * 55)

if rtts:
    rtt_min  = min(rtts)
    rtt_max  = max(rtts)
    rtt_med  = sum(rtts) / len(rtts)
    print(f"  RTT mínimo : {rtt_min:.3f} ms")
    print(f"  RTT máximo : {rtt_max:.3f} ms")
    print(f"  RTT médio  : {rtt_med:.3f} ms")
else:
    print("  Nenhuma resposta recebida.")

taxa_perda = (perdas / NUM_PINGS) * 100
print(f"  Pacotes enviados   : {NUM_PINGS}")
print(f"  Pacotes recebidos  : {NUM_PINGS - perdas}")
print(f"  Pacotes perdidos   : {perdas}")
print(f"  Taxa de perda      : {taxa_perda:.1f}%")
print("=" * 55)

clientSocket.close()
