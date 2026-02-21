import socket
import os
from config import *
from utils import calculate_md5

def start_client():
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client.connect((HOST, PORT))

    while True:
        print("\n1. List Files")
        print("2. Upload File")
        print("3. Download File")
        print("4. Exit")

        choice = input("Choose: ")

        if choice == "1":
            client.send("LIST".encode())
            response = client.recv(BUFFER_SIZE).decode()
            print("\nAvailable Files:\n", response)

        elif choice == "2":
            filepath = input("Enter file path: ")

            if os.path.exists(filepath):
                filesize = os.path.getsize(filepath)
                filename = os.path.basename(filepath)

                client.send(f"UPLOAD{SEPARATOR}{filename}{SEPARATOR}{filesize}".encode())

                with open(filepath, "rb") as f:
                    while True:
                        bytes_read = f.read(BUFFER_SIZE)
                        if not bytes_read:
                            break
                        client.sendall(bytes_read)

                response = client.recv(BUFFER_SIZE).decode()
                status, server_hash = response.split(SEPARATOR)

                local_hash = calculate_md5(filepath)

                if server_hash == local_hash:
                    print("File uploaded successfully. Integrity verified.")
                else:
                    print("File uploaded but integrity mismatch.")

            else:
                print("File not found.")

        elif choice == "3":
            filename = input("Enter filename to download: ")
            client.send(f"DOWNLOAD{SEPARATOR}{filename}".encode())

            response = client.recv(BUFFER_SIZE).decode()

            if response == "FILE_NOT_FOUND":
                print("File not found on server.")
            else:
                filename, filesize = response.split(SEPARATOR)
                filesize = int(filesize)

                with open(filename, "wb") as f:
                    bytes_received = 0
                    while bytes_received < filesize:
                        data = client.recv(BUFFER_SIZE)
                        f.write(data)
                        bytes_received += len(data)

                print("Download complete.")

        elif choice == "4":
            client.send("EXIT".encode())
            break

    client.close()

if __name__ == "__main__":
    start_client()
