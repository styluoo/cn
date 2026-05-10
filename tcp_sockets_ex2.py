import socket
# Define the web server and port
host = "example.com"
port = 80
# Create a socket
client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client_socket.connect((host, port))

# Send HTTP GET request
request = "GET / HTTP/1.1\r\nHost: example.com\r\n\r\n"
client_socket.send(request.encode())

# Receive and display the response
data = client_socket.recv(4096)
print(data.decode())

# Close the connection
client_socket.close()
