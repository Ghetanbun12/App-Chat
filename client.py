import socket
import threading

HOST = '127.0.0.1'
PORT = 12345

def receive_messages(sock):
    while True:
        try:
            msg = sock.recv(1024).decode()
            print(msg)
        except:
            break

def start_client():
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.connect((HOST, PORT))

    username = input("Enter username: ")
    sock.recv(1024)  # receive USERNAME request
    sock.send(username.encode())

    threading.Thread(
        target=receive_messages,
        args=(sock,),
        daemon=True
    ).start()

    while True:
        msg = input()
        if msg.lower() == "exit":
            break
        sock.send(msg.encode())

    sock.close()

if __name__ == "__main__":
    start_client()
