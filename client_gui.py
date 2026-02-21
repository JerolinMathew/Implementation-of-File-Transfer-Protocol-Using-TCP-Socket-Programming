import socket
import os
import tkinter as tk
from tkinter import filedialog, messagebox, scrolledtext
from config import *
from utils import calculate_md5

class FTPClientGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("TCP File Transfer Client")
        self.root.geometry("500x400")

        self.client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.client.connect((HOST, PORT))

        self.create_widgets()

    def create_widgets(self):
        tk.Button(self.root, text="List Files", command=self.list_files).pack(pady=5)
        tk.Button(self.root, text="Upload File", command=self.upload_file).pack(pady=5)
        tk.Button(self.root, text="Download File", command=self.download_file).pack(pady=5)

        self.output = scrolledtext.ScrolledText(self.root, width=60, height=15)
        self.output.pack(pady=10)

    def list_files(self):
        self.client.send("LIST".encode())
        response = self.client.recv(BUFFER_SIZE).decode()
        self.output.delete(1.0, tk.END)
        self.output.insert(tk.END, response)

    def upload_file(self):
        filepath = filedialog.askopenfilename()

        if filepath:
            filesize = os.path.getsize(filepath)
            filename = os.path.basename(filepath)

            self.client.send(f"UPLOAD{SEPARATOR}{filename}{SEPARATOR}{filesize}".encode())

            with open(filepath, "rb") as f:
                while True:
                    bytes_read = f.read(BUFFER_SIZE)
                    if not bytes_read:
                        break
                    self.client.sendall(bytes_read)

            response = self.client.recv(BUFFER_SIZE).decode()
            status, server_hash = response.split(SEPARATOR)

            local_hash = calculate_md5(filepath)

            if server_hash == local_hash:
                messagebox.showinfo("Success", "File uploaded successfully.")
            else:
                messagebox.showerror("Error", "Integrity mismatch.")

    def download_file(self):
        filename = tk.simpledialog.askstring("Download", "Enter filename:")

        if filename:
            self.client.send(f"DOWNLOAD{SEPARATOR}{filename}".encode())
            response = self.client.recv(BUFFER_SIZE).decode()

            if response == "FILE_NOT_FOUND":
                messagebox.showerror("Error", "File not found on server.")
            else:
                filename, filesize = response.split(SEPARATOR)
                filesize = int(filesize)

                filepath = filedialog.asksaveasfilename(initialfile=filename)

                if filepath:
                    with open(filepath, "wb") as f:
                        bytes_received = 0
                        while bytes_received < filesize:
                            data = self.client.recv(BUFFER_SIZE)
                            f.write(data)
                            bytes_received += len(data)

                    messagebox.showinfo("Success", "Download complete.")

if __name__ == "__main__":
    root = tk.Tk()
    app = FTPClientGUI(root)
    root.mainloop()
