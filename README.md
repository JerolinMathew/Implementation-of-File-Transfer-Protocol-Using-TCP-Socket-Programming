# 📡 Implementation of File Transfer Protocol Using TCP Socket Programming

## 📌 Project Overview

This project demonstrates the implementation of a basic File Transfer Protocol (FTP) system using TCP Socket Programming. The system enables reliable file transfer between a client and a server over a network using TCP connections.

The project showcases fundamental networking concepts such as socket creation, binding, listening, connection establishment, data transmission, and file handling.

---

## 🎯 Objectives

- Implement reliable file transfer using TCP protocol.
- Establish client-server communication using sockets.
- Transfer files from client to server (and/or vice versa).
- Understand core networking concepts such as ports, IP addressing, and connection handling.

---

## 🛠 Technologies Used

- Python  
- TCP Sockets  
- Client-Server Architecture  
- File Handling  

---

## 📂 Project Structure

```
.
├── server.py
├── client.py
└── README.md
```

- **server.py** – Handles incoming connections and receives/sends files.
- **client.py** – Connects to the server and transfers files.
- **README.md** – Project documentation.

---

## ⚙️ How It Works

1. The server creates a TCP socket and binds it to a specific IP address and port.
2. The server listens for incoming client connections.
3. The client connects to the server using the server’s IP address and port number.
4. Once the connection is established:
   - The client sends file data.
   - The server receives and stores the file.
5. TCP ensures reliable, ordered, and error-checked data transmission.

---

## 🚀 How to Run the Project

### Step 1: Clone the Repository

```bash
git clone https://github.com/your-username/repository-name.git
cd repository-name
```

---

### Step 2: Run the Server

```bash
python server.py
```

The server will start listening on the configured port.

---

### Step 3: Run the Client (In a Separate Terminal)

```bash
python client.py
```

Make sure:
- The server is running.
- Both client and server use the same port number.
- If running on different machines, use the correct IP address.

---

## 🔐 Why TCP?

TCP (Transmission Control Protocol) ensures:

- Reliable data delivery  
- Error detection  
- Ordered packet transmission  
- Guaranteed delivery  

This makes it suitable for file transfer applications.

---

## 📈 Key Learning Outcomes

- Understanding socket programming in Python.
- Implementing TCP-based communication.
- Handling file input/output operations.
- Managing client-server interactions.
- Ensuring reliable data transmission.

---

## 🔮 Future Improvements

- Add authentication mechanism.
- Support multiple clients simultaneously.
- Implement GUI for better usability.
- Add encryption for secure file transfer.
- Add file transfer progress indicator.

---

## 👨‍💻 Author

Jerolin Mathew
B.Tech – Computer Science  
Christ University
