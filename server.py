import socket
import threading
import os
from config import *
from utils import calculate_md5

def handle_client(conn, addr):
    print(f"[NEW CONNECTION] {addr} connected.")
    
    while True:
        try:
            command = conn.recv(BUFFER_SIZE).decode()
            
            if not command:
                break

            if command == "LIST":
                files = os.listdir("files")
                response = "\n".join(files) if files else "No files found."
                conn.send(response.encode())

            elif command.startswith("UPLOAD"):
                _, filename, filesize = command.split(SEPARATOR)
                filename = os.path.basename(filename)
                filesize = int(filesize)

                filepath = os.path.join("files", filename)
                
                with open(filepath, "wb") as f:
                    bytes_received = 0
                    while bytes_received < filesize:
                        data = conn.recv(BUFFER_SIZE)
                        f.write(data)
                        bytes_received += len(data)

                file_hash = calculate_md5(filepath)
                conn.send(f"UPLOAD_SUCCESS{SEPARATOR}{file_hash}".encode())

            elif command.startswith("DOWNLOAD"):
                _, filename = command.split(SEPARATOR)
                filepath = os.path.join("files", filename)

                if os.path.exists(filepath):
                    filesize = os.path.getsize(filepath)
                    conn.send(f"{filename}{SEPARATOR}{filesize}".encode())

                    with open(filepath, "rb") as f:
                        while True:
                            bytes_read = f.read(BUFFER_SIZE)
                            if not bytes_read:
                                break
                            conn.sendall(bytes_read)
                else:
                    conn.send("FILE_NOT_FOUND".encode())

            elif command == "EXIT":
                break

        except:
            break

    conn.close()
    print(f"[DISCONNECTED] {addr} disconnected.")


def start_server():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind((HOST, PORT))
    server.listen()
    print(f"[LISTENING] Server is listening on {HOST}:{PORT}")

    try:
        while True:
            conn, addr = server.accept()
            thread = threading.Thread(target=handle_client, args=(conn, addr))
            thread.start()
    except KeyboardInterrupt:
        print("\n[SHUTTING DOWN] Server closing...")
        server.close()


if __name__ == "__main__":
    start_server()
