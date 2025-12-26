import socket
import threading

HOST = '0.0.0.0'
PORT = 12345

clients = {}  # username -> socket

def broadcast(message, sender=None):
    for user, client in clients.items():
        if user != sender:
            try:
                client.send(message.encode())
            except:
                pass

def handle_client(client_socket):
    try:
        client_socket.send("USERNAME".encode())
        username = client_socket.recv(1024).decode()

        if username in clients:
            client_socket.send("USERNAME_TAKEN".encode())
            client_socket.close()
            return

        clients[username] = client_socket
        print(f"[+] {username} connected")
        broadcast(f"[SERVER] {username} joined the chat\n")

        while True:
            msg = client_socket.recv(1024).decode()
            if not msg:
                break

            # Private message
            if msg.startswith("/pm"):
                _, target, content = msg.split(" ", 2)
                if target in clients:
                    clients[target].send(
                        f"[PM from {username}] {content}\n".encode()
                    )
                else:
                    client_socket.send("[SERVER] User not found\n".encode())
            else:
                broadcast(f"[{username}] {msg}\n", sender=username)

    except:
        pass
    finally:
        print(f"[-] {username} disconnected")
        del clients[username]
        broadcast(f"[SERVER] {username} left the chat\n")
        client_socket.close()

def start_server():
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
