import socket
import threading
import time

def run_server():
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.bind(("localhost", 12345))
    server_socket.listen(1)
    print("Server is listening...")
    conn, addr = server_socket.accept()
    print(f"Connection from {addr}")
    data = conn.recv(1024)
    print("Received:", data.decode())
    conn.send(data)
    conn.close()
    server_socket.close()

def run_client():
    time.sleep(1)  # Wait for server to start
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client_socket.connect(("localhost", 12345))
    message = "Hello, Server!"
    client_socket.send(message.encode())
    data = client_socket.recv(1024)
    print("Received from server:", data.decode())
    client_socket.close()

# Run both in parallel
threading.Thread(target=run_server).start()
threading.Thread(target=run_client).start()
