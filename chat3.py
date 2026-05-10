import socket
import threading
import time

def chat_server():
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.bind(("localhost", 12346))
    server_socket.listen(1)
    print("[Server] Chat server started, waiting for connections...")

    conn, addr = server_socket.accept()
    print(f"[Server] Connected to {addr}")

    while True:
        data = conn.recv(1024).decode()
        if not data or data.lower() == "bye":
            print("[Server] Chat ended by client.")
            break
        print("Client:", data)
        reply = input("Server (you): ")
        conn.send(reply.encode())
        if reply.lower() == "bye":
            print("[Server] Chat ended.")
            break
    conn.close()
    server_socket.close()

def chat_client():
    time.sleep(1)  # Wait for server to start
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client_socket.connect(("localhost", 12346))
    print("[Client] Connected to chat server.")

    while True:
        message = input("Client (you): ")
        client_socket.send(message.encode())
        if message.lower() == "bye":
            print("[Client] Chat ended.")
            break
        data = client_socket.recv(1024).decode()
        if not data or data.lower() == "bye":
            print("[Client] Chat ended by server.")
            break
        print("Server:", data)
    client_socket.close()

# Create threads
server_thread = threading.Thread(target=chat_server)
client_thread = threading.Thread(target=chat_client)

# Start threads
server_thread.start()
client_thread.start()

# Wait for both to finish
server_thread.join()
client_thread.join()
