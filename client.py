import socket

def connect_to_server(server_ip, server_port):
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.connect((server_ip, server_port))
        print("Connected to server. Type 'exit' to disconnect.")

        while True:
            command = input("Enter command: ")
            s.send(command.encode())
            if command.lower() == 'exit':
                break
            response = s.recv(1024).decode()
            print(f"Response: {response}")

    except Exception as e:
        print(f"Client error: {e}")
    finally:
        s.close()

if __name__ == "__main__":
    server_ip = '127.0.0.1'  # Replace with the server's IP address
    server_port = 63043
    connect_to_server(server_ip, server_port)
