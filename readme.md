# 🗨️ Python Socket Chat App (Client–Server)

Ứng dụng chat sử dụng **Python Socket**, hỗ trợ:

* Đăng nhập bằng tài khoản trong file `accounts.txt`
* Chat chung
* Chat riêng (`/pm`)
* Client có **giao diện GUI (Tkinter)**
* Server chạy **terminal**

---

## 📁 1. Cấu trúc thư mục

```
chat_app/
│
├── server.py        # Server (terminal)
├── client.py        # Client GUI (Tkinter)
├── accounts.txt     # File tài khoản
└── README.md        # Hướng dẫn chạy
```

---

## 🧾 2. File tài khoản `accounts.txt`

* Mỗi dòng là **1 tài khoản**
* Định dạng:

```
username:password
```

### Ví dụ:

```
admin:123456
user1:abc123
user2:123
```

⚠️ Lưu ý:

* Không có khoảng trắng dư
* File nằm **cùng thư mục với `server.py`**

---

## 🛠️ 3. Yêu cầu môi trường

### Python

* Python **3.8 trở lên**

Kiểm tra:

```bash
python --version
```

hoặc

```bash
python3 --version
```

### Tkinter

* **Windows**: có sẵn khi cài Python (tick Tcl/Tk)
* **Ubuntu**:

```bash
sudo apt install python3-tk
```

---

## ▶️ 4. Cách chạy chương trình

### Bước 1: Chạy Server

Mở terminal tại thư mục dự án:

```bash
python server.py
```

Kết quả mong đợi:

```
[SERVER] Accounts loaded from accounts.txt
[SERVER] Running on port 12345
```

---

### Bước 2: Chạy Client (GUI)

Mở **terminal khác**:

```bash
python client.py
```

➡️ Cửa sổ **Login** sẽ xuất hiện

---

## 🔐 5. Đăng nhập

Nhập tài khoản có trong `accounts.txt`

Ví dụ:

```
Username: admin
Password: 123456
```

* ✅ Đúng → vào giao diện chat
* ❌ Sai → báo `Login failed`

---

## 💬 6. Sử dụng chat

### Chat chung

Nhập nội dung và bấm **Send** hoặc **Enter**:

```
Xin chào mọi người
```

### Chat riêng

Cú pháp:

```
/pm <username> <nội dung>
```

Ví dụ:

```
/pm user1 chào bạn
```

---

## 🚪 7. Thoát chương trình

* Đóng cửa sổ client để thoát
* Server tiếp tục chạy cho client khác

---

## 🧯 8. Lỗi thường gặp

### ❌ Login failed dù nhập đúng

* Kiểm tra `accounts.txt`
* Không có ký tự lạ
* Server đã restart sau khi sửa file

### ❌ WinError 10056 (Windows)

* Do socket connect lại nhiều lần
* Đã được fix bằng cách **tạo socket mới mỗi lần login**

### ❌ `ModuleNotFoundError: tkinter`

* Ubuntu:

```bash
sudo apt install python3-tk

