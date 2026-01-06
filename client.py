import socket
import threading
import tkinter as tk
from tkinter import messagebox, scrolledtext

HOST = '127.0.0.1'
PORT = 12345

class ChatClient:
    def __init__(self):
        self.username = ""
        self.sock = None

        self.root = tk.Tk()
        self.root.title("Python Chat App")
        self.root.geometry("500x500")

        self.login_screen()
        self.root.mainloop()

    # ===== LOGIN UI =====
    def login_screen(self):
        self.clear_screen()

        tk.Label(self.root, text="LOGIN", font=("Arial", 16)).pack(pady=10)

        tk.Label(self.root, text="Username").pack()
        self.username_entry = tk.Entry(self.root)
        self.username_entry.pack()

        tk.Label(self.root, text="Password").pack()
        self.password_entry = tk.Entry(self.root, show="*")
        self.password_entry.pack()

        tk.Button(
            self.root,
            text="Login",
            width=15,
            command=self.login
        ).pack(pady=10)

    # ===== CHAT UI =====
    def chat_screen(self):
        self.clear_screen()

        # 👉 HEADER USERNAME (GIỮA)
        tk.Label(
            self.root,
            text=f"👤 {self.username}",
            font=("Arial", 14, "bold")
        ).pack(pady=5)

        self.chat_box = scrolledtext.ScrolledText(
            self.root,
            wrap=tk.WORD
        )
        self.chat_box.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)
        self.chat_box.config(state=tk.DISABLED)

        self.msg_entry = tk.Entry(self.root)
        self.msg_entry.pack(fill=tk.X, padx=10, pady=5)
        self.msg_entry.bind("<Return>", lambda e: self.send_message())

        tk.Button(
            self.root,
            text="Send",
            command=self.send_message
        ).pack(pady=5)

        # 👉 TAG STYLE
        self.chat_box.tag_config("me", justify="right", foreground="blue")
        self.chat_box.tag_config("other", justify="left", foreground="black")
        self.chat_box.tag_config("server", justify="center", foreground="gray")

    # ===== LOGIN LOGIC =====
    def login(self):
        try:
            self.username = self.username_entry.get()

            self.sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            self.sock.connect((HOST, PORT))

            self.sock.recv(1024)
            self.sock.send(self.username.encode())

            self.sock.recv(1024)
            self.sock.send(self.password_entry.get().encode())

            result = self.sock.recv(1024).decode()

            if result != "LOGIN_SUCCESS":
                messagebox.showerror("Error", "Login failed")
                self.sock.close()
                return

            self.chat_screen()

            threading.Thread(
                target=self.receive_messages,
                daemon=True
            ).start()

        except Exception as e:
            messagebox.showerror("Error", str(e))

    # ===== RECEIVE =====
    def receive_messages(self):
        while True:
            try:
                msg = self.sock.recv(1024).decode()

                # ❌ ẨN SERVER MESSAGE (TRỪ ADMIN)
                if msg.startswith("[SERVER]") and self.username != "admin":
                    continue

                self.chat_box.config(state=tk.NORMAL)

                if msg.startswith("[SERVER]"):
                    self.chat_box.insert(tk.END, msg, "server")
                else:
                    self.chat_box.insert(tk.END, msg, "other")

                self.chat_box.yview(tk.END)
                self.chat_box.config(state=tk.DISABLED)

            except:
                break

    # ===== SEND =====
    def send_message(self):
        msg = self.msg_entry.get()
        if msg:
            self.sock.send(msg.encode())

            self.chat_box.config(state=tk.NORMAL)
            self.chat_box.insert(
                tk.END,
                f"{msg}\n",
                "me"
            )
            self.chat_box.yview(tk.END)
            self.chat_box.config(state=tk.DISABLED)

            self.msg_entry.delete(0, tk.END)

    # ===== CLEAR =====
    def clear_screen(self):
        for widget in self.root.winfo_children():
            widget.destroy()

if __name__ == "__main__":
    ChatClient()
