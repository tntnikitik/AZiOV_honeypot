import socket
import threading
from datetime import datetime

LOG_FILE = "honeypot.log"
PORTS = [21, 22, 23, 80, 443]

def log_event(ip, port):
    with open(LOG_FILE, "a") as f:
        f.write(f"{datetime.now()} | IP: {ip} | Port: {port}\n")

def handle_client(conn, addr, port):
    ip = addr[0]
    print(f"[!] Connection from {ip} on port {port}")
    log_event(ip, port)

    # Фейковый баннер
    try:
        if port == 22:
            conn.sendall(b"SSH-2.0-OpenSSH_7.4\r\n")
        elif port == 21:
            conn.sendall(b"220 FTP Server Ready\r\n")
        elif port == 23:
            conn.sendall(b"Welcome to Telnet Service\r\n")
    except:
        pass

    conn.close()

def start_listener(port):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.bind(("0.0.0.0", port))
    s.listen(5)
    print(f"[+] Listening on port {port}")

    while True:
        conn, addr = s.accept()
        threading.Thread(
            target=handle_client,
            args=(conn, addr, port),
            daemon=True
        ).start()

if __name__ == "__main__":
    for port in PORTS:
        threading.Thread(
            target=start_listener,
            args=(port,),
            daemon=True
        ).start()

    input("Honeypot is running. Press Enter to exit...\n")
