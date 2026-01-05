import socket
import threading

HOST = '0.0.0.0'
PORT = 12345

clients = {}   # username -> socket
accounts = {}  # username -> password

# ===== LOAD ACCOUNT FROM TXT =====
def load_accounts():
    with open("accounts.txt", "r") as f:
        for line in f:
            line = line.strip()
            if ":" in line:
                user, pwd = line.split(":", 1)
                accounts[user] = pwd

# ===== BROADCAST =====
def broadcast(message, sender=None):
    for user, client in clients.items():
        if user != sender:
            try:
                client.send(message.encode())
            except:
                pass

# ===== HANDLE CLIENT =====
def handle_client(client_socket):
    username = ""
    try:
        client_socket.send("USERNAME".encode())
        username = client_socket.recv(1024).decode().strip()

        client_socket.send("PASSWORD".encode())
        password = client_socket.recv(1024).decode().strip()

        # CHECK LOGIN
        if username not in accounts or accounts[username] != password:
            client_socket.send("LOGIN_FAILED".encode())
            client_socket.close()
            return

        if username in clients:
            client_socket.send("USERNAME_TAKEN".encode())
            client_socket.close()
            return

        clients[username] = client_socket
        client_socket.send("LOGIN_SUCCESS".encode())

        print(f"[+] {username} logged in")
        broadcast(f"[SERVER] {username} joined the chat\n")

        while True:
            msg = client_socket.recv(1024).decode()
            if not msg:
                break

            # PRIVATE MESSAGE
            if msg.startswith("/pm"):
                try:
                    _, target, content = msg.split(" ", 2)
                    if target in clients:
                        clients[target].send(
                            f"[PM from {username}] {content}\n".encode()
                        )
                    else:
                        client_socket.send("[SERVER] User not found\n".encode())
                except:
                    client_socket.send("[SERVER] Wrong PM format\n".encode())
            else:
                broadcast(f"[{username}] {msg}\n", sender=username)

    except:
        pass
    finally:
        if username in clients:
            del clients[username]
            broadcast(f"[SERVER] {username} left the chat\n")
            print(f"[-] {username} disconnected")
        client_socket.close()

# ===== START SERVER =====
def start_server():
    load_accounts()
    print("[SERVER] Accounts loaded from accounts.txt")

    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind((HOST, PORT))
    server.listen()

    print(f"[SERVER] Running on port {PORT}")

    while True:
        client_socket, addr = server.accept()
        threading.Thread(
            target=handle_client,
            args=(client_socket,),
            daemon=True
        ).start()

if __name__ == "__main__":
    start_server()
